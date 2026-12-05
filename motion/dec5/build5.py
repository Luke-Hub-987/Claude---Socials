"""5 Dec reels (Luke: vivid images that make them feel the pain, cards for what / when / why / how much, race-time cards,
no captions). python3 build5.py <reel>  (reels in reels5.py). Needs <work>/base.mp4, keep.json, transcript.json.
Frame one: Luke alone under the white title for 3 s (row 35). Cards in the top band above his head. Full-screen images
with a slow push-in; landscape images sit full width over a blurred copy of themselves. A tag can sit on an image."""
import json, os, subprocess, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'term-reels'))
import tl
from reels5 import REELS
HERE = os.path.dirname(os.path.abspath(__file__))
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit('failed')
    return r
R = REELS[sys.argv[1]]; W = R['work']; os.chdir(W)
words, keep, remap, at, total = tl.load(W)
def T(x):
    if isinstance(x, (int, float)): return float(x)
    if x == 'END': return total
    ph, _, off = x.partition('+'); e = ph.endswith('$'); ph = ph.rstrip('$')
    return max(0.0, at(ph, end=e) + (0.06 if e else -0.04) + (float(off) if off else 0))
def slot(img):   # G# = Luke's Gemini image if it's in gem/, else the stand-in after the |
    if '|' in img:
        g, alt = img.split('|'); hit = glob.glob(f'gem/{g}.*')
        return os.path.abspath(hit[0]) if hit else alt
    return img
# cards: render every layer named in the spec
spec = {k: v for k, v in R['cards'].items()}
json.dump(spec, open('cards.json', 'w'))
run(['node', os.path.join(HERE, 'cards5.js'), 'cards.json', os.path.join(W, 'cards')])
ev = []   # (start, end, kind, src, z)
for o in R['over']:   # a 4th item 'G#' = only while Luke's image G# isn't in yet (the card stands in for it)
    a, b, l = o[:3]
    if len(o) > 3 and glob.glob(f'gem/{o[3]}.*'): continue
    ev.append((max(T(a), R.get('t0', 3.0)), T(b), 'card', f'cards/{l}.png'))
full = [(max(T(a), R.get('t0', 3.0)), T(b), slot(img), tag) for a, b, img, tag in R['full']]
full = [f for f in full if f[2]]   # a G slot with no stand-in waits for Luke's image
os.makedirs('fs', exist_ok=True)
for i, (a, b, img, tag) in enumerate(full):
    n = max(1, round((b - a) * 30)) + 2; out = f'fs/{i:02d}.mp4'
    w, h = map(int, run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', img]).stdout.strip().split(','))
    push = f"zoompan=z='1+0.07*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30"
    if w / h > 0.75:   # landscape: blurred fill + the photo full width
        vf = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.06[bg];"
              f"[0:v]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,scale=2160:3840,{push},eq=saturation=1.05[v]")
    else:
        vf = f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=2160:3840,{push},eq=saturation=1.05[v]"
    run(['ffmpeg', '-y', '-loop', '1', '-i', img, '-filter_complex', vf, '-map', '[v]', '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out])
    ev.append((a, b, 'full', out))
    if tag: ev.append((a, b, 'card', f'cards/{tag}.png'))
ev.append((0, R.get('t0', 3.0), 'card', R['title']))
# order: Luke, full-screen images, then cards on top (title last)
ev.sort(key=lambda e: (e[2] != 'full', e[0]))
grade = "eq=brightness=0.04:contrast=1.04:saturation=1.07:gamma=1.08,colorbalance=rs=0.02:bs=-0.02"
inputs = ['-i', 'base.mp4']; fc = [f"[0:v]{grade},format=rgba[o0]"]; last, k = 'o0', 1
for a, b, kind, src in ev:
    if kind == 'full':
        inputs += ['-i', src]
        fc.append(f"[{k}:v]setpts=PTS-STARTPTS+{a:.3f}/TB,format=rgba[g{k}];[{last}][g{k}]overlay=0:0:eof_action=pass:enable='between(t,{a:.3f},{b:.3f})'[o{k}]")
    else:
        inputs += ['-loop', '1', '-t', f'{total:.2f}', '-i', src]
        fin = f",fade=in:st={a:.2f}:d=0.12:alpha=1" if a > 0.05 else ''
        fc.append(f"[{k}:v]format=rgba{fin}[g{k}];[{last}][g{k}]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[o{k}]")
    last = f'o{k}'; k += 1
fc.append(f"[{last}]format=yuv420p[vout]")
open('pass2.txt', 'w').write(';'.join(fc))
out = os.path.join(HERE, R['out'])
run(['ffmpeg', '-y'] + inputs + ['-filter_complex_script', 'pass2.txt', '-map', '[vout]', '-map', '0:a', '-t', f'{total:.2f}', '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-c:a', 'copy', '-movflags', '+faststart', out])
print(R['out'], 'total', round(total, 2)); [print(f'{a:6.2f} {b:6.2f} {kind:4} {os.path.basename(src)}') for a, b, kind, src in sorted(ev)]

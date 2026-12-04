"""Term reel v2 (Luke 4 Dec, P267, P268): Miranda's structure on Luke's real footage.
Luke's own background, graded brighter and warmer. Frame one: kicker + serif term with 2 cut-outs either side of the head.
Examples: product cut-outs beside the head with white headline boxes. Felt-metaphor images full screen (hard cuts, slow push-in).
Plain Luke with captions in between. Search-result cards stack in one by one. Lowercase white captions, mid-chest.
python3 build2.py 01. Needs <work>/base.mp4, keep.json, transcript.json, gem/ (Luke's images), l2/ (cards2.js layers)."""
import json, os, re, subprocess, sys
import tl
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit('failed')
    return r
R = {'01': dict(work='/tmp/claude-0/-home-user-Claude---Socials/ac67e58a-adb7-5b9a-9ac8-79631aad4498/scratchpad/ed/pw',
  # overlays on Luke: (from, to, layer); a phrase or a number (seconds); to=None runs to the next cue in the list order given
  over=[(0, 'take nature valleys', 'title'), (0, 'take nature valleys', 'fo'),
        ('take nature valleys', 'but two', 'nv1'), ('but two', 'a fulfilled bar', 'nv2'),
        ('a fulfilled bar', 'but 13', 'ful1'), ('but 13', 'one of the most', 'ful2'),
        ('have your carbs', 'when you pick up', 'swap'), ('all of the best', 'but carbs are', 'ath'),
        ('so people will start', 'simply comment', 'blank'), ('so people will start', 'simply comment', 'h1'), ('so people will start+0.3', 'simply comment', 'h2'),
        ('so people will start+0.6', 'simply comment', 'h3'), 
        ('simply comment', 'END', 'ask')],
  # full screen images (Luke hidden, audio on)
  full=[('one of the most', 'so we grab', '0724.jpg'), ('so we grab', 'but your legs', '0725.jpg'), ('but your legs', 'so ignore all', '0726.jpg'),
        ('when you pick up', 'not the big', '0727.jpg'), ('not the big', 'all of the best', '0728.jpg'), ('but carbs are', 'i think protein washing', '0729.jpg'),
        ('i think protein washing', 'so people will start', '0730.jpg')],
  fix=[('proteins smacked', 'protein smacked'), ('two with bars of their normal oats has', '2 bars of their normal oats have'),
       ('fulfilled', 'fulfil'), ('printing', 'sprinting'), ('shite', 'sh*te')])}[sys.argv[1]]
W = R['work']; os.chdir(W)
words, keep, remap, at, total = tl.load(W)
def T(x):
    if isinstance(x, (int, float)): return float(x)
    if x == 'END': return total
    ph, _, off = x.partition('+'); return max(0.0, at(ph) - 0.04 + (float(off) if off else 0))
over = [(T(a), T(b), l) for a, b, l in R['over']]; full = [(T(a), T(b), f) for a, b, f in R['full']]
os.makedirs('fs', exist_ok=True)
for a, b, f in full:   # 1536x2752 -> 1080x1935, slow push-in 1.00 -> 1.06, cropped to 1080x1920
    n = max(1, round((b - a) * 30)); out = f'fs/{f}.mp4'
    vf = (f"scale=1150:-2,crop=1150:2044,crop=w='1150-70*n/{n}':h='2044-124*n/{n}':x='(1150-(1150-70*n/{n}))/2':y='(2044-(2044-124*n/{n}))/2',"
          f"scale=1080:1920,setsar=1,eq=saturation=1.04")
    run(['ffmpeg', '-y', '-loop', '1', '-framerate', '30', '-i', f'gem/{f}', '-frames:v', str(n + 2), '-vf', vf, '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', out])
# captions: Miranda's lowercase white, 1 to 3 words, mid-chest
cw = [dict(w) for w in words]
for a, b in R['fix']:
    toks = [re.sub(r'[^a-z0-9]', '', x) for x in a.lower().split()]
    for i in range(len(cw)):
        if [re.sub(r'[^a-z0-9]', '', w['w'].lower()) for w in cw[i:i + len(toks)]] == toks:
            cw[i]['w'] = ' ' + b
            for j in range(i + 1, i + len(toks)): cw[j]['w'] = ''
chunks, cur = [], []
for w in cw:
    if not w['w'].strip(): continue
    cur.append(w); txt = ''.join(x['w'] for x in cur).strip()
    if len(cur) >= 3 or re.search(r'[.,?!]$', w['w'].strip()) or len(txt) > 14: chunks.append(cur); cur = []
if cur: chunks.append(cur)
def ts(x): return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
st = [remap(c[0]['s']) for c in chunks]; lines = []
for k, c in enumerate(chunks):
    a = max(st[k], 3.2); b = remap(c[-1]['e']) + 0.08
    if k + 1 < len(chunks): b = min(b, st[k + 1] - 0.01)
    if b <= a: continue
    txt = re.sub(r'(?<!\d)[.,?!]+|[.,?!]+$', '', ''.join(x['w'] for x in c)).strip().lower()
    dark = any(l == 'blank' and x0 - 0.05 <= a < x1 for x0, x1, l in over)   # dark words on the cream results page
    lines.append(f"Dialogue: 0,{ts(a)},{ts(b)},{'CapDark' if dark else 'Cap'},,0,0,0,,{{\\pos(540,1530)}}{txt}")
open('caps2.ass', 'w').write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Medium,84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,0.8,3,5,60,60,0,1
Style: CapDark,Inter Medium,84,&H00201A14,&H00201A14,&H00201A14,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(lines) + "\n")
grade = "eq=brightness=0.05:contrast=1.04:saturation=1.08:gamma=1.12,colorbalance=rs=0.03:bs=-0.03:rm=0.02:bm=-0.02"
inputs = ['-i', 'base.mp4']; fc = [f"[0:v]{grade},format=rgba[o0]"]; last, n = 'o0', 1
for a, b, l in over:
    inputs += ['-loop', '1', '-t', f'{total:.2f}', '-i', f'l2/{l}.png']
    fc.append(f"[{n}:v]format=rgba,fade=in:st={a:.2f}:d=0.14:alpha=1[g{n}];[{last}][g{n}]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[o{n}]"); last = f'o{n}'; n += 1
for a, b, f in full:
    inputs += ['-i', f'fs/{f}.mp4']
    fc.append(f"[{n}:v]setpts=PTS-STARTPTS+{a:.3f}/TB,format=rgba[g{n}];[{last}][g{n}]overlay=0:0:eof_action=pass:enable='between(t,{a:.2f},{b:.2f})'[o{n}]"); last = f'o{n}'; n += 1
fc.append(f"[{last}]subtitles=caps2.ass,format=yuv420p[vout]")
open('pass2b.txt', 'w').write(';'.join(fc))
run(['ffmpeg', '-y'] + inputs + ['-filter_complex_script', 'pass2b.txt', '-map', '[vout]', '-map', '0:a', '-t', f'{total:.2f}', '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'copy', '-movflags', '+faststart', 'final2.mp4'])
print('total', round(total, 2)); print([(l, round(a, 1), round(b, 1)) for a, b, l in over]); print([(f, round(a, 1), round(b, 1)) for a, b, f in full])

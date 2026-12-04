"""Term reel edit in Miranda Shanahan's style (P263, P264). python3 build.py <reel> (01 = protein-washing).
Needs <work>/base.mp4 + keep.json (base.py), mask.mp4 (mask.py, python3.13), transcript.json, cards/ (cards.js).
Layers: backdrop photo with a slow push-in -> Luke cut out (mask) -> card -> lowercase white captions (1 to 3 words).
Full-screen photo scenes drop Luke and keep his audio. Outputs <work>/final.mp4 and final-720.mp4."""
import json, os, re, subprocess, sys
import tl
HERE = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(HERE, 'img')
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit('failed')
    return r
REELS = {'01': dict(
  work='/tmp/claude-0/-home-user-Claude---Socials/ac67e58a-adb7-5b9a-9ac8-79631aad4498/scratchpad/ed/pw',
  # (start phrase, backdrop, person?, card)
  scenes=[(None, 'shelf', 1, 'title'), ('take nature valleys', 'shelfblur', 1, 'nv1'), ('but two', 'shelfblur', 1, 'nv2'),
          ('a fulfilled bar', 'shelfblur', 1, 'ful1'), ('but 13', 'shelfblur', 1, 'ful2'), ('one of the most', 'three', 0, None),
          ('so we grab', 'stade', 0, 'pm5'), ('but your legs', 'stade', 0, 'pm7'), ('so ignore all', 'shelfblur', 1, 'order'),
          ('when you pick up', 'shelfblur', 1, 'label'), ('not the big', 'shelfblur', 1, 'bigp'), ('all of the best', 'shelfblur', 1, 'why'),
          ('i think protein washing', 'shelf', 1, 'fwd'), ('if you found this', 'shelfblur', 1, 'ask')],
  fix=[('proteins smacked', 'protein smacked'), ('two with bars of their normal oats has', '2 bars of their normal oats have'),
       ('fulfilled', 'fulfil'), ('printing', 'sprinting')],
  hot=r'(\d[\d.]*g?|protein-washing|protein washing|carbs)')}
R = REELS[sys.argv[1]]; W = R['work']; os.chdir(W)
words, keep, remap, at, total = tl.load(W)
# backdrops: cover-crop to 1080x1920 at 1.12x for the push-in
BG = {'shelf': ('shelf-bars.jpg', 'eq=brightness=-0.10:saturation=0.9'), 'shelfblur': ('shelf-bars.jpg', 'gblur=sigma=14,eq=brightness=-0.16:saturation=0.85'),
      'three': ('three-bars.jpg', 'eq=brightness=-0.06'), 'stade': ('stade-training.jpg', 'eq=brightness=-0.08:saturation=0.9')}
os.makedirs('bg', exist_ok=True)
for k, (f, flt) in BG.items():
    if not os.path.exists(f'bg/{k}.png'):
        run(['ffmpeg', '-y', '-i', os.path.join(IMG, f), '-vf', f'scale=1210:2150:force_original_aspect_ratio=increase,crop=1210:2150,{flt}', '-frames:v', '1', f'bg/{k}.png'])
S = []
for i, (ph, bg, person, card) in enumerate(R['scenes']):
    t0 = 0.0 if ph is None else at(ph) - 0.05
    S.append(dict(t0=max(0, t0), bg=bg, person=person, card=card))
for i, s in enumerate(S): s['t1'] = S[i + 1]['t0'] if i + 1 < len(S) else total
# backdrop runs (same backdrop back to back = one continuous push-in)
runs = []
for s in S:
    if runs and runs[-1]['bg'] == s['bg']: runs[-1]['t1'] = s['t1']
    else: runs.append(dict(bg=s['bg'], t0=s['t0'], t1=s['t1']))
clips = []
for j, r in enumerate(runs):
    d = r['t1'] - r['t0']; n = max(1, round(d * 30))
    out = f'bg/run{j}.mp4'; clips.append(out)
    # slow push-in from 1210x2150 to 1080x1920 crop, centred
    vf = (f"crop=w='1210-130*n/{n}':h='2150-230*n/{n}':x='(1210-(1210-130*n/{n}))/2':y='(2150-(2150-230*n/{n}))/2',scale=1080:1920,setsar=1")
    run(['ffmpeg', '-y', '-loop', '1', '-framerate', '30', '-i', f"bg/{r['bg']}.png", '-frames:v', str(n), '-vf', vf, '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out])
open('bg/list.txt', 'w').write(''.join(f"file '{os.path.basename(c)}'\n" for c in clips))
run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', 'bg/list.txt', '-c', 'copy', 'bg/track.mp4'])
# captions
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
    if (len(cur) >= 3 or re.search(r'[.,?!]$', w['w'].strip()) or len(txt) > 15) and not re.match(r'^\.\d', w['w'].strip() + 'x'):
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
def ts(x): return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
st = [remap(c[0]['s']) for c in chunks]; lines = []
for k, c in enumerate(chunks):
    a = max(st[k], 3.0); b = remap(c[-1]['e']) + 0.08
    if k + 1 < len(chunks): b = min(b, st[k + 1] - 0.01)
    if b <= a: continue
    txt = re.sub(r'[.,?!]+', '', ''.join(x['w'] for x in c)).strip().lower().replace('shite', 'sh*te')
    txt = re.sub(R['hot'], r'{\\c&H3F47D9&}\1{\\c&HFFFFFF&}', txt) if False else txt
    lines.append(f"Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{txt}")
open('caps.ass', 'w').write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter SemiBold,78,&H00FFFFFF,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0,0,1,1.2,4,5,60,60,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(l.replace(',,0,0,0,,', ',,0,0,0,,{\\pos(540,1460)}') for l in lines) + "\n")
# compose
person = '+'.join(f"between(t,{s['t0']:.2f},{s['t1']:.2f})" for s in S if s['person'])
inputs = ['-i', 'base.mp4', '-i', 'mask.mp4', '-i', 'bg/track.mp4']
fc = ["[1:v]format=gray,scale=1080:1920[m];[0:v]format=rgba[fg0];[fg0][m]alphamerge[fg]",
      f"[2:v]trim=0:{total:.3f},setpts=PTS-STARTPTS,format=rgba[bg];[bg][fg]overlay=0:0:enable='{person}'[o0]"]
last, n = 'o0', 3
for s in S:
    if not s['card']: continue
    inputs += ['-loop', '1', '-t', f'{total:.2f}', '-i', f"cards/{s['card']}.png"]
    fc.append(f"[{n}:v]format=rgba,fade=in:st={s['t0']:.2f}:d=0.12:alpha=1[c{n}];[{last}][c{n}]overlay=0:0:enable='between(t,{s['t0']:.2f},{s['t1']:.2f})'[o{n}]")
    last = f'o{n}'; n += 1
fc.append(f"[{last}]subtitles=caps.ass,format=yuv420p[vout]")
open('pass2.txt', 'w').write(';'.join(fc))
run(['ffmpeg', '-y'] + inputs + ['-filter_complex_script', 'pass2.txt', '-map', '[vout]', '-map', '0:a', '-t', f'{total:.2f}', '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'copy', '-movflags', '+faststart', 'final.mp4'])
run(['ffmpeg', '-y', '-i', 'final.mp4', '-vf', 'scale=720:1280', '-c:v', 'libx264', '-b:v', '600k', '-maxrate', '800k', '-bufsize', '1600k', '-c:a', 'aac', '-b:a', '64k', 'final-720.mp4'])
json.dump(S, open('plan.json', 'w'), indent=1)
print('total', round(total, 2), [(s['card'], round(s['t0'], 1)) for s in S])

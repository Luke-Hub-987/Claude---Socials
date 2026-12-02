"""Batch 1 reel edits (1 Dec). python3 build.py <reel> where reel is 01, 02 or 03.
Work dir: $ED/<take id> holds audio.wav and transcript.json (faster-whisper small.en word times); the raw take is $RAW/copy_<id>*.mov.
Steps: pause cuts (silencedetect -32 dB, 0.25 s+, 0.07 s kept each side), alternating 1.00/1.07 punch-in after sentence pauses,
loudnorm -14 LUFS (pass 1); then the title band for 3 s, top bands, full-screen motion cutaways (anim.html via render.js) with the
audio running underneath, Anton captions from 3.0 s (pass 2). Outputs <work>/final.mp4 and final-720.mp4 (under 10 MB for Drive)."""
import json, os, re, subprocess, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
ED = os.environ.get('ED', '/tmp/claude-0/-home-user-Claude---Socials/ac67e58a-adb7-5b9a-9ac8-79631aad4498/scratchpad/ed')
RAW = os.environ.get('RAW', os.path.join(os.path.dirname(ED), 'batch1-raw'))
FONTS = os.path.join(HERE, '..', 'fonts-ttf')

# phrase -> (kind, asset, dur or None, offset)
REELS = {
 '01': dict(id='DC04E8FD', title='b1-dead-legs-overlay-9x16.png',
   end='give us a follow', cut=[],
   fix=[('cumulatively, 10g of fat','cumulatively, 31g of fat'),('will feed like','will feel like'),('60-90kg','60 and 90kg'),('a closer run','close to a run'),('your weights row is not','your weight\'s row is on it'),('have a go on','')],
   hot=r'(\d[\d:]*\s?(?:G|KG|K|PM|%)?|DEAD|STARVING|PROTEIN BAR|JELLY BABIES)',
   ev=[('so why doesnt your lunch','band','L_m1',2.6,0),('its five hours before','cut','L_gap',None,0),
       ('the protein bar you typically','cut','L_bar',None,0),('you can also grab a screenshot','cut','L_card',None,0),
       ('so how big is the 4pm','band','L_m2',2.6,0),('at 75kg','cut','L_stack',None,0),
       ('but what if a teams','band','L_rehook','until:so your last call',0),('so your last call','band','L_m3',2.6,0),
       ('you can eat 6 jelly','cut','L_last',None,0),('that card has a top','cut','L_card',3.6,0),
       ('you can send this to whoever','band','L_send','end',0)]),
 '02': dict(id='016E1E45', title='b2-never-stretch-overlay-9x16.png',
   end='give us a follow', cut=[('end:pick up the strength','if you enjoyed this')],
   fix=[('take a screenshot','take a screenshot')],
   hot=r'(\d[\d:]*\s?(?:G|KG|K|PM|%)?|GUILTY|STRENGTH|STRETCHING|NO DIFFERENCE)',
   ev=[('so does stretching actually','band','S_m1',2.6,0),('but a review of the trials','cut','S_trials',None,0),
       ('so you can take a screenshot','cut','S_card',None,0),('but what goes in the 10','band','S_m2',2.6,0),
       ('start with 10 squats','cut','S_routine',None,0),('but what if you particularly','band','S_rehook','until:you dont need to start',0),
       ('you dont need to start','band','S_m3',2.6,0),('put the 10 minutes into','cut','S_swap',None,0),
       ('the card takes the routine','cut','S_card',4.0,0),('you can send this on','band','S_send','end',0)]),
 '03': dict(id='53DE0F12', title='b3-2-weeks-off-overlay-9x16.png',
   end='give us a follow', cut=[],
   fix=[('two weeks off aggressive','two weeks off at Christmas'),('In months of the,','In one study,'),('6 pence','6%'),('and say this','and save this'),('the pace is for','the paces for'),("December's efforts","December's effort"),('What you don\'t lose at all','You don\'t lose it all'),('than you guess','than you\'d guess')],
   hot=r'(\d[\d:]*\s?(?:G|KG|K|PM|%)?|GASPING|CHRISTMAS|JANUARY|EFFORT)',
   ev=[('so what do you actually lose','band','C_m1',2.6,0),('after it they lasted','cut','C_14',None,-0.5),
       ('you can screenshot the calendar','cut','C_card',None,0),('so how much running holds','band','C_m2',2.6,0),
       ('their oxygen test held','cut','C_held',None,0),('but what happens if you run','band','C_rehook','until:you see when the same',0),
       ('you see when the same','band','C_m3',2.4,0),('cut the effort by','cut','C_effort',None,-0.3),
       ('the calendar has the session','cut','C_card',4.0,0),('you can send this on to whoever','band','C_send','end',0)]),
}

def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit('failed: ' + ' '.join(cmd[:4]))
    return r

R = REELS[sys.argv[1]]; W = os.path.join(ED, R['id']); os.chdir(W)
SRC = glob.glob(os.path.join(RAW, f"copy_{R['id']}*.mov"))[0]
T = json.load(open('transcript.json')); words = [w for s in T for w in s['words']]
norm = [re.sub(r'[^a-z0-9]', '', w['w'].lower()) for w in words]
def find(phrase, after=0.0):
    toks = [re.sub(r'[^a-z0-9]', '', x) for x in phrase.lower().split()]
    for i in range(len(norm)):
        if words[i]['s'] >= after and norm[i:i + len(toks)] == toks: return i, i + len(toks) - 1
    raise SystemExit('not found: ' + phrase)
END = words[find(R['end'])[1]]['e'] + 0.15
START = max(0.0, words[0]['s'] - 0.15)
extra = []
for a, b in R['cut']:
    ta = words[find(a[4:])[1]]['e'] + 0.08 if a.startswith('end:') else words[find(a)[0]]['s'] - 0.05
    tb = words[find(b)[0]]['s'] - 0.08
    extra.append((ta, tb))

# pass 1: pause cuts
out = run(['ffmpeg', '-i', 'audio.wav', '-af', 'silencedetect=noise=-32dB:d=0.22', '-f', 'null', '-']).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
PAD = 0.07
cuts = sorted([(s + PAD, e - PAD) for s, e in zip(st, en) if e - s >= 0.25 and e - PAD > s + PAD] + extra)
keep = []; t = START
for a, b in cuts:
    if b <= t: continue
    if a > t: keep.append((t, min(a, END)))
    t = max(t, b)
    if t >= END: break
if t < END: keep.append((t, END))
keep = [(a, b) for a, b in keep if b - a > 0.05]
def remap(x):
    acc = 0
    for a, b in keep:
        if x < a: return acc
        if x <= b: return acc + (x - a)
        acc += b - a
    return acc
total = sum(b - a for a, b in keep)
segs = []; z = 1.0
for i, (a, b) in enumerate(keep):
    if i and a - keep[i - 1][1] >= 0.30: z = 1.07 if z == 1.0 else 1.0
    segs.append((a, b, z))
fc = []
for i, (a, b, z) in enumerate(segs):
    sc = '1156:2054,crop=1080:1920:38:46' if z > 1 else '1080:1920,crop=1080:1920:0:0'
    fc.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,scale={sc},setsar=1[v{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}]")
fc.append(''.join(f'[v{i}][a{i}]' for i in range(len(segs))) + f'concat=n={len(segs)}:v=1:a=1[v][ac];[ac]highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
open('pass1.txt', 'w').write(';'.join(fc))
if not os.path.exists('base.mp4') or os.environ.get('REBASE'):
    run(['ffmpeg', '-y', '-i', SRC, '-filter_complex_script', 'pass1.txt', '-map', '[v]', '-map', '[a]', '-r', '30', '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', 'base.mp4'])

# events
EV = []
for phrase, kind, asset, dur, off in R['ev']:
    i0, _ = find(phrase); t0 = remap(words[i0]['s']) + off
    EV.append(dict(kind=kind, asset=asset, t0=max(3.05, t0), dur=dur))
need = sorted({e['asset'] for e in EV})
os.makedirs('gfx', exist_ok=True)
fr = os.path.join(W, 'frames')
todo = [a for a in need if not os.path.exists(f'gfx/{a}.done') or os.environ.get('REGFX')]
if todo:
    run(['node', os.path.join(HERE, 'render.js'), fr] + todo, cwd=HERE)
    for a in todo:
        if '_m' in a or a.endswith(('rehook', 'send')):
            run(['cp', f'{fr}/{a}/f00000.png', f'gfx/{a}.png'])
        else:
            run(['ffmpeg', '-y', '-framerate', '30', '-i', f'{fr}/{a}/f%05d.png', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', f'gfx/{a}.mp4'])
        open(f'gfx/{a}.done', 'w').write('1')
def dur_of(a):
    return float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'gfx/{a}.mp4']).stdout)
for k, e in enumerate(EV):
    d = e['dur']
    if d == 'end': e['t1'] = total
    elif isinstance(d, str) and d.startswith('until:'): e['t1'] = remap(words[find(d[6:])[0]]['s'])
    elif e['kind'] == 'cut': e['t1'] = e['t0'] + min(d or 99, dur_of(e['asset']))
    else: e['t1'] = e['t0'] + d
    e['t1'] = min(e['t1'], total)

# captions: fixes applied to runs of words (so a phrase split across caption chunks still gets fixed)
cw = [dict(w) for w in words]
for a, b in R['fix']:
    toks = [re.sub(r'[^a-z0-9%]', '', x) for x in a.lower().split()]
    toks = [x for x in toks if x]
    for i in range(len(cw)):
        if [re.sub(r'[^a-z0-9%]', '', w['w'].lower()) for w in cw[i:i + len(toks)]] == toks:
            tail = re.search(r'[.,?!]+$', cw[i + len(toks) - 1]['w'].strip())
            cw[i]['w'] = ' ' + b + (tail.group(0) if tail and not b.endswith(tail.group(0)) else '')
            for j in range(i + 1, i + len(toks)): cw[j]['w'] = ''
words_c = cw
FIX = []
chunks = []; cur = []
for w in words_c:
    if not w['w'].strip(): continue
    if w['s'] < START or w['e'] > END + 0.01: continue
    if any(a <= w['s'] < b for a, b in extra): continue
    cur.append(w); txt = ''.join(x['w'] for x in cur)
    if len(cur) >= 3 or re.search(r'[.,?!]$', w['w'].strip()) or len(txt) > 16:
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
def fx(s):
    s = ' ' + s + ' '
    for a, b in FIX: s = s.replace(a, b)
    return s.strip()
def ts(x):
    return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
full = ' '.join(fx(''.join(x['w'] for x in c)) for c in chunks)
lines = []
starts = [remap(c[0]['s']) for c in chunks]
for k, c in enumerate(chunks):
    a = remap(c[0]['s']); b = remap(c[-1]['e']) + 0.05
    if k + 1 < len(chunks): b = min(b, starts[k + 1] - 0.01)   # no two captions on screen at once
    if b <= 3.0 or b <= a: continue
    a = max(a, 3.0)
    txt = fx(''.join(x['w'] for x in c)).upper().rstrip('.,')
    txt = re.sub(R['hot'], r'{\\c&H2EB5F5&}\1{\\c&HFFFFFF&}', txt)
    on_card = any(e['kind'] == 'cut' and e['t0'] - 0.05 <= a < e['t1'] for e in EV)
    lines.append(f"Dialogue: 0,{ts(a)},{ts(b)},{'CapLow' if on_card else 'Cap'},,0,0,0,,{txt}")   # Luke 1 Dec: over the blank wall, off his mouth; low on the white cards
open('caps.ass', 'w').write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Anton,118,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,7,2,8,50,50,760,1
Style: CapLow,Anton,118,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,7,2,2,50,50,330,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(lines) + "\n")
open('captions.txt', 'w').write(full)

# pass 2
# the title stays in the top third whenever no band or card is up (Luke 1 Dec)
busy = '+'.join(f"between(t,{e['t0']:.2f},{e['t1']:.2f})" for e in EV) or '0'
inputs = ['-i', 'base.mp4', '-loop', '1', '-t', f'{total:.2f}', '-i', os.path.join(HERE, R['title'])]
fc = [f"[1:v]format=rgba[t];[0:v][t]overlay=0:0:enable='not({busy})'[o0]"]
last = 'o0'; n = 2
for e in sorted([e for e in EV if e['kind'] == 'band'], key=lambda e: e['t0']) + sorted([e for e in EV if e['kind'] == 'cut'], key=lambda e: e['t0']):
    if e['kind'] == 'band':
        inputs += ['-loop', '1', '-t', f"{total:.2f}", '-i', f"gfx/{e['asset']}.png"]
        fc.append(f"[{n}:v]format=rgba,fade=in:st={e['t0']:.2f}:d=0.15:alpha=1[g{n}];[{last}][g{n}]overlay=0:0:enable='between(t,{e['t0']:.2f},{e['t1']:.2f})'[o{n}]")
    else:
        inputs += ['-i', f"gfx/{e['asset']}.mp4"]
        fc.append(f"[{n}:v]trim=0:{e['t1'] - e['t0']:.2f},setpts=PTS-STARTPTS+{e['t0']:.3f}/TB[g{n}];[{last}][g{n}]overlay=0:0:eof_action=pass:enable='between(t,{e['t0']:.2f},{e['t1']:.2f})'[o{n}]")
    last = f'o{n}'; n += 1
fc.append(f"[{last}]subtitles=caps.ass:fontsdir={FONTS}[vout]")
open('pass2.txt', 'w').write(';'.join(fc))
run(['ffmpeg', '-y'] + inputs + ['-filter_complex_script', 'pass2.txt', '-map', '[vout]', '-map', '0:a', '-t', f'{total:.2f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', 'final.mp4'])
run(['ffmpeg', '-y', '-i', 'final.mp4', '-vf', 'scale=720:1280', '-c:v', 'libx264', '-preset', 'medium', '-b:v', '520k', '-maxrate', '700k', '-bufsize', '1400k', '-c:a', 'aac', '-b:a', '64k', 'final-720.mp4'])
json.dump(dict(keep=segs, total=total, ev=EV), open('plan.json', 'w'), indent=1)
print(sys.argv[1], 'total', round(total, 2), 's;', len(segs), 'segments;', [(e['asset'], round(e['t0'], 1), round(e['t1'], 1)) for e in EV])

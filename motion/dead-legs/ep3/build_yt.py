"""Dead Legs EP3 YouTube cut. python3 build_yt.py <workdir> [plan]   ("plan" = work out the edit, render nothing)
<workdir>: master.mp4 (Riverside grid export), words.json (faster-whisper), frames1080/<scene>/f%05d.png (render-anim.js).
Intro over our own footage (build_intro.py) -> bumper -> last intro line -> body, with the reveal played in full where Jamie tells it. The body is rendered in chunks in parallel; the audio is cut once, in one pass, so there are no seams.
edit.json holds the recording-clock edit: body, cuts, cold, cards, chapters."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]; PLAN = 'plan' in sys.argv; FPS = 24
F = os.path.join(W, 'frames1080'); M = os.path.join(W, 'master.mp4')
E = json.load(open(os.path.join(HERE, 'edit.json')))
words = [w for s in json.load(open(os.path.join(W, 'words.json'))) for w in s['words']]
rms = json.load(open(os.path.join(W, 'rms.json')))          # dB per 50 ms, so a laugh is never cut as a "pause"
quiet = lambda a, b: max(rms[int(a * 20):max(int(a * 20) + 1, int(b * 20))] or [-99]) < E.get('quiet_db', -34)
q = lambda t: round(t * FPS)
coarse = []; a = E['body'][0]
for x, y, _ in sorted(E['cuts']): coarse.append((a, x)); a = y
coarse.append((a, E['body'][1]))
fine = []; IN = E['insert']; INL = q(IN['len']); bk = q(IN['at'])   # insert: our own footage, with its sound, dropped in at this recording second
for x, y in coarse:   # cut every pause over 0.55 s on the audio level, not the word timings (whisper stretches words over silence)
    a = x; r = int(x * 20) + 1; end = int(y * 20); Q = E.get('quiet_db', -38)
    while r < end:
        if rms[r] >= Q: r += 1; continue
        e = r
        while e < end and rms[e] < Q: e += 1
        if (e - r) / 20 > .55: fine.append((q(a), q(r / 20 + .2))); a = e / 20 - .14
        r = e
    fine.append((q(a), q(y)))
fine = [f for x, y in fine for f in (((x, bk), (bk, y)) if x < bk < y else ((x, y),))]
fine = [f for f in fine if f[1] > f[0]]; assert all(p[1] <= n[0] for p, n in zip(fine, fine[1:]))
def out(t):  # recording second -> body frame
    k = q(t); acc = INL if k >= bk else 0
    for x, y in fine:
        if k < x: return acc
        if k < y: return acc + k - x
        acc += y - x
    return acc
total = sum(y - x for x, y in fine) + INL
layers = [(f'chap{i+1}', out(c[0])) for i, c in enumerate(E['chapters'])] + [(n, out(t)) for n, t in E['cards']]
layers = [(n, s, len(os.listdir(os.path.join(F, n)))) for n, s in layers]
layers = [(n, (total - L if n == 'vote' else s), L) for n, s, L in layers]
full = sorted([l for l in layers if not l[0].startswith('chap')], key=lambda l: l[1])
for p, n in zip(full, full[1:]):
    if p[1] + p[2] > n[1]: print('CARD OVERLAP', p, n)
NA, NB = json.load(open(os.path.join(W, 'intro.json'))); head = NA + 62 + NB
mmss = lambda f: f"{f // FPS // 60}:{f // FPS % 60:02d}"
chap = ['0:00 ' + E['open_name']] + [f"{mmss(head + out(t))} {n}" for t, n in E['chapters']]
open(os.path.join(W, 'chapters.txt'), 'w').write('\n'.join(chap) + '\n')
print('\n'.join(chap)); print('final', mmss(head + total), '| fine cuts', len(fine), '| pauses removed', round((fine[-1][1] - fine[0][0] - total + INL) / FPS - sum(y - x for x, y, _ in E['cuts'])), 's')
for n, s, L in sorted(layers, key=lambda l: l[1]): print('  ', mmss(head + s), n)
if PLAN: sys.exit()
# Jamie's camera (right half) is too blue: warm it, leave Luke's half alone
GRADE = 'split[g0][g1];[g1]crop=960:1080:960:0,colorbalance=rm=.05:bm=-.07:rh=.03:bh=-.06,eq=gamma=1.03[g2];[g0][g2]overlay=960:0,'
def run(cmd): subprocess.run(cmd, check=True)
V = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-video_track_timescale', '12288']
# chunks: whole fine segments, never splitting a card
chunks = []; cur = []; acc = start = 0
for s in fine:
    if s[0] >= bk and not any(c[1] is None for c in chunks):
        if cur: chunks.append((start, cur))
        chunks.append((acc, None)); acc += INL; cur = []; start = acc
    cur.append(s); acc += s[1] - s[0]
    if acc - start > 110 * FPS and not any(l[1] < acc < l[1] + l[2] for l in layers): chunks.append((start, cur)); cur = []; start = acc
if cur: chunks.append((start, cur))
def chunk(i):
    st, segs = chunks[i]; o = os.path.join(W, f'chunk{i:02d}.mp4')
    if segs is None: return insert(o)
    base = segs[0][0]; n = sum(y - x for x, y in segs)
    if os.environ.get('RESUME') and os.path.exists(o): return o   # RESUME=1 keeps finished chunks
    ins = ['-ss', f'{base / FPS:.4f}', '-t', f'{(segs[-1][1] - base) / FPS + .5:.3f}', '-i', M]
    sel = '+'.join(f'between(n,{x - base},{y - 1 - base})' for x, y in segs); z = []; p = 0
    for k, (x, y) in enumerate(segs):
        # punch-in on alternate cuts; long stretches get one every ~14 s as well
        L = y - x; step = 14 * FPS
        for j in range(0, L, step):
            if (k + j // step) % 2: z.append((p + j, p + min(L, j + step) - 1))
        p += L
    fc = [f"[0:v]fps={FPS},select='{sel}',setpts=N/{FPS}/TB,{GRADE}split[b][s];[s]crop=iw/1.1:ih/1.1:(iw-ow)/2:(ih-oh)*0.35,scale=1920:1080,setsar=1[z];[b][z]overlay=enable='" + ('+'.join(f'between(n,{x},{y})' for x, y in z) or '0') + "'[v0]"]
    last = 'v0'; k = 0
    for name, s, L in sorted(layers, key=lambda l: (not l[0].startswith('chap'), l[1])):
        if st <= s < st + n:
            k += 1; ins += ['-framerate', str(FPS), '-i', os.path.join(F, name, 'f%05d.png')]
            fc.append(f"[{k}]format=rgba,setpts=PTS+{(s - st) / FPS:.5f}/TB[l{k}];[{last}][l{k}]overlay=eof_action=pass[o{k}]"); last = f'o{k}'
    open(o + '.txt', 'w').write(';\n'.join(fc))
    run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex_script', o + '.txt', '-map', f'[{last}]', '-frames:v', str(n), '-threads', '2'] + V + [o])
    print('chunk', i, 'done', flush=True); return o
def insert(o):
    run(['ffmpeg', '-v', 'error', '-y', '-ss', str(IN['video_from']), '-i', os.path.join(W, IN['video']), '-framerate', str(FPS), '-i', os.path.join(F, IN['label'], 'f%05d.png'), '-filter_complex',
         '[0:v]fps=24,setpts=PTS-STARTPTS[a];[a][1]overlay=eof_action=pass,setsar=1', '-frames:v', str(INL)] + V + [o]); return o
def bump():
    o = os.path.join(W, 'bumper.mp4'); run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', os.path.join(F, 'bumper', 'f%05d.png'), '-frames:v', '62', '-vf', 'format=yuv420p,setsar=1'] + V + [o]); return o
def audio():
    import numpy as np, wave
    def load(f, *x): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, *x, '-ac', '1', '-ar', '48000', '-f', 's16le', '-'], capture_output=True, check=True).stdout, dtype='<i2').astype('f4')
    raw = load(M)
    fr = 48000 // FPS
    def cut(x, y, f=.012):
        s = raw[x * fr:y * fr].copy(); s = np.pad(s, (0, (y - x) * fr - len(s))); k = min(int(f * 48000), len(s) // 2); r = np.linspace(0, 1, k); s[:k] *= r; s[-k:] *= r[::-1]; return s
    hiss = np.random.default_rng(1).normal(0, 1, 62 * fr); hiss = np.convolve(hiss, np.ones(24) / 24, 'same'); t = np.arange(len(hiss)) / 48000
    hiss *= np.clip(t / .3, 0, 1) * np.clip((1.3 - t) / .9, 0, 1) * 2600 / abs(hiss).max()
    ia, ib = [np.pad(load(os.path.join(W, f)), (0, n * fr))[:n * fr] for f, n in (('intro_a.wav', NA), ('intro_b.wav', NB))]
    rv = load(os.path.join(W, IN['audio']), '-af', 'highpass=f=110,afftdn=nr=8')[int(IN['audio_from'] * 48000):][:INL * fr] * IN['gain']; k = 9600; rv[:k] *= np.linspace(0, 1, k); rv[-k:] *= np.linspace(1, 0, k)
    pre, post = [cut(x, y) for x, y in fine if y <= bk], [cut(x, y) for x, y in fine if x >= bk]
    for o, mid in (('cut-spotify.wav', []), ('cut.wav', [rv])):   # audio-only listeners skip the reveal: it means nothing without the picture
        a = np.concatenate([ia, hiss, ib] + pre + mid + post).clip(-32767, 32767).astype('<i2')
        with wave.open(os.path.join(W, o), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(a.tobytes())
    return os.path.join(W, 'cut.wav')
with ThreadPoolExecutor(3) as ex:
    fa, fb = ex.submit(audio), ex.submit(bump); vs = list(ex.map(chunk, range(len(chunks)))); wav = fa.result(); vids = [os.path.join(W, 'intro_a.mp4'), fb.result(), os.path.join(W, 'intro_b.mp4')] + vs
open(os.path.join(W, 'list.txt'), 'w').write(''.join(f"file '{v}'\n" for v in vids))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(W, 'list.txt'), '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=1,loudnorm=I=-14:TP=-1.5:LRA=7,volume=3dB,alimiter=limit=0.84:level=false,aresample=48000',
     '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', os.path.join(W, 'yt.mp4')])

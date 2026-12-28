"""Dead Legs EP3 final sound. <env python> master_sound.py <workdir> <dr dir> <IMG_5307.mov>
Room echo off first (dereverb.py), then one fixed gain and a limiter. No compressor and no loudnorm: both lifted the echo in the gaps (scored with DNSMOS).
dr dir holds i_room.wav (intro, cleaned) and bd/ (body and clips, cleaned). Picture is copied, never re-encoded."""
import ast, glob, json, os, re, subprocess, sys, numpy as np, soundfile as sf
W, D, REV = sys.argv[1:4]; HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000; T = os.path.join(D, 'final'); os.makedirs(T, exist_ok=True); O = os.path.join(W, 'out')
ff = lambda *a: subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-v', 'error', '-y', *a], check=True)
def load(f, af='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-af', af, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').copy()
def lufs(x):
    p = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-f', 'f32le', '-ar', '48000', '-ac', '1', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=x.astype('<f4').tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', p)[-1])
def fit(x, n): return np.pad(x, (0, max(0, n - len(x))))[:n]
def to(x, target): return x * 10 ** ((target - lufs(x)) / 20)
def master(x, name, target=-15):
    g = target - lufs(x)
    for _ in range(3):   # the limiter takes a little off, so walk the gain up to the target
        y = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', '48000', '-ac', '1', '-i', '-', '-af', f'highpass=f=80,volume={g:.2f}dB,aresample=192000,alimiter=limit=0.76:level=false:attack=3:release=60,aresample=48000', '-f', 'f32le', '-'], input=x.astype('<f4').tobytes(), capture_output=True, check=True).stdout, '<f4')
        l = lufs(y); g += target - l
        if abs(target - l) < .2: break
    f = os.path.join(T, name + '.wav'); sf.write(f, y, SR, subtype='PCM_16'); print(name, f'{l:.1f} LUFS', f'{len(y) / SR:.2f}s', flush=True); return f
def mux(v, a, out): ff('-i', v, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out)
# intro: the same cuts as build_intro.py, tone matched to the headset
src = open(os.path.join(HERE, 'build_intro.py')).read(); cuts = {k: ast.literal_eval(re.search(rf'\b{k} = (\[\(.*?\)\])', src).group(1)) for k in 'AB'}
dry = load(os.path.join(D, 'i_room.wav'), 'highpass=f=80,equalizer=f=190:t=q:w=0.8:g=3,highshelf=f=4500:g=5,agate=threshold=0.02:ratio=2:range=0.2:attack=4:release=160:knee=4')
def join(segs):
    o = []
    for a, b in segs:
        s = dry[round(a * 24) * 2000:round(b * 24) * 2000].copy(); k = 576; r = 1440; s[:k] *= np.linspace(0, 1, k); s[-r:] *= np.linspace(1, 0, r); o.append(s)
    return np.concatenate(o)
ia, ib = join(cuts['A']), join(cuts['B']); na, nb = json.load(open(os.path.join(W, 'intro.json'))); assert len(ia) == na * 2000 and len(ib) == nb * 2000
g = 10 ** ((-20 - lufs(np.concatenate([ia, ib]))) / 20); ia, ib = ia * g, ib * g; ia_file = os.path.join(T, 'intro_a.wav'); sf.write(ia_file, ia, SR, subtype='FLOAT')
if len(sys.argv) > 4: sys.exit()   # intro only
# body: cleaned pieces back together over their 3 s overlaps
old = load(os.path.join(W, 'cut-spotify.wav')); full = load(os.path.join(W, 'cut.wav')); h, d, L, N = json.load(open(os.path.join(D, 'bd', 'plan.json'))); body = np.zeros(len(old)); wt = np.zeros(len(old))
for i in range(N):
    a = round((h + i * L - (1.5 if i else 0)) * SR); p = load(os.path.join(D, 'bd', f'out-p{i:02d}.wav')); p = p[:len(old) - a]; e = np.ones(len(p)); k = 3 * SR
    if i: e[:k] = np.linspace(0, 1, k)
    if i < N - 1: e[-k:] = np.linspace(1, 0, k)
    body[a:a + len(p)] += p * e; wt[a:a + len(p)] += e
hs = round(h * SR); body = (body / np.maximum(wt, 1e-6))[hs:]; body = to(body, -20)
hiss = old[na * 2000:(na + 62) * 2000] * .8; head = np.concatenate([ia, hiss, ib]); assert len(head) == hs
q = int(np.argmax(np.abs(full[:len(old)] - old) > 1e-3)); INL = len(full) - len(old); q = round(q / 2000) * 2000 - hs   # where the reveal goes in
rev = to(full[hs + q:hs + q + INL].copy(), -20); print('reveal at', (hs + q) / SR, 'for', INL / SR)
ONLY = os.environ.get('ONLY', 'all')
if ONLY != 'clips':
    y = master(np.concatenate([head, body[:q], rev, body[q:]]), 'youtube'); s = master(np.concatenate([head, body]), 'spotify')
    mux(os.path.join(W, 'yt.mp4'), y, os.path.join(T, 'yt-master.mp4')); mux(os.path.join(O, 'dead-legs-ep3-youtube.mp4'), y, os.path.join(T, 'dead-legs-ep3-youtube.mp4'))
    meta = os.path.join(O, 'dead-legs-ep3-spotify.mp3'); ff('-i', s, '-i', meta, '-map', '0:a', '-map', '1:v?', '-map_metadata', '1', '-c:v', 'copy', '-c:a', 'libmp3lame', '-b:a', '192k', os.path.join(T, 'dead-legs-ep3-spotify.mp3'))
if ONLY == 'episode': sys.exit()
# clips: picture copied, cleaned sound in
def align(x, ref, lens):   # the picture gained a frame at some joins, so each piece goes where the first render's sound has it
    out = np.zeros(len(ref)); acc = 0; last = 0; sh = []
    for l in lens:
        p = x[round(acc * SR):round((acc + l) * SR)]; c = round(acc * SR) + last; n = min(len(p), 3 * SR, len(ref) - c - 9600); lo = max(0, c - 2400); b = ref[lo:c + n + 7200]; q = p[:n]
        f = 1 << int(np.ceil(np.log2(len(b) + n))); r = np.fft.irfft(np.fft.rfft(b, f) * np.conj(np.fft.rfft(q, f)), f)[:max(1, len(b) - n + 1)]
        at = lo + int(np.argmax(np.abs(r))); last = at - round(acc * SR); sh.append(round(last / 48)); e = min(len(out), at + len(p)); out[at:e] += p[:e - at]; acc += l
    print('  shift per piece, ms', sh); return out
clips = {os.path.basename(f)[:-4]: f for f in glob.glob(os.path.join(W, 'clips', 'c[1-7]-*.mp4'))}
for c, v in sorted(clips.items()):
    a = os.path.join(D, 'bd', f'out-clip-{c}.wav'); a = a if os.path.exists(a) else os.path.join(D, f'd-{c}.wav'); mux(v, master(align(load(a), load(v), json.load(open(os.path.join(W, 'clips', c + '-raw.json')))), c), os.path.join(T, c + '.mp4'))
# c8: Luke's intro line over the start-line footage, then the real sound
n = round(17.9 * SR); t = np.arange(n) / SR; amb = fit(load(REV, 'atrim=1.2:19.1,asetpts=PTS-STARTPTS,highpass=f=110,afftdn=nr=8'), n)
amb = amb * np.interp(t, [0, 5.7, 6.0], [.12, .12, 1]) * 10 ** ((-20 - lufs(amb[6 * SR:])) / 20); v = fit(ia[:round(5.8 * SR)], n); mix = amb + v; mix[-14400:] *= np.linspace(1, 0, 14400)
mux(os.path.join(W, 'clips', 'c8-the-reveal.mp4'), master(mix, 'c8-the-reveal'), os.path.join(T, 'c8-the-reveal.mp4'))

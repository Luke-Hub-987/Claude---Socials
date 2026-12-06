"""Pass 1 (5 Dec reels): pause cuts (silencedetect -32 dB, 0.25 s+, 0.07 s kept), drop retakes, upscale to 1080x1920,
loudnorm -14 LUFS. python3 base5.py <work dir> <raw take> ["a-b,a-b" raw seconds to drop]
Needs transcript.json and audio.wav in the work dir; writes base.mp4 and keep.json (kept raw ranges)."""
import json, os, re, subprocess, sys
W, SRC = sys.argv[1], sys.argv[2]; DROP = [tuple(map(float, x.split('-'))) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 and sys.argv[3] else []
os.chdir(W)
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(1)
    return r
T = json.load(open('transcript.json')); words = [w for s in T for w in s['words']]
START = max(0, words[0]['s'] - 0.12); END = words[-1]['e'] + 0.2
out = run(['ffmpeg', '-i', 'audio.wav', '-af', 'silencedetect=noise=-32dB:d=0.22', '-f', 'null', '-']).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
P = 0.07; cuts = sorted([(s + P, e - P) for s, e in zip(st, en) if e - s >= 0.25] + DROP)
keep = []; t = START
for a, b in cuts:
    if b <= t: continue
    if a > t: keep.append((t, min(a, END)))
    t = max(t, b)
    if t >= END: break
if t < END: keep.append((t, END))
keep = [(a, b) for a, b in keep if b - a > 0.05]
keep = [(a, b) for a, b in keep if any(w['s'] < b - 0.02 and w['e'] > a + 0.02 for w in words)]   # no wordless stretches (P269)
# optional 4th arg "t1,t2,...|i,j,..." : split the take at raw times t1.. into sections, then play them in the order given
if len(sys.argv) > 4 and sys.argv[4]:
    cut, order = sys.argv[4].split('|'); cut = [float(x) for x in cut.split(',')]; order = [int(x) for x in order.split(',')]
    edges = [-1.0] + cut + [1e9]; parts = []
    for a, b in keep:
        for e0, e1 in zip(edges, edges[1:]):
            lo, hi = max(a, e0), min(b, e1)
            if hi - lo > 0.05: parts.append((lo, hi))
    sec = lambda r: sum(1 for c in cut if r[0] >= c)
    keep = [r for k in order for r in parts if sec(r) == k]
fc = [f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}]" for i, (a, b) in enumerate(keep)]
fc.append(''.join(f'[v{i}][a{i}]' for i in range(len(keep))) + f'concat=n={len(keep)}:v=1:a=1[vc][ac];[vc]scale=1080:1920:flags=lanczos,setsar=1[v];[ac]highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
open('pass1.txt', 'w').write(';'.join(fc))
run(['ffmpeg', '-y', '-i', SRC, '-filter_complex_script', 'pass1.txt', '-map', '[v]', '-map', '[a]', '-r', '30', '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', 'base.mp4'])
json.dump(keep, open('keep.json', 'w')); print(W, 'kept', round(sum(b - a for a, b in keep), 2), 's of', round(END - START, 2))

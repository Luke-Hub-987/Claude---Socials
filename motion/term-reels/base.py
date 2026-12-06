"""Pass 1 for a term reel: pause cuts (silencedetect -32 dB, 0.25 s+, 0.07 s kept), loudnorm -14 LUFS, no punch-in
(Miranda's look is a still frame with the backdrop moving). python3 base.py <work dir> <raw take> [end phrase]
Writes base.mp4, keep.json (kept raw ranges) in the work dir; transcript.json must be there (raw times)."""
import json, os, re, subprocess, sys
W, SRC = sys.argv[1], sys.argv[2]; os.chdir(W)
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(1)
    return r
T = json.load(open('transcript.json')); words = [w for s in T for w in s['words']]
START = max(0, words[0]['s'] - 0.12); END = words[-1]['e'] + 0.15
out = run(['ffmpeg', '-i', 'audio.wav', '-af', 'silencedetect=noise=-32dB:d=0.22', '-f', 'null', '-']).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
P = 0.07; cuts = [(s + P, e - P) for s, e in zip(st, en) if e - s >= 0.25]
keep = []; t = START
for a, b in cuts:
    if b <= t: continue
    if a > t: keep.append((t, min(a, END)))
    t = max(t, b)
    if t >= END: break
if t < END: keep.append((t, END))
keep = [(a, b) for a, b in keep if b - a > 0.05]
# drop stretches with no words in them (a breath, reaching for the phone): Luke 4 Dec
keep = [(a, b) for a, b in keep if any(w['s'] < b - 0.02 and w['e'] > a + 0.02 for w in words)]
fc = [f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,setsar=1[v{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}]" for i, (a, b) in enumerate(keep)]
fc.append(''.join(f'[v{i}][a{i}]' for i in range(len(keep))) + f'concat=n={len(keep)}:v=1:a=1[v][ac];[ac]highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
open('pass1.txt', 'w').write(';'.join(fc))
run(['ffmpeg', '-y', '-i', SRC, '-filter_complex_script', 'pass1.txt', '-map', '[v]', '-map', '[a]', '-r', '30', '-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', 'base.mp4'])
json.dump(keep, open('keep.json', 'w')); print('kept', round(sum(b - a for a, b in keep), 2), 's of', round(END - START, 2))

#!/usr/bin/env python3
"""Take the dead air out of a cut take (P317). usage: tighten.py <in dir t_x> <out dir t2_x> [longest pause left, seconds]
Every pause over 0.12 s is cut to about 0.09 s, on whole frames, from the picture, the sound and the cut-out files together, so the lips stay in sync.
The cut-off sits 32 dB under his voice: at 24 it clipped the end of "bagel". After running it, transcribe both cuts and compare the words."""
import json, os, subprocess, sys
import numpy as np
src, out = sys.argv[1:3]; left = float(sys.argv[3]) if len(sys.argv) > 3 else .09; os.makedirs(out, exist_ok=True); SR = 48000; FR = SR // 30
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{src}/cut.wav", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
f = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{src}/cut.wav", "-af", "highpass=f=120", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
h = SR // 100; e = 20 * np.log10(np.sqrt((f[:len(f) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-7); q = e < np.percentile(e, 85) - 32; N = len(a) // FR; drop = np.zeros(N, bool); i = 0
while i < len(q):
    if not q[i]: i += 1; continue
    j = i
    while j < len(q) and q[j]: j += 1
    if j - i >= 12:
        s, t = i / 100, j / 100; p, r = int(np.ceil((s + left * .67 if i else 0) * 30)), int(np.floor((t - left * .33 if j < len(q) else t + 1) * 30)); drop[max(p, 0):r] = True
    i = j
keep = [k for k in range(N) if not drop[k]]; runs = []
for k in keep:
    if runs and runs[-1][1] == k: runs[-1][1] = k + 1
    else: runs.append([k, k + 1])
S = []
for p, r in runs:
    x = a[p * FR:r * FR].copy(); n = 240; x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); S.append(x)
np.concatenate(S).tofile(f"{out}/s.f32"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", f"{out}/s.f32", "-af", "alimiter=limit=0.8:attack=4:release=60:level=0:latency=1", f"{out}/cut.wav"], check=True); os.remove(f"{out}/s.f32")
sel = "+".join(f"between(n,{p},{r - 1})" for p, r in runs); P = []
for v, c in (("cut_v.mp4", ["-c:v", "libx264", "-crf", "10", "-preset", "veryfast"]), ("pha.mkv", ["-c:v", "ffv1"]), ("fgr.mkv", ["-c:v", "libx264", "-crf", "8", "-preset", "veryfast"])):
    if os.path.exists(f"{src}/{v}"): P.append(subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", f"{src}/{v}", "-vf", f"select='{sel}',setpts=N/30/TB", "-r", "30", "-an", *c, f"{out}/{v}"]))
assert not any(p.wait() for p in P)
at = {k: n for n, k in enumerate(keep)}; W = []
for w in json.load(open(f"{src}/words.json")):
    k = int(w[0] * 30)
    while k < N and k not in at: k += 1
    if k in at: W.append([round(at[k] / 30, 2), w[1]])
json.dump(W, open(f"{out}/words.json", "w")); K, t, raw = json.load(open(f"{src}/keep.json")), 0, []
for x, y in K: raw += [round(x * 30) + z for z in range(round(y * 30) - round(x * 30))]
R = []
for k in keep:
    if k < len(raw):
        z = raw[k]
        if R and R[-1][1] == z: R[-1][1] = z + 1
        else: R.append([z, z + 1])
json.dump([[x / 30, y / 30] for x, y in R], open(f"{out}/keep.json", "w")); json.dump([p for p in np.cumsum([r - p for p, r in runs]).tolist()], open(f"{out}/joins.json", "w"))
print(out, f"{N / 30:.1f} s -> {len(keep) / 30:.1f} s, {len(runs) - 1} pauses cut")

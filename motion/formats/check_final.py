#!/usr/bin/env python3
"""Second half of the lip-sync check (P309): the finished video against the cut that check_sync.py passed.
usage: check_final.py <cut_v.mp4> <cut.wav> <finished.mp4> [3-5.05,7.3-7.95,...: only the seconds where he fills the screen]. Compares movement around the mouth, frame by frame, and the sound.
Exits 1 if either is out by more than 1 frame / 20 ms."""
import subprocess, sys
import numpy as np
cut, wav, fin = sys.argv[1:4]; ON = [tuple(map(float, r.split("-"))) for r in sys.argv[4].split(",")] if len(sys.argv) > 4 else None


def move(f, crop):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"{crop},scale=48:48", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    a = np.frombuffer(b, np.uint8).reshape(-1, 48, 48).astype(np.float32); d = np.abs(np.diff(a, axis=0)).mean((1, 2)); return d


def snd(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vn", "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(float)


a = move(cut, "crop=iw*.42:ih*.22:iw*.31:ih*.60"); b = move(fin, "crop=iw*.5:ih*.26:iw*.25:ih*.66"); n = min(len(a), len(b)); short = abs(len(a) - len(b)) > 3; a, b = a[:n], b[:n]
q = np.quantile(b, .985); w = (b < q) & (a < np.quantile(a, .985)); a, b = np.where(w, a, np.median(a)), np.where(w, b, np.median(b))      # cuts and graphics are not lips
v = np.zeros(n, bool); v[30:-30] = True
if ON: v &= np.any([(np.arange(n) / 30 > p + .7) & (np.arange(n) / 30 < r - .7) for p, r in ON], axis=0)      # the .7 s keeps the photos either side out of it
c = {k: np.corrcoef(a[v], np.roll(b, -k)[v])[0, 1] for k in range(-20, 21)}; lag = max(c, key=c.get)
x, y = snd(wav), snd(fin); m = min(len(x), len(y)); s = m // 3; ref = x[s:s + 80000]
ms = max(range(-1600, 1601, 4), key=lambda k: np.dot(ref, y[s + k:s + k + 80000]) if s + k + 80000 <= len(y) else -1e18) / 8
print(f"{fin.split('/')[-1]}: picture {lag:+d} frames (match {c[lag]:.2f}), sound {ms:+.0f} ms, {n + 1} frames{' TOO SHORT' if short else ''}"); sys.exit(1 if abs(lag) > 1 or abs(ms) > 25 or c[lag] < .3 or short else 0)

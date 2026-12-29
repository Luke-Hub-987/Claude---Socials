#!/usr/bin/env python3
"""Lip-sync check (P309). Every picture has to be the raw frame that belongs to the sound at that moment.
usage: check_sync.py <raw take> <keep.json> <finished video or cut> [--wav cut.wav]
Give it the plain cut, before any graphics go on. The graphics scripts use that cut frame for frame.
Exits 1 if any sampled frame is more than 1 frame off, or the sound is more than 20 ms off."""
import json, subprocess, sys
import numpy as np
a = sys.argv; raw, keep, cut = a[1:4]; wav = a[a.index("--wav") + 1] if "--wav" in a else cut
k = json.load(open(keep))


def pic(f):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "fps=30,scale=90:160", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, 160, 90).astype(np.float32)


def snd(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vn", "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(float)


R, C = pic(raw), pic(cut); want = np.concatenate([np.arange(round(x * 30), round(y * 30)) for x, y in k])
off = []
for n in range(4, min(len(want), len(C)), 12):
    w = np.arange(max(0, want[n] - 200), min(len(R), want[n] + 201)); off.append(int(w[np.argmin([np.abs(R[i] - C[n]).mean() for i in w])] - want[n]))
off = np.array(off); r, c = snd(raw), snd(wav); t, late = 0, []
for x, y in k:
    m = int((y - x) * 8000); q = c[int(t * 8000):int(t * 8000) + m][600:-600]; s0 = int(x * 8000) + 600
    late.append(max(range(-1600, 1601, 4), key=lambda s: np.dot(q, r[s0 + s:s0 + s + len(q)]) if s0 + s >= 0 and s0 + s + len(q) <= len(r) else -1e18) / 8); t += y - x
bad = (np.abs(off) > 1).sum(); ms = float(np.median(late))
print(f"{len(off)} frames checked, {bad} out of place (worst {np.abs(off).max()} frames); sound {ms:+.0f} ms; frames {len(C)} for {len(want)} wanted")
sys.exit(1 if bad or abs(ms) > 20 else 0)

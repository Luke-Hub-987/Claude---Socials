#!/usr/bin/env python3
"""The edit scorecard (P319, Briar's method): 5 questions out of 100, plus yes/no fails, all taken from things Luke has sent back.
usage: edit.py <video.mp4> [match.csv]     prints the score, and the second where each point was lost. Exits 1 if it's sent back.
  1 something new on screen at least every 4 seconds   2 no quiet gaps   3 no blank, white or empty screens, and no empty space above his head (P322)   4 a cut-out pops in during the first 3 seconds
  5 the picture shows what he's saying: judged by eye, one line a scene in match.csv (start,ok,what's on screen,what he says)
Pass: average over 90 and nothing under 70. Then the yes/no fails from checks.csv; any one of them sends it back whatever the score:
lips out of sync (check_final.py), a stock photo, a readable surname on someone struggling, text over a face.
"cleared" is separate: a video can pass and still not be allowed out until its photos are licensed."""
import csv, os, subprocess, sys
import numpy as np
F, GW, GH = 10, 18, 32; EMPTY = .035


def picture(f):
    b = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-i", f, "-vf", f"fps={F},scale={GW*4}:{GH*4}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, GH * 4, GW * 4, 3).astype(np.float32)


def arrivals(v):
    """times when part of the picture changes and stays changed: a cut, a pop-in, new text. A moving mouth or hand doesn't count"""
    B = v.reshape(len(v), GH, 4, GW, 4, 3).mean((2, 4)); out = []; s = np.zeros(len(B))
    for t in range(2, len(B) - 5):
        a, b = B[max(0, t - 4):t], B[t + 1:t + 5]; d = np.abs(np.median(a, 0) - np.median(b, 0)).max(-1); s[t] = ((d > 24) & (a.std(0).max(-1) < 9) & (b.std(0).max(-1) < 9)).mean()
    for t in range(1, len(s) - 1):
        if s[t] >= .025 and s[t] == s[max(0, t - 2):t + 3].max() and (not out or t / F - out[-1] >= .25): out.append(t / F)
    return out


def quiet(f, over=.3):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vn", "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(float); n = 160; e = 10 * np.log10((a[:len(a) // n * n].reshape(-1, n) ** 2).mean(1) + 1)
    q = e < np.percentile(e, 90) - 24; out = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j]: j += 1
        if (j - i) * .02 > over and j < len(q) - 5: out.append((i * .02, (j - i) * .02))
        i = max(j, i + 1)
    return out


def grade(f, match=None):
    v = picture(f); T = len(v) / F; A = [0] + arrivals(v) + [T]; R = {}; W = {}; mm = lambda t: f"{int(t)//60}:{t%60:04.1f}"
    gaps = [(a, b - a) for a, b in zip(A, A[1:]) if b - a > 4]; R["something new every 4 s"] = 100 * (1 - sum(g - 4 for _, g in gaps) / T * 2); W["something new every 4 s"] = [f"{mm(a)} nothing for {g:.1f} s" for a, g in gaps]
    Q = quiet(f); R["no quiet gaps"] = 100 - 100 * sum(d for _, d in Q) / T * 5; W["no quiet gaps"] = [f"{mm(a)} {d:.2f} s" for a, d in Q]
    g = v.mean(-1); top = g[:, :int(GH * 4 * .42)]; edge = (np.abs(np.diff(top, axis=2)) > 7).mean((1, 2)); empty = np.convolve(edge < EMPTY, np.ones(5), "same") >= 4      # car roof, plain sky, nothing to look at
    pale = ((v.min(-1) > 205).mean((1, 2)) > .45) | empty; R["no blank, white or empty screens"] = 100 - 100 * pale.mean() * 4; st = [i for i in range(len(pale)) if pale[i] and (i == 0 or not pale[i - 1])]; W["no blank, white or empty screens"] = [f"{mm(i / F)}" for i in st]
    k = any(0 < a <= 3 for a in A); R["something pops in for the hook"] = 100 * k; W["something pops in for the hook"] = ["nothing arrives in the first 3 s"]
    if match and os.path.exists(match):
        M = list(csv.DictReader(open(match))); R["picture shows what he's saying"] = 100 * sum(float(m["ok"]) for m in M) / len(M); W["picture shows what he's saying"] = [f"{m['start']} {m['screen']} while he says \"{m['says']}\"" for m in M if float(m["ok"]) < 1]
    return {k: max(0, min(100, x)) for k, x in R.items()}, W, T, len(A) - 2


if __name__ == "__main__":
    R, W, T, n = grade(*sys.argv[1:3]); av = np.mean(list(R.values())); me = os.path.splitext(os.path.basename(sys.argv[2]))[0] if len(sys.argv) > 2 else ""
    C = next((r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "checks.csv"))) if r["video"] == me), None); bad = [q.replace("_", " ") for q in ("lips_out", "stock_photo", "surname", "text_over_face") if C and C[q] != "no"]
    ok = av > 90 and min(R.values()) >= 70 and not bad
    print(f"{'PASS     ' if ok else 'SENT BACK'} {av:3.0f}  {sys.argv[1]}  ({T:.0f} s, {n} changes)")
    for k, x in R.items(): print(f"   {x:3.0f}  {k}" + ("" if x > 99.5 else ": " + "; ".join(W[k][:6]) + (f"; and {len(W[k])-6} more" if len(W[k]) > 6 else "")))
    if bad: print("   FAIL " + ", ".join(bad))
    if C and C["cleared"] != "yes": print("   NOT TO BE POSTED YET: photos not licensed")
    sys.exit(not ok)

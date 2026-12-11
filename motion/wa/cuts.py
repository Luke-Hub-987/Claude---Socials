#!/usr/bin/env python3
"""Keep segments for a Working Athlete take (P280 v2: no clipped word endings).

usage: cuts.py <wav 16k mono> <tx.json> <end_time|0> [--report]
Pauses between words longer than about 0.25 s are cut. Each phrase keeps its
tail: the cut starts 0.15 s after the last frame that is still above the
car-noise floor + 10 dB (a low threshold, so soft final consonants such as
s, t, f count as speech), and the next phrase starts 0.08 s before its first
such frame. --report prints, per cut, how much audio follows the last word
and whether the last 40 ms is still loud (a clipped ending).
"""
import json, sys, wave
import numpy as np

import os
TAIL, HEAD, MINGAP = 0.15, 0.08, 0.12
GAP = float(os.environ.get("CUT_GAP", "0.25"))   # pauses longer than this are cut (Luke 11 Dec: 0.35)


def load(wav):
    w = wave.open(wav); sr = w.getframerate()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    hop = sr // 100; n = len(a) // hop
    db = 20 * np.log10(np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) for i in range(n)]) + 1)
    return db


def keep_segments(db, words, end_cut):
    floor = np.percentile(db, 15)
    n = len(db)
    v = db > floor + 22                                   # voiced speech
    sv = np.array([v[max(0, i - 3):i + 5].sum() >= 6 for i in range(n)])
    soft = db > floor + 14                                # soft consonants (s, t, f) and breathy endings
    W = [w for w in words if not end_cut or w[0] < end_cut]

    def speech_end(t0, t1):
        idx = [i for i in range(max(0, int(t0 * 100)), min(n, int(t1 * 100))) if sv[i]]
        if not idx:
            return t0
        k = idx[-1] + 1; hole = 0; lim = k + 30            # extend through soft frames, up to 0.3 s
        while k < min(n, lim):
            if soft[k]:
                hole = 0
            else:
                hole += 1
                if hole > 3:
                    k -= hole - 1; break
            k += 1
        return k / 100

    def speech_start(t0, t1):
        idx = [i for i in range(max(0, int(t0 * 100)), min(n, int(t1 * 100))) if sv[i]]
        if not idx:
            return t1
        k = idx[0]; lim = k - 15                          # soft onsets, up to 0.15 s back
        while k > max(0, lim) and soft[k - 1]:
            k -= 1
        return k / 100

    cuts = []
    for (s0, e0, _), (s1, e1, _) in zip(W, W[1:]):
        if s1 - e0 < GAP:
            continue
        a0 = speech_end(e0 - 0.3, min(e0 + 0.3, s1))
        b0 = speech_start(max(a0, s1 - 0.3), s1 + 0.3)
        c0, c1 = max(a0, e0 + 0.02) + TAIL, b0 - HEAD
        while c0 < c1 - MINGAP and db[max(0, int(c0 * 100) - 4):int(c0 * 100)].max() > floor + 22:
            c0 += 0.01                                    # never cut while the word is still sounding
        if c1 - c0 > MINGAP:
            cuts.append((c0, c1))
    start = max(0.0, speech_start(max(0, W[0][0] - 0.3), W[0][0] + 0.3) - HEAD)
    lim_end = (end_cut - 0.12) if end_cut else W[-1][1] + 0.5
    end = max(speech_end(W[-1][1] - 0.3, min(W[-1][1] + 0.5, lim_end)), W[-1][1] + 0.02) + TAIL
    if end_cut:
        end = min(end, end_cut - 0.08)
    keep, cur = [], start
    for a, b in cuts:
        keep.append([round(cur, 2), round(a, 2)]); cur = b
    keep.append([round(cur, 2), round(end, 2)])
    return keep, floor


def report(db, words, keep, floor):
    bad = []
    for a, b in keep:
        ws = [w for w in words if a - 0.05 <= w[0] < b]
        if not ws:
            continue
        last = ws[-1]
        tail_db = db[max(0, int(b * 100) - 4):int(b * 100)].max() if int(b * 100) > 4 else 0
        loud = tail_db > floor + 22
        margin = b - last[1]
        if loud:
            bad.append((b, last[2], round(margin, 2)))
        print(f"  seg {a:6.2f}-{b:6.2f} last word{last[2]!r:>14} ends {last[1]:6.2f}  +{margin:4.2f}s after  tail {'LOUD' if loud else 'quiet'}")
    return bad


if __name__ == "__main__":
    wav, txf, endc = sys.argv[1], sys.argv[2], float(sys.argv[3])
    words = [tuple(w) for s in json.load(open(txf)) for w in s["w"]]
    db = load(wav)
    keep, floor = keep_segments(db, words, endc)
    if "--report" in sys.argv:
        bad = report(db, words, keep, floor)
        print("clipped endings:", bad or "none", file=sys.stderr)
    else:
        print(json.dumps(keep))
    print(f"{len(keep)} segs, {sum(b - a for a, b in keep):.1f}s", file=sys.stderr)

#!/usr/bin/env python3
"""Cut one take: usage cut_take.py <raw.MOV> <words.json> <16k wav> <ranges json> <out dir>
Ranges are raw seconds in the order they play. Picture and sound are cut piece by piece in that same order (P309),
pauses over 0.22 s go, and the clean-up filter's 25 ms delay is taken out. Writes cut_v.mp4, cut.wav, keep.json, words.json."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../wa")); os.environ["CUT_GAP"] = "0.22"
from cuts import keep_segments, load
raw, wj, wav, rj, out = sys.argv[1:6]; os.makedirs(out, exist_ok=True)
W = [(w["s"], w["e"], w["w"].strip()) for w in json.load(open(wj))]; db = load(wav); keep, words, t = [], [], 0
for a, b in json.loads(rj):
    ws = [w for w in W if a <= w[0] < b]
    for x, y in ([[a, b]] if os.environ.get("EXACT") else keep_segments(db, ws, 0)[0]):          # EXACT=1: the ranges are the cut list
        x, y = max(round(x * 30) / 30, 0), round(y * 30) / 30
        words += [[round(t + max(0, w[0] - x), 2), w[2]] for w in ws if x - .09 <= w[0] < y]; keep.append([x, y]); t += y - x
json.dump(keep, open(f"{out}/keep.json", "w")); json.dump(words, open(f"{out}/words.json", "w")); n = len(keep)
v = f"[0:v]split={n}" + "".join(f"[s{i}]" for i in range(n)) + ";" + "".join(f"[s{i}]trim=start_frame={round(a*30)}:end_frame={round(b*30)},setpts=PTS-STARTPTS[x{i}];" for i, (a, b) in enumerate(keep)) + "".join(f"[x{i}]" for i in range(n)) + f"concat=n={n}:v=1[v]"
s = "".join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={b-a-.015:.3f}:d=0.015[a{i}];" for i, (a, b) in enumerate(keep)) + "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1,highpass=f=80,afftdn=nf=-30,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,atrim=start=0.025,asetpts=PTS-STARTPTS,apad=pad_dur=0.025[a]"
p = [subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", raw, "-filter_complex", v, "-map", "[v]", "-r", "30", "-c:v", "libx264", "-crf", "9", "-preset", "veryfast", f"{out}/cut_v.mp4"]),
     subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", raw, "-vn", "-filter_complex", s, "-map", "[a]", f"{out}/cut.wav"])]
assert not any(q.wait() for q in p)
print(out, n, "pieces", round(t, 1), "s:", " ".join(f"{a}:{b}" for a, b in words))

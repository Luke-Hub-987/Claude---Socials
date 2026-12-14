"""python3 qa9.py <mp4> [raw duration...]: duration, A/V lengths, max non-speech gap, a frame strip."""
import json, subprocess, sys, numpy as np
mp4 = sys.argv[1]; raw = sum(float(x) for x in sys.argv[2:])
pr = lambda s: subprocess.run(["ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=duration,width,height,r_frame_rate,color_primaries", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout.strip()
a = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
x = np.frombuffer(a, np.int16).astype(np.float32) / 32768
hop = 160; n = len(x) // hop
db = 20 * np.log10(np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, 1)) + 1e-9)
thr = np.percentile(db, 8) + 11
q = db < thr; best = cur = 0; at = 0
for i in range(5, n - 5):
    cur = cur + 1 if q[i] else 0
    if cur > best: best, at = cur, i
v, au = pr("v:0"), pr("a:0")
d = float(au.split(",")[-1]) if au else 0
print(json.dumps(dict(file=mp4.split("/")[-1], video=v, audio=au, raw_s=round(raw, 1), final_s=round(d, 2),
      dead_air_removed=f"{(1 - d / raw) * 100:.0f}%" if raw else None, max_gap_s=round(best / 100, 2), gap_at_s=round((at - best) / 100, 2))))

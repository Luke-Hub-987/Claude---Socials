#!/usr/bin/env python3
"""The control (P310): Luke in the car, the title in TikTok's text for 5 seconds, nothing else. Same tight cut and same sound as the edited one, so only the edit is being tested (P319).
usage: plain.py <work dir> <cereal|bread|coffee|pasta> <out.mp4>"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from look import *
work, n, out = sys.argv[1:4]; os.chdir(work); T = f"t2_{n}/"
t = Image.fromarray(tiktok({"cereal": ["Cereal, not dinner,", "before GAA at 7:30"], "bread": ["Don't cut bread in January", "if you play GAA"], "coffee": ["Stop running 18K", "on a black coffee"], "pasta": ["Pasta at 12 is too late", "for a 2pm match"]}[n], 64))
im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); im.alpha_composite(t, ((W - t.width) // 2, 330)); im.save(f"pl_{n}.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", T + "cut_v.mp4", "-i", T + "cut.wav", "-i", f"pl_{n}.png", "-filter_complex", "[0:v]scale=1080:1920:flags=lanczos,eq=gamma=1.1,format=gbrp[b];[b][2:v]overlay=format=rgb:enable='lt(t,5)',scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]", "-map", "[v]", "-map", "1:a",
    "-af", "volume=-1dB,aresample=192000,alimiter=limit=0.8:attack=4:release=60:level=0:latency=1,aresample=48000", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-maxrate", "12M", "-bufsize", "24M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)

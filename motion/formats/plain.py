#!/usr/bin/env python3
"""The control (P310): Luke in the car, the title for 5 seconds, nothing else. usage: plain.py <work dir> <cereal|bread|coffee|pasta> <out.mp4>"""
import sys, os, subprocess
from PIL import Image
sys.argv, (work, n, out) = [sys.argv[0], sys.argv[1], "/tmp", "--none"], sys.argv[1:4]
from importlib import util
sp = util.spec_from_file_location("o", os.path.join(os.path.dirname(os.path.abspath(__file__)), "oneshots.py")); src = open(sp.origin).read().split("\nfor n, (name")[0]
g = {}; exec(src.replace("os.chdir(work)", f"os.chdir({work!r})"), g)
t = {"cereal": 1, "bread": 2, "coffee": 5, "pasta": 6}[n]; p = g["pill"](g["O"][t][1], 62); im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); im.alpha_composite(p, ((1080 - p.width) // 2, 330)); im.save(f"pl_{n}.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"t_{n}/cut_v.mp4", "-i", f"t_{n}/cut.wav", "-i", f"pl_{n}.png", "-filter_complex", "[0:v]scale=1080:1920:flags=lanczos,eq=gamma=1.1,format=gbrp[b];[b][2:v]overlay=format=rgb:enable='lt(t,5)',scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]", "-map", "[v]", "-map", "1:a",
    "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-maxrate", "12M", "-bufsize", "24M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out], check=True)

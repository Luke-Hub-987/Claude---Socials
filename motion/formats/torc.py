#!/usr/bin/env python3
"""What's it actually like to climb Torc Mountain: raw clips in order, minutes on screen from the phone's own clock.
usage: torc.py <work dir with mz_*.mp4> <out.mp4>"""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont
os.chdir(sys.argv[1]); out = sys.argv[2]
B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
# clip, in, out, label (minutes since the first mountain clip, 13:25), gain dB
C = [("1470", 1.45, 6.95, None, 0), ("1471", 0.0, 4.4, "2 min", 4), ("1471", 5.35, 7.6, "2 min", 4),
     ("1472", 1.0, 6.2, "10 min", 5), ("1472", 6.6, 10.5, "10 min", 5), ("1473", 6.9, 9.4, "21 min", 7),
     ("1474", 7.7, 12.2, "28 min", -1), ("1475", 0.7, 6.9, "31 min", -1), ("1476", 7.3, 10.6, "39 min", 0), ("1476", 13.8, 16.4, "39 min", 0),
     ("1479", 0.5, 2.4, "54 min", 0), ("1479", 5.2, 7.9, "54 min", 0), ("1480", 31.5, 35.5, "58 min, the top", 0), ("1480", 35.8, 39.6, "58 min, the top", 0), ("1481", 0.2, 4.4, "58 min, the top", 0)]


def png(lines, fs, name, bg, fg, font=B, y=0):
    f = ImageFont.truetype(font, fs); im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    w = max(d.textlength(t, font=f) for t in lines) + 72; h = int(len(lines) * fs * 1.2) + 44
    d.rounded_rectangle([540 - w / 2, y, 540 + w / 2, y + h], 20, fill=bg)
    for i, t in enumerate(lines): d.text((540, y + 22 + fs * 1.2 * (i + .5)), t, font=f, fill=fg, anchor="mm")
    im.save(name)


png(["What's it actually like", "to climb Torc Mountain?"], 60, "lt.png", (36, 139, 242, 255), "white", SB, 250)
labs = sorted({c[3] for c in C if c[3]})
for i, l in enumerate(labs): png([l], 88, f"l{i}.png", (255, 255, 255, 255), (17, 24, 39), B, 270)
fc, inp, v = [], [], []
for i, (c, a, b, l, g) in enumerate(C):
    inp += ["-ss", str(a), "-t", str(round(b - a, 3)), "-i", f"mz_{c}.mp4"]
n = len(C); inp += ["-i", "lt.png"] + sum([["-i", f"l{i}.png"] for i in range(len(labs))], [])
use = {}
for i, c in enumerate(C): use.setdefault(n + 1 + labs.index(c[3]) if c[3] else (n if i == 0 else None), []).append(i)
for k, L in use.items():
    if k is None: continue
    fc.append(f"[{k}:v]split={len(L)}" + "".join(f"[p{i}]" for i in L))
for i, (c, a, b, l, g) in enumerate(C):
    base = f"[{i}:v]setpts=PTS-STARTPTS,fps=30,setsar=1,eq=brightness=-0.05:contrast=1.04:saturation=0.82"
    fc.append(base + (f"[b{i}];[b{i}][p{i}]overlay=0:0,format=yuv420p[v{i}]" if (l or i == 0) else f",format=yuv420p[v{i}]"))
    fc.append(f"[{i}:a]asetpts=PTS-STARTPTS,aresample=48000,volume={g}dB,highpass=f=140,afade=t=in:d=0.03,afade=t=out:st={b - a - .05:.2f}:d=0.05,aformat=channel_layouts=stereo[a{i}]")
fc.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][ac];[ac]afftdn=nr=8:nf=-28,dynaudnorm=f=400:g=9:p=0.8:m=6,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "16M", "-bufsize", "32M",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
print(sum(c[2] - c[1] for c in C))

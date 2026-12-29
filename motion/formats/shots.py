#!/usr/bin/env python3
"""The same idea with no talking: a one-shot and a quick-cut list. usage: shots.py <work dir with mz_*.mp4> <out dir>"""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont
os.chdir(sys.argv[1]); out = sys.argv[2]
B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
GR = "eq=brightness=-0.05:contrast=1.04:saturation=0.82"


def boxed(items, name):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for lines, fs, y, blue in items:
        f = ImageFont.truetype(SB if blue else B, fs); w = max(d.textlength(t, font=f) for t in lines) + 72; h = int(len(lines) * fs * 1.2) + 44
        d.rounded_rectangle([540 - w / 2, y, 540 + w / 2, y + h], 20, fill=(36, 139, 242, 255) if blue else "white")
        for i, t in enumerate(lines): d.text((540, y + 22 + fs * 1.2 * (i + .5)), t, font=f, fill="white" if blue else (17, 24, 39), anchor="mm")
    im.save(name)


def run(clips, name):
    inp, fc = [], []
    for i, (c, a, dur, png) in enumerate(clips): inp += ["-ss", str(a), "-t", str(dur), "-i", f"mz_{c}.mp4"]
    for *_, png in clips: inp += ["-i", png]
    n = len(clips)
    for i, (c, a, dur, png) in enumerate(clips):
        fc.append(f"[{i}:v]setpts=PTS-STARTPTS,fps=30,setsar=1,{GR}[b{i}];[b{i}][{n + i}:v]overlay=0:0,format=yuv420p[v{i}]")
        fc.append(f"[{i}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,highpass=f=120,afade=t=in:d=0.03,afade=t=out:st={dur - .05}:d=0.05[a{i}]")
    fc.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][ac];[ac]loudnorm=I=-20:TP=-2,aresample=48000[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "16M", "-bufsize", "32M",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{out}/{name}"], check=True)


boxed([(["Want a 3:45 marathon?", "Don't run with the 3:45 pacer"], 54, 290, True),
       (["54 min at 10K", "1:46 at 20K", "2:39 at 30K", "3:32 at 40K"], 56, 1195, False)], "os.png")
run([("1468", 0.0, 6.2, "os.png")], "oneshot.mp4")
boxed([(["4 times to write on your hand", "for a 3:45 marathon"], 54, 300, True)], "q0.png")
for i, (a, b) in enumerate([("10K", "54 minutes"), ("20K", "1:46"), ("30K", "2:39"), ("40K", "3:32")]):
    boxed([([f"{a}: {b}"], 84, 320, False)], f"q{i + 1}.png")
boxed([(["Not going for 3:45?"], 54, 300, True), (["Your own 4 times, free", "Link in our bio"], 50, 440, False)], "q5.png")
run([("1468", 2.2, 2.4, "q0.png"), ("1469", 1.0, 1.8, "q1.png"), ("1473", 12.0, 1.8, "q2.png"), ("1476", 11.3, 1.8, "q3.png"), ("1481", 0.6, 1.8, "q4.png"), ("1481", 5.6, 2.4, "q5.png")], "quickcuts.mp4")

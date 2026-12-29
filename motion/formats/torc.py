#!/usr/bin/env python3
"""What's it actually like to climb Torc Mountain, version 5 (P312, P313): him pointing at it, the photo of Torc 2 seconds in (Luke, 29 Dec), then the landmarks in order.
No music. Wind taken down with DeepFilterNet (dn/df). Text in TikTok's own font and box shape.
usage: torc.py <work dir: mz_*.mp4, dn/out/*.wav, dn/TikTokSans-600.ttf, px/t/torc_big.jpg> <out.mp4>
Cleaned sound: extract each clip to 48 kHz mono, then `df -D -a 22 -o dn/out dn/in/*.wav` (-D keeps it in sync)."""
import sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir(sys.argv[1]); out = sys.argv[2]; SR = 48000
TT = ["What's it actually like", "to climb Torc Mountain?"]
# clip, in, out, text (minutes since 13:25), picture (None = the clip itself). Whole numbers of frames only (P309)
C = [("1482", 2.8, 4.8, TT, None), ("1482", 4.8, 6.3, TT, "photo"), ("1482", 6.3, 10.7, TT, None), ("1471", 5.4, 7.6, ["2 min"], None), ("1472", 1.0, 4.4, ["10 min"], None), ("1473", 2.1, 4.9, ["21 min"], None), ("1473", 7.2, 9.4, ["21 min"], None),
     ("1474", 2.1, 6.2, ["28 min"], None), ("1474", 7.7, 10.0, ["28 min"], None), ("1475", 0.8, 6.2, ["31 min"], None), ("1476", 1.2, 6.3, ["39 min"], None), ("1476", 13.6, 16.4, ["39 min"], None),
     ("1479", 0.5, 2.4, ["54 min"], None), ("1479", 5.4, 7.7, ["54 min"], None), ("1481", 0.2, 4.0, ["58 min, the top"], None), ("1480", 35.8, 39.6, ["58 min, the top"], None)]


def tiktok(lines, fs, name, y):
    """white box that hugs each line, all corners rounded, like the app's own text"""
    k = 3; f = ImageFont.truetype("dn/TikTokSans-600.ttf", fs * k); m = Image.new("L", (1080 * k, 1920 * k), 0); d = ImageDraw.Draw(m); lh = int(fs * 1.32) * k; px, py = int(fs * .42) * k, int(fs * .16) * k
    ws = [d.textlength(t, font=f) for t in lines]
    for i, w in enumerate(ws): d.rectangle([540 * k - w / 2 - px, y * k + i * lh - py, 540 * k + w / 2 + px, y * k + (i + 1) * lh + py], fill=255)
    r = fs * .2 * k; m = m.filter(ImageFilter.GaussianBlur(r)).point(lambda v: 255 if v > 127 else 0)
    im = Image.new("RGBA", m.size, (255, 255, 255, 0)); im.putalpha(m); d = ImageDraw.Draw(im)
    for i, t in enumerate(lines): d.text((540 * k, y * k + (i + .5) * lh), t, font=f, fill=(0, 0, 0, 255), anchor="mm")
    im.resize((1080, 1920), Image.LANCZOS).save(name)


names = {}
for *_, t, _p in C:
    if tuple(t) not in names: names[tuple(t)] = f"tk{len(names)}.png"; tiktok(t, 62 if len(t) > 1 else 72, names[tuple(t)], 180 if len(t) > 1 else 260)
im = Image.open("px/t/torc_big.jpg").convert("RGB"); h = im.height; w = int(h * 9 / 16); x = int(im.width * .30 - w / 2); W2 = int(w * 1.3)
im.crop((x, 0, x + W2, h)).resize((int(1920 * W2 / h) // 2 * 2, 1920), Image.LANCZOS).save("torcphoto.png")

# sound: each piece brought to the same speaking level, short fades, then one limiter for the lot
A, J = [], []
for c, a, b, *_ in C:                      # pieces that run straight on are one piece of sound
    if J and J[-1][0] == c and J[-1][2] == a: J[-1][2] = b
    else: J.append([c, a, b])
for c, a, b in J:
    n = round((b - a) * SR); s = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"dn/out/{c}.wav", "-af", "highpass=f=110,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=3.5", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
    s = s[round(a * SR):round(a * SR) + n].copy(); fr = np.sqrt((s[:n // 960 * 960].reshape(-1, 960) ** 2).mean(1)); loud = np.sqrt((np.sort(fr)[-max(8, len(fr) // 3):] ** 2).mean())
    s *= min(.13 / loud, 10 ** (18 / 20)) if c != "1481" else 1.3; k = int(.012 * SR); s[:k] *= np.linspace(0, 1, k); s[-k:] *= np.linspace(1, 0, k); A.append(s)
np.concatenate(A).astype(np.float32).tofile("torc.f32")

inp, fc = [], []; T = sum(b - a for _, a, b, *_ in C)
for i, (c, a, b, t, p) in enumerate(C): inp += ["-loop", "1", "-framerate", "30", "-t", f"{b - a:.3f}", "-i", "torcphoto.png"] if p else ["-ss", str(a), "-t", f"{b - a:.3f}", "-i", f"mz_{c}.mp4"]
n = len(C)
for *_, t, _p in C: inp += ["-i", names[tuple(t)]]
for i, (c, a, b, t, p) in enumerate(C):
    v = f"crop=1080:1920:'(iw-1080)*(0.1+0.8*t/{b - a:.2f})':0" if p else "eq=brightness=-0.05:contrast=1.04:saturation=0.82"
    fc.append(f"[{i}:v]setpts=PTS-STARTPTS,fps=30,setsar=1,{v}[b{i}];[b{i}][{n + i}:v]overlay=0:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v{i}]")
fc.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v];[{2 * n}:a]acompressor=threshold=0.12:ratio=3:attack=8:release=160:makeup=1.6,volume=8.6dB,alimiter=limit=0.8:attack=4:release=80:level=0[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "torc.f32", "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "9M", "-bufsize", "18M",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-movflags", "+faststart", out], check=True)
print(round(T, 2), "s")

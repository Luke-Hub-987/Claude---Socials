#!/usr/bin/env python3
"""One-shots (P310, P318): test an idea before filming it. One real photo that makes you feel the title, the title alone for 1.6 s, then the answer to 7.5 s.
All the words are in TikTok's own text style. usage: oneshots.py <work dir> <out dir> [n ...] [--still]. Silent track: add a sound in the app when posting."""
import sys, os, subprocess
import cv2, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from look import *
work, out = sys.argv[1:3]; still = "--still" in sys.argv; pick = [int(a) for a in sys.argv[3:] if a.isdigit()]; os.chdir(work); cv2.setNumThreads(1); D = 7.5
# n: name, title, answer lines, (photo, x, y, zoom, space added on top), title y, answer y
O = {
 1: ("cereal", ["Cereal, not dinner,", "before GAA at 7:30"], ["1:00 rice or pasta", "6:00 big bowl of cereal", "9:00 dinner"], ("00252e3f", .47, .5, 1.0, 0), 270, 520),
 2: ("bread", ["Don't cut bread in January", "if you play GAA"], ["Bread, spuds or rice", "the day before training", "and the day of it"], ("00255e3e", .22, .6, 1.0, 0), 330, 1390),
 3: ("pacer-345", ["Want a 3:45 marathon?", "Don't run with the 3:45 pacer"], ["10K sign: 54:00", "20K sign: 1:46", "30K sign: 2:39", "40K sign: 3:32"], ("ph/pacer345.jpg", .48, .5, 1.0, 0), 1080, 1310),
 4: ("cramp", ["Salt won't fix your", "70-minute calf cramp"], ["Now: stretch it, toes back", "After the warm-up: 30g of carbs", "Half-time: 30g of carbs"], ("00251bc6", .54, 0, 1.75, 0), 1060, 1290),
 5: ("coffee", ["Stop running 18K", "on a black coffee"], ["An hour before:", "coffee, a bagel and honey", "No time? Big orange juice"], ("co3_4", .5, .5, 1.0, 0), 330, 1330),
 6: ("pasta", ["Pasta at 12 is too late", "for a 2pm match"], ["10:30 pasta, or 2 bagels and jam", "After the warm-up: a banana", "Half-time: another one"], ("00257639", .36, .2, 1.12, 0), 1080, 1310),
 7: ("wall", ["Where the 32K marathon", "wall actually starts"], ["20 minutes in", "That's your first gel", "Then one every 30 minutes"], ("dm2_7", .47, .5, 1.0, 0), 330, 1390),
 8: ("430", ["Want a 4:30 marathon?", "Walk every drink station"], ["10K 1:05, 20K 2:08", "30K 3:11, 40K 4:14", "and that's with the walks"], ("dm2_4", .43, .3, 1.1, 0), 1060, 1290),
 9: ("wait10", ["Want to quit your marathon", "at 30K? Wait 10 minutes"], ["Now: a gel and some water", "Then: just the next lamppost", "10 minutes: now you can decide"], ("dg1_8", .26, .3, 1.25, 0), 1060, 1290),
 10: ("gels", ["One gel an hour is too few", "for a marathon"], ["Average runner: under 1 an hour", "Aim for: 2 an hour", "Start on your long runs"], ("0025712e", .54, .1, 1.1, 0), 1080, 1310),
}
for n, (name, title, lines, (ph, cx, cy, z, top), ty, ay) in O.items():
    if pick and n not in pick: continue
    big = cover(ph if "/" in ph else f"px/n/{ph}.jpg", 2 * W, 2 * H, cx, cy, z)
    if top: big = above(big, 2 * top)
    if n == 1: c = Image.fromarray(big).convert("RGBA"); b = Image.fromarray(prop("ct/cereal.png", 1700, -4)); c.alpha_composite(b, (W - b.width // 2, 2 * 1290 - b.height // 2)); big = np.array(c.convert("RGB"))      # the bowl on the pitch
    k = np.clip((1500 - np.arange(2 * H)) / 1200, 0, 1)[:, None, None]; big = (big * (1 - .25 * k)).astype(np.uint8); Image.fromarray(big).save(f"os_{n}.bmp")
    A = np.zeros((H, W, 4), np.uint8); A = Image.fromarray(A); t = Image.fromarray(tiktok(title, 64)); assert t.width < W, name; A.alpha_composite(t, ((W - t.width) // 2, ty)); B = A.copy(); b = Image.fromarray(tiktok(lines, 58)); assert b.width < W and ay + b.height < 1700, (name, b.size); B.alpha_composite(b, ((W - b.width) // 2, ay))
    A.save(f"os_{n}a.png"); B.save(f"os_{n}b.png")
    fc = f"[0:v]zoompan=z='1+0.0007*on':x='iw/2-(iw/zoom/2)':y='ih*0.45-(ih/zoom*0.45)':d={int(D * 30)}:s={W}x{H}:fps=30,setsar=1[b];[b][1:v]overlay=format=rgb:enable='lt(t,1.6)'[c];[c][2:v]overlay=format=rgb:enable='gte(t,1.6)'"; i3 = ["-i", f"os_{n}.bmp", "-i", f"os_{n}a.png", "-i", f"os_{n}b.png"]
    if still: subprocess.run(["ffmpeg", "-v", "error", "-y", *i3, "-filter_complex", fc + ",select='eq(n,20)+eq(n,120)',scale=300:-1,tile=2x1[v]", "-map", "[v]", "-frames:v", "1", f"{out}/s_{n:02d}.png"], check=True)
    else:
        subprocess.run(["ffmpeg", "-v", "error", "-y", *i3, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", fc + ",scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]", "-map", "[v]", "-map", "3:a", "-t", str(D), "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-maxrate", "14M", "-bufsize", "28M",
                        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", f"{out}/oneshot-{n:02d}-{name}.mp4"], check=True)
    print(n, name)

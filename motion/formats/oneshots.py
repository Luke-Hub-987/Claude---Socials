#!/usr/bin/env python3
"""One-shots (P310): test an idea before filming it. One picture or clip, the title alone for 1.6 s, then the answer card to 7.5 s.
usage: oneshots.py <work dir> <out dir> [n ...] [--still]. Silent track: add a sound in the app when posting."""
import sys, os, subprocess
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
work, out = sys.argv[1:3]; still = "--still" in sys.argv; pick = [int(a) for a in sys.argv[3:] if a.isdigit()]
os.chdir(work); cv2.setNumThreads(1); W, H = 1080, 1920; FD = "/usr/share/fonts/opentype/inter/Inter-"; F = lambda s, w="Bold": ImageFont.truetype(f"{FD}{w}.otf", s)
OLD, IMG = "../d5/web/", "../wa/img/"
# n: name, title, card rows (left blue, right ink; one string = a plain line), background, title y, card y
O = {
 1: ("cereal", ["Cereal, not dinner,", "before GAA at 7:30"], [("1:00", "Rice or pasta"), ("6:00", "Big bowl of cereal"), ("9:00", "Dinner")], ("bg_train.png", .5, .5, 1.0), 300, 1230),
 2: ("bread", ["Don't cut bread in January", "if you play GAA"], [("Day before", "Bread, spuds, rice"), ("Training day", "Same again"), "About a third more hard running", "(6 soccer players tested)"], ("pf/j/wc0_8.jpg", .42, .5, 1.0), 300, 1120),
 4: ("cramp", ["Salt won't fix your", "70-minute calf cramp"], [("Now", "Stretch it, toes back"), ("After warm-up", "30g of carbs"), ("Half-time", "30g of carbs")], (OLD + "tired2/06.jpg", .62, .5, 1.0), 300, 1240),
 5: ("coffee", ["Stop running 18K", "on a black coffee"], [("1 hour before", "Coffee, bagel, honey"), ("No time?", "Big orange juice"), ("On the run", "Gels, start early")], ("mz_1474.mp4", 6.4), 250, 1250),
 6: ("pasta", ["Pasta at 12 is too late", "for a 2pm match"], [("10:30", "Pasta, or 2 bagels, jam"), ("Warm-up", "Banana after it"), ("Half-time", "Banana")], ("pf/j/wa2_0.jpg", .5, .4, 1.0), 300, 1240),
 7: ("wall", ["Where the 32K marathon", "wall actually starts"], ["Your first gel: 20 minutes in", "Then every 30 minutes", "0:20 · 0:50 · 1:20 · 1:50", "2:20 · 2:50 · 3:20"], ("mz_1476.mp4", 8.7), 250, 1130),
 8: ("430", ["Want a 4:30 marathon?", "Walk every drink station"], ["10K 1:05  ·  20K 2:08", "30K 3:11  ·  40K 4:14", "And that's with the walks"], ("mz_1470.mp4", 1.2), 250, 1250),
 9: ("wait10", ["Want to quit your marathon", "at 30K? Wait 10 minutes"], [("Now", "A gel and a bit of water"), ("Then", "Just the next lamppost"), ("10 minutes", "Now you can decide")], ("mz_1473.mp4", 8.6), 250, 1250),
 10: ("gels", ["One gel an hour is too few", "for a marathon"], [("Average runner", "Under 1 an hour"), ("Aim for", "2 an hour"), ("Start", "On your long runs")], ("mz_1472.mp4", 9.6), 250, 1250),
}


def pill(lines, fs=60):
    f = F(fs, "SemiBold"); d = ImageDraw.Draw(Image.new("L", (1, 1))); L = int(fs * 1.2); w = int(max(d.textlength(t, font=f) for t in lines)) + 68
    im = Image.new("RGBA", (w, L * len(lines) + 48), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, im.height - 1], 18, fill=(36, 139, 242, 255))
    for i, t in enumerate(lines): d.text((w / 2, 24 + L * (i + .5)), t, font=f, fill="white", anchor="mm")
    return im


def card(items, w=960, rh=104):
    im = Image.new("RGBA", (w, rh * len(items) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, im.height - 1], 28, fill="white"); f, g = F(50), F(50, "SemiBold")
    col = max([d.textlength(i[0], font=f) for i in items if isinstance(i, tuple)] + [0]) + 44 + 36
    short = all(len(i[1]) < 6 for i in items if isinstance(i, tuple)) and col > 80
    for i, r in enumerate(items):
        y = 20 + rh * (i + .5)
        if i and isinstance(r, tuple): d.line([40, 20 + rh * i, w - 40, 20 + rh * i], fill=(226, 230, 236), width=3)
        if isinstance(r, tuple): d.text((330 if short else 44, y), r[0], font=f, fill=(36, 139, 242), anchor="lm"); d.text((540 if short else col, y), r[1], font=g, fill=(17, 24, 39), anchor="lm")
        else: d.text((w / 2, y), r, font=f if i == 0 or "·" in r else g, fill=(17, 24, 39), anchor="mm")
    return im


for n, (name, t, items, bg, ty, cy) in O.items():
    if pick and n not in pick: continue
    A = Image.new("RGBA", (W, H), (0, 0, 0, 0)); p = pill(t); A.alpha_composite(p, ((W - p.width) // 2, ty)); B = A.copy(); c = card(items); B.alpha_composite(c, ((W - c.width) // 2, cy)); assert cy + c.height < 1620, name
    A.save(f"os_{n}a.png"); B.save(f"os_{n}b.png"); D = 7.5
    if bg[0].endswith("mp4"): src = ["-ss", str(bg[1]), "-t", str(D), "-i", bg[0]]; v = "[0:v]setpts=PTS-STARTPTS,fps=30,setsar=1,eq=brightness=-0.05:contrast=1.04:saturation=0.82"
    else:
        im = np.array(Image.open(bg[0]).convert("RGB")); h, w = im.shape[:2]; s = max(W / w, H / h) * bg[3]; cw, ch = W / s, H / s; x, y = min(max(bg[1] * w - cw / 2, 0), w - cw), min(max(bg[2] * h - ch / 2, 0), h - ch)
        Image.fromarray(cv2.resize(im[int(y):int(y + ch), int(x):int(x + cw)], (2 * W, 2 * H), interpolation=cv2.INTER_LANCZOS4)).save(f"os_{n}.bmp")
        src = ["-i", f"os_{n}.bmp"]; v = f"[0:v]zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih*0.4-(ih/zoom*0.4)':d={int(D * 30)}:s={W}x{H}:fps=30,setsar=1"
    fc = f"{v}[b];[b][1:v]overlay=format=rgb:enable='lt(t,1.6)'[c];[c][2:v]overlay=format=rgb:enable='gte(t,1.6)',scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]"
    if still: subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-i", f"os_{n}a.png", "-i", f"os_{n}b.png", "-filter_complex", fc.replace("scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "select='eq(n,20)+eq(n,120)+eq(n,215)',scale=300:-1,tile=3x1"), "-map", "[v]", "-frames:v", "1", f"{out}/s_{n:02d}.png"], check=True)
    else: subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-i", f"os_{n}a.png", "-i", f"os_{n}b.png", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", fc, "-map", "[v]", "-map", "3:a", "-t", str(D), "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-maxrate", "14M", "-bufsize", "28M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-movflags", "+faststart", f"{out}/oneshot-{n:02d}-{name}.mp4"], check=True)

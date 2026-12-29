#!/usr/bin/env python3
"""One take, two talking formats (29 Dec). usage: compose.py <green|split> <work dir> <out.mp4> [--stills t,t,...]

work dir: cut_v.mp4 + cut.wav (the edited take, 30 fps), pha.mkv + fgr.mkv (Robust Video Matting),
ph/ (photos), tool/t0..t8.png (the live tool, slider moving), Caveat.ttf.
green: Luke cut out in front of a photo that changes with his words.
split: the house layout: photo on top, blue title on the seam, Luke in the car below.
No captions (P291). Scenes are timed to the words in words.json.
"""
import sys, os, subprocess, math
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
mode, work, out = sys.argv[1:4]
stills = [float(x) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 else None
os.chdir(work)
W, H, FPS = 1080, 1920, 30
SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
BLUE = (36, 139, 242)
G = mode == "green"
TITLE = ["Let the 3:45", "marathon pacer go"]
# t0, picture, centre x, centre y (fraction of the photo), zoom, top offset (px of extended sky), label
S = [
 (0.00, "ph/pacer345.jpg", .40, 0, 1.20 if G else 1.0, 235 if G else 80, None),
 (4.40, "ph/j/wd1_3.jpg", .50, .50, 1.00, 0, None),
 (7.00, "ph/j/walk.jpg" if G else "ph/j/wd7_1.jpg", *((.5, .5, 1.0) if G else (.42, .86, 1.62)), 0, "32K"),          # legs only: nobody recognisable
 (8.65, "ph/j/wd1_4.jpg", *((.27, .90, 1.75) if G else (.28, .75, 1.75)), 0, None),    # feet: no face, no 3:50 balloons
 (11.75, "ph/j/wd6_0.jpg", .50, .45, 1.15, 0, None),
 (15.05, "hand", 0, 0, 0, 0, None),
 (25.30, "ph/j/w1_0.jpg", .52, .45, 1.00, 0, "First 10K: 5:20 on your watch"),
 (28.70, "ph/j/w1_0.jpg", .52, .45, 1.18, 0, "10K to 40K: 5:13 on your watch"),
 (31.05, "tool", 0, 0, 0, 0, None),
 (37.85, "ph/j/wd1_1.jpg", .50, .55, 1.00, 0, None),
 (42.70, "ph/j/wd6_0.jpg", .70, .45, 1.35, 0, None),
 (44.95, "ph/pacer345.jpg", .46, .06 if G else .28, 1.45 if G else 1.3, 190 if G else 0, None),
]
HAND = [(16.45, "10K", "54:00"), (18.00, "20K", "1:46"), (19.60, "30K", "2:39"), (21.20, "40K", "3:32")]
TOOL = 31.05
PW, PH = (1080, 1400) if G else (1080, 660)


def font(p, s): return ImageFont.truetype(p, s)


def box(lines, fs, bg, fg, pad=(34, 24), lh=1.2, r=18):
    f = font(SEMI if bg == BLUE else BOLD, fs); d = ImageDraw.Draw(Image.new("L", (1, 1)))
    w = int(max(d.textlength(t, font=f) for t in lines)) + 2 * pad[0]; L = int(fs * lh); h = L * len(lines) + 2 * pad[1]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, h - 1], r, fill=bg + (255,))
    for i, t in enumerate(lines): d.text((w / 2, pad[1] + L * (i + .5)), t, font=f, fill=fg, anchor="mm")
    return np.array(im)


def put(fr, im, cx, cy, s=1.0):
    if s != 1.0: im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    h, w = im.shape[:2]; x, y = int(cx - w / 2), int(cy - h / 2)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    c = im[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32); a = c[..., 3:] / 255
    fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - a) + c[..., :3] * a


def grade(a):
    a = a.astype(np.float32) / 255
    a = np.clip((a - .5) * 1.06 + .49, 0, 1); g = a.mean(2, keepdims=True)
    return ((g + (a - g) * 1.04) * 255).clip(0, 255).astype(np.uint8)


def plate(path, cx, cy, z, top):
    """photo cover-fitted to PW x PH, optional sky extension on top, blurred ground below (green mode); 8% bigger than needed for the push-in"""
    im = np.array(Image.open(path).convert("RGB")); h, w = im.shape[:2]; ph = PH - top
    s = max(PW / w, ph / h) * z; cw, ch = PW / s, ph / s
    x = min(max(cx * w - cw / 2, 0), w - cw); y = min(max(cy * h - ch / 2, 0), h - ch)
    im = cv2.resize(im[int(y):int(y + ch), int(x):int(x + cw)], (PW, ph), interpolation=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA)
    im = grade(im)
    if top:
        row = cv2.GaussianBlur(np.percentile(im[:40], 75, axis=0).astype(np.float32)[None], (0, 0), 120)   # a plain, soft sky
        ref = np.tile(row, (top, 1, 1)); im = np.vstack([ref, im.astype(np.float32)])
        k = 110; z = im[top:top + k]; m = np.linspace(1, 0, k)[:, None, None] * np.clip((z.min(2, keepdims=True) - 170) / 40, 0, 1)
        im[top:top + k] = z * (1 - m) + row * m                     # bright sky only: signs and wires stay sharp
        im = im.clip(0, 255).astype(np.uint8)
    if G:
        full = np.vstack([im, im[::-1][1:H - PH + 1]]).astype(np.float32)       # mirrored ground, melting into blur
        b = cv2.GaussianBlur(full, (0, 0), 30); m = np.clip((np.arange(H) - (PH - 330)) / 300, 0, 1)[:, None, None]; m = m * m * (3 - 2 * m)
        full = full * (1 - m) + b * m; full *= 1 - .22 * m
        im = full.clip(0, 255).astype(np.uint8)
    return im


def zoomed(im, k):
    h, w = im.shape[:2]; M = np.float32([[k, 0, (1 - k) * w / 2], [0, k, (1 - k) * h * .4]])
    return cv2.warpAffine(im, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def hand_plate():
    im = Image.open("ph/hand.jpg").convert("RGB"); hh = H if G else PH
    s = 2.18 if G else 1.72; pcx, pcy = 278, (478 if G else 455)      # palm centre in the 1200 x 800 photo
    ty = 610 if G else 315
    big = im.resize((int(1200 * s), int(800 * s)), Image.LANCZOS)
    bg = Image.new("RGB", (W, hh), (232, 231, 232)); bg.paste(big, (int(540 - pcx * s), int(ty - pcy * s)))
    a = np.array(bg)
    # the second hand starts at x 585 of the source: hide it behind plain wall
    xr = int(540 + (582 - pcx) * s)
    if xr < W: a[:, xr:] = np.array(bg.crop((max(0, xr - 8), 0, xr, hh)).resize((W - xr, hh)))
    yb = int(ty + (800 - pcy) * s)
    if yb < hh: a[yb:] = a[yb - 1]
    xl = int(540 - pcx * s)
    if xl > 0: a[:, :xl + 2] = a[:, xl + 2:xl + 3]
    if G:
        b = cv2.GaussianBlur(a, (0, 0), 25); m = np.clip((np.arange(hh) - 1100) / 250, 0, 1)[:, None, None]; a = (a * (1 - m) + b * m).astype(np.uint8)
    return a


def ink(plate_, lines, k):
    """write lines on the palm in pen: multiply blend, slight tilt; k = 0..1 progress of the newest line"""
    if not lines: return plate_
    hh = plate_.shape[0]; lay = Image.new("L", (W, hh), 0); d = ImageDraw.Draw(lay)
    fs, y0, gap = (150, 440, 128) if G else (104, 178, 88)
    f = font("Caveat.ttf", fs); f2 = font("Caveat.ttf", int(fs * .8))
    for i, (_, a, b) in enumerate(lines):
        y = y0 + i * gap; one = Image.new("L", (W, hh), 0); dd = ImageDraw.Draw(one)
        xl = 300 if G else 340
        dd.text((xl, y), a, font=f2, fill=255, anchor="lm", stroke_width=1); dd.text((xl + (190 if G else 145), y), b, font=f, fill=255, anchor="lm", stroke_width=2)
        if i == len(lines) - 1 and k < 1:
            o = np.array(one); o[:, int(xl + (560 if G else 420) * k):] = 0; one = Image.fromarray(o)
        lay = Image.fromarray(np.maximum(np.array(lay), np.array(one)))
    lay = lay.rotate(3.5, resample=Image.BICUBIC, center=(540, y0 + 1.5 * gap))
    m = (np.array(lay).astype(np.float32) / 255 * .9)[..., None]; pen = np.array([22, 44, 130], np.float32) / 255
    return (plate_ * (1 - m) + plate_ * pen * m * .9 + pen * 255 * m * .1).clip(0, 255).astype(np.uint8)


def phone(i):
    """the live tool in a phone-shaped card"""
    im = Image.open(f"tool/t{i}.png").convert("RGB")
    im = im.crop((0, 330, 1170, 1590)) if G else im.crop((0, 455, 1170, 1600))
    w = 640 if G else 545; im = im.resize((w, int(im.height * w / 1170)), Image.LANCZOS)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], 34, fill=255); im.putalpha(m)
    return np.array(im)


title = box(TITLE, 62, BLUE, "white"); tag = box(["Link in our bio"], 50, (255, 255, 255), (17, 24, 39), pad=(30, 16))
P = {}
for s in S:
    if s[1] not in ("tool", "hand"): P[s[0]] = plate(s[1], *s[2:6])
HP = hand_plate(); PHN = [phone(i) for i in range(9)]
TB = cv2.GaussianBlur(P[11.75], (0, 0), 28) if G else cv2.GaussianBlur(P[11.75], (0, 0), 22)
TB = (TB * .55 + np.array([13, 23, 38]) * .45).astype(np.uint8)
LB = {s[0]: box([s[6]], 52, (255, 255, 255), (17, 24, 39), pad=(30, 18)) for s in S if s[6]}
CUTS = np.cumsum([b - a for a, b in __import__("json").load(open("keep.json"))])
ease = lambda x: 1 - (1 - min(max(x, 0), 1)) ** 3

def frame(n, car, pha, fgr):
    t = n / FPS; i = max(k for k, s in enumerate(S) if s[0] <= t + 1e-3); s = S[i]
    t1 = S[i + 1][0] if i + 1 < len(S) else 99; u = t - s[0]
    if s[1] == "tool":
        top = zoomed(TB, 1.0 + .012 * u)
    elif s[1] == "hand":
        L = [h for h in HAND if h[0] <= t]; top = ink(HP, L, (t - L[-1][0]) / .55 if L else 1); top = zoomed(top, 1 + .006 * u)
    else: top = zoomed(P[s[0]], 1.0 + .014 * u)
    if G: fr = top.astype(np.float32)
    else:
        fr = np.empty((H, W, 3), np.float32); z = 1.0 if int(np.searchsorted(CUTS, t + 1e-3)) % 2 == 0 else 1.035
        c = cv2.resize(car, (W, H), interpolation=cv2.INTER_LANCZOS4)
        M = np.float32([[z, 0, (1 - z) * 540], [0, z, (1 - z) * 1050 + 60]]); c = cv2.warpAffine(c, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        fr[:] = (np.clip(c.astype(np.float32) / 255, 0, 1) ** .92) * 255; fr[:PH] = top
    if s[1] == "tool":
        j = 0 if u < 1.6 else min(8, int((u - 1.6) / .22)); e = ease(u / .35)
        put(fr, PHN[j], 540, (410 if G else 285) + (1 - e) * 220); 
        if u > 3.2: put(fr, tag, 540, 825 if G else 505, .8 + .2 * ease((u - 3.2) / .2))
    if G:
        sc, pad = 1.42, 24; h = int(1280 * sc); w = int((720 + 2 * pad) * sc); x, y = (W - w) // 2, 930 - int(480 * sc)
        pha = cv2.copyMakeBorder(pha, 0, 0, pad, pad, cv2.BORDER_REPLICATE); fgr = cv2.copyMakeBorder(fgr, 0, 0, pad, pad, cv2.BORDER_REPLICATE)
        a = np.clip((cv2.resize(pha.astype(np.float32) / 255, (w, h), interpolation=cv2.INTER_LINEAR) - .04) / .92, 0, 1)[:H - y, -x:-x + W]
        f = cv2.resize(fgr, (w, h), interpolation=cv2.INTER_LANCZOS4)[:H - y, -x:-x + W].astype(np.float32) / 255
        f = np.clip(f ** .86 * 1.02, 0, 1) * 255
        full = np.zeros((H, W), np.float32); full[y:] = a
        sh = cv2.resize(cv2.GaussianBlur(cv2.resize(full, (270, 480)), (0, 0), 9), (W, H))[..., None] * .33
        fr *= 1 - sh; al = a[..., None]; fr[y:] = fr[y:] * (1 - al) + f * al
        if t < 4.4: put(fr, title, 540, 805)
    else: put(fr, title, 540, 668)
    if s[0] in LB:
        lx, ly = ((835, 560) if G else (890, 330)) if s[6] == "32K" else (540, 860 if G else 480)      # clear of the walking feet
        put(fr, LB[s[0]], lx, ly, .85 + .15 * ease(u / .18))
    return fr.clip(0, 255).astype(np.uint8)


def reader(p):
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-i", p, "-f", "rawvideo", "-pix_fmt", "rgb24" if p != "pha.mkv" else "gray", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)
    ch = 1 if p == "pha.mkv" else 3
    while True:
        b = pr.stdout.read(720 * 1280 * ch)
        if len(b) < 720 * 1280 * ch: return
        a = np.frombuffer(b, np.uint8); yield a.reshape(1280, 720, 3) if ch == 3 else a.reshape(1280, 720)


R = [reader("cut_v.mp4")] + ([reader("pha.mkv"), reader("fgr.mkv")] if G else [])
enc = None
if not stills:
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", "cut.wav", "-map", "0:v", "-map", "1:a",
        "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-maxrate", "16M", "-bufsize", "32M", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
want = {round(t * FPS): t for t in stills} if stills else None
for n, fs in enumerate(zip(*R)):
    if want is not None:
        if n in want: Image.fromarray(frame(n, fs[0], *(fs[1:] if G else (None, None)))).resize((360, 640), Image.LANCZOS).save(f"{out}_{want[n]:05.2f}.png")
        if n > max(want): break
        continue
    enc.stdin.write(frame(n, fs[0], *(fs[1:] if G else (None, None))).tobytes())
if enc: enc.stdin.close(); enc.wait(); print("done", n + 1)

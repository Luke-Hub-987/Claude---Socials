#!/usr/bin/env python3
"""Four takes, four looks (29 Dec, P310). usage: takes.py <cereal|bread|coffee|pasta> <work dir> <out.mp4> [--stills t,t,...]

cereal  "around": Luke in the car, food and times popping up behind and beside his head
bread   "green":  Luke cut out in front of photos and his own running video
coffee  "split":  his own Torc run on top, Luke talking below
pasta   "board":  Luke cut out on a flat pitch, a match-day board filling in above him
work dir: t_<name>/{cut_v.mp4,cut.wav,keep.json,pha.mkv,fgr.mkv}, cut/ (cut-outs), pf/j + ph + ../wa/img (photos), mt/ and tool/ (live tool screens), mz_*.mp4.
No captions (P291). Every scene is timed to the words in t_<name>/words.json. Run check_sync.py on the result (P309).
"""
import sys, os, subprocess, json
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
name, work, out = sys.argv[1:4]; stills = [float(x) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 else None
os.chdir(work); cv2.setNumThreads(2)
W, H, FPS = 1080, 1920, 30; T = f"t_{name}/"
FD = "/usr/share/fonts/opentype/inter/Inter-"; BLUE, INK, WHITE = (36, 139, 242), (17, 24, 39), (255, 255, 255)
ease = lambda x: 1 - (1 - min(max(x, 0), 1)) ** 3
def back(x):
    x = min(max(x, 0), 1) - 1; return 1 + 2.4 * x ** 3 + 1.4 * x ** 2      # a small overshoot
F = lambda s, w="Bold": ImageFont.truetype(f"{FD}{w}.otf", s)


def box(lines, fs, bg=WHITE, fg=INK, pad=(34, 24), r=18):
    fg = WHITE if bg == BLUE else fg; f = F(fs, "SemiBold" if bg == BLUE else "Bold"); d = ImageDraw.Draw(Image.new("L", (1, 1))); L = int(fs * 1.2)
    w = int(max(d.textlength(t, font=f) for t in lines)) + 2 * pad[0]; h = L * len(lines) + 2 * pad[1]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, h - 1], r, fill=bg + (255,))
    for i, t in enumerate(lines): d.text((w / 2, pad[1] + L * (i + .5)), t, font=f, fill=fg, anchor="mm")
    return np.array(im)


def put(fr, im, cx, cy, s=1.0, a0=1.0):
    if s <= .02: return
    if s != 1.0: im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    h, w = im.shape[:2]; x, y = int(cx - w / 2), int(cy - h / 2); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    c = im[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32); a = c[..., 3:] / 255 * a0
    fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - a) + c[..., :3] * a


def sticker(p, w, rot=0, edge=9):
    """cut-out with a white edge and a soft shadow"""
    im = Image.open(p).convert("RGBA") if isinstance(p, str) else p if isinstance(p, Image.Image) else Image.fromarray(p)
    im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS); m = 50
    c = Image.new("RGBA", (im.width + 2 * m, im.height + 2 * m), (0, 0, 0, 0)); c.paste(im, (m, m)); c = c.rotate(rot, Image.BICUBIC, expand=True); a = np.array(c)
    al = a[..., 3]; g = cv2.GaussianBlur(cv2.dilate(al, cv2.getStructuringElement(2, (2 * edge + 1,) * 2)), (0, 0), 1.2) if edge else al
    sh = cv2.warpAffine(cv2.GaussianBlur(g, (0, 0), 13), np.float32([[1, 0, 5], [0, 1, 14]]), g.shape[::-1]).astype(np.float32) / 255 * .45
    g, al = g[..., None] / 255., al[..., None] / 255.; rgb = a[..., :3] * al + 255 * (1 - al); A = g + sh[..., None] * (1 - g)
    return np.dstack([rgb * g / np.maximum(A, 1e-4), A * 255]).clip(0, 255).astype(np.uint8)


def printed(p, w, ar=1.5, rot=0, cx=.5, cy=.5, z=1.0):
    """a photo with a white border"""
    im = Image.open(p).convert("RGB"); iw, ih = im.size; cw = min(iw, ih * ar) / z; ch = cw / ar
    x, y = min(max(cx * iw - cw / 2, 0), iw - cw), min(max(cy * ih - ch / 2, 0), ih - ch)
    im = im.crop((int(x), int(y), int(x + cw), int(y + ch))).resize((w, int(w / ar)), Image.LANCZOS)
    c = Image.new("RGBA", (w + 28, im.height + 28), (255, 255, 255, 255)); c.paste(im, (14, 14)); return sticker(c, c.width, rot, 0)


def phone(p, w, top, bot):
    im = Image.open(p).convert("RGB").crop((0, top, 1170, bot)); im = im.resize((w, int(im.height * w / 1170)), Image.LANCZOS)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], 34, fill=255); im.putalpha(m); return np.array(im)


def cover(p, PW, PH, cx=.5, cy=.5, z=1.0, dim=1.0):
    im = np.array(Image.open(p).convert("RGB")); h, w = im.shape[:2]; s = max(PW / w, PH / h) * z; cw, ch = PW / s, PH / s
    x, y = min(max(cx * w - cw / 2, 0), w - cw), min(max(cy * h - ch / 2, 0), h - ch)
    im = cv2.resize(im[int(y):int(y + ch), int(x):int(x + cw)], (PW, PH), interpolation=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA).astype(np.float32) / 255
    return (np.clip((im - .5) * 1.05 + .49, 0, 1) * 255 * dim).astype(np.uint8)


def ground(im, PH):
    """photo on top, melting into its own blur below"""
    full = np.vstack([im, im[::-1][1:H - PH + 1]]).astype(np.float32); b = cv2.GaussianBlur(full, (0, 0), 30)
    m = np.clip((np.arange(H) - (PH - 330)) / 300, 0, 1)[:, None, None]; m = m * m * (3 - 2 * m); return ((full * (1 - m) + b * m) * (1 - .22 * m)).clip(0, 255).astype(np.uint8)


def push(im, k): h, w = im.shape[:2]; return cv2.warpAffine(im, np.float32([[k, 0, (1 - k) * w / 2], [0, k, (1 - k) * h * .4]]), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


class Clip:
    """his own video as a background, read forward only"""
    def __init__(s, c, a, up=0): s.c, s.a, s.up, s.p, s.last, s.k = c, a, up, None, None, -1
    def at(s, u):
        if not s.p: s.p = subprocess.Popen(["ffmpeg", "-v", "quiet", "-ss", str(s.a), "-i", f"mz_{s.c}.mp4", "-vf", "eq=brightness=-0.05:contrast=1.04:saturation=0.82", "-r", "30", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)
        while s.k < int(u * FPS + .01):
            b = s.p.stdout.read(W * H * 3); s.k += 1
            if len(b) == W * H * 3: s.last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        return np.vstack([s.last[s.up:], s.last[H - s.up:][::-1]]) if s.up else s.last


class E:
    """one element: picture, on and off times, place, how it arrives, in front of Luke or behind"""
    def __init__(s, im, t0, t1, x, y, how="pop", front=False, bob=0): s.im, s.t0, s.t1, s.x, s.y, s.how, s.front, s.bob = im, t0, t1, x, y, how, front, bob
    def draw(s, fr, t):
        if not s.t0 <= t < s.t1: return
        u, v = t - s.t0, s.t1 - t; x, y, k, a = s.x, s.y, 1.0, 1.0
        if s.t0 > 0:
            if s.how == "pop": k = back(u / .3)
            elif s.how == "up": y += (1 - ease(u / .35)) * 420
            elif s.how == "drop": y -= (1 - ease(u / .35)) * (s.y + 400)
            elif s.how == "fall": y += -500 + u * 560; x += 26 * np.sin(u * 4 + s.x)
        if v < .12: a = v / .12
        if s.bob: y += s.bob * np.sin(t * 2.1 + s.x)
        put(fr, s.im, x, y, k, a)


TAG = box(["Link in our bio"], 50, pad=(30, 16)); EL = []; BG = []; MODE = {"cereal": "around", "bread": "green", "coffee": "split", "pasta": "board"}[name]
G = MODE in ("green", "board"); IMG = "../wa/img/"; OLD = "../d5/web/"


def rows(items, w=760, fs=50, rh=96):
    """a white card: time on the left in blue, what to eat on the right; an unopened row shows a question mark"""
    im = Image.new("RGBA", (w, rh * len(items) + 36), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, im.height - 1], 26, fill=WHITE + (255,))
    for i, (a, b) in enumerate(items):
        y = 18 + rh * (i + .5)
        if i: d.line([36, 18 + rh * i, w - 36, 18 + rh * i], fill=(226, 230, 236, 255), width=3)
        d.text((40, y), a, font=F(fs), fill=BLUE, anchor="lm")
        d.text((40 + (170 if ":" in a and len(a) < 6 else 330), y), b or "?", font=F(fs, "SemiBold"), fill=INK if b else (150, 158, 170), anchor="lm")
    return np.array(im)


if MODE == "around":
    ti = box(["Cereal, not dinner,", "before GAA at 7:30"], 62, BLUE)
    cer = "cut/cereal.png"
    EL += [E(sticker(cer, 640, 0), 0, 5.55, 540, 740, bob=5), E(ti, 0, 4.9, 540, 330, front=True),
           E(sticker("cut/spag.png", 660, 0), 5.7, 9.3, 540, 610, "drop"), E(box(["Dinner at 6:00"], 54), 6.0, 9.2, 540, 285, front=True),
           E(printed(OLD + "flood/18.jpg", 900, 1.45, -3, .5, 1.0), 10.2, 13.8, 540, 560, "up"),
           E(sticker(cer, 860, 0), 14.8, 21.0, 540, 700, "up", bob=5), E(box(["Low-fat milk"], 48), 16.1, 21.0, 540, 285, front=True), E(box(["Over 40g of carbs"], 62), 17.4, 21.0, 540, 410, front=True)]
    r = lambda *a: rows([("1:00", a[0]), ("6:00", a[1]), ("9:00", a[2])])
    c = "Cereal, low-fat milk"
    EL += [E(r(None, c, None), 21.0, 25.7, 540, 420, "drop", True), E(r(None, c, "Dinner"), 25.7, 31.0, 540, 420, "cut", True), E(r("Rice or pasta", c, "Dinner"), 31.0, 35.6, 540, 420, "cut", True),
           E(sticker(cer, 400, 8), 21.3, 25.6, 175, 860, bob=5), E(sticker("cut/spag.png", 420, 6), 25.8, 29.3, 900, 850, bob=5),
           E(sticker("cut/rice.png", 420, 0), 31.1, 35.6, 170, 850, bob=5), E(sticker("cut/spag.png", 400, 6), 31.7, 35.6, 915, 850, bob=5)]
    for i, (l, x, y, rr) in enumerate([(2, 150, 800, 25), (5, 960, 760, -30), (6, 560, 780, 10), (2, 890, 1010, 70), (5, 220, 1080, -60)]): EL.append(E(sticker(f"cut/leaf{l}.png", 260, rr, 6), 29.35 + .12 * i, 31.0, x, y, "fall"))
    for i in range(9): EL.append(E(phone(f"mt/tr{i}.png", 610, 640, 1660), 35.8 if i == 0 else 38.3 + .22 * i, 38.52 + .22 * i if i < 8 else 99, 540, 470, "up" if i == 0 else "cut", True))
    EL.append(E(TAG, 37.0, 99, 540, 800, "pop", True))
elif MODE == "green":
    PH = 1400; P = lambda p, *a: ground(cover(p, W, PH, *a), PH)
    BG = [(0, P("pf/j/wc0_8.jpg", .45, .5, 1.0)), (4.6, P("pf/j/wc3_2.jpg", .5, .45)), (8.5, P(OLD + "flood/18.jpg", .45, .5)), (10.9, P(OLD + "tired2/06.jpg", .62, .45)), (13.4, Clip("1469", 1.0, 330)),
          (18.4, P(OLD + "foot2/20.jpg", .55, .55)), (26.2, P("pf/j/we3_3.jpg", .5, .4)), (30.35, P("pf/j/wc0_8.jpg", .45, .5, 1.25)), (35.4, P("pf/j/wb3_1.jpg", .73, .5)), (39.75, P(OLD + "flood/18.jpg", .45, .5))]
    BG[-1] = (39.75, (cv2.GaussianBlur(BG[-1][1], (0, 0), 24) * .6).astype(np.uint8))
    EL.append(E(box(["Don't cut bread in January", "if you play GAA"], 62, BLUE), 0, 4.5, 540, 850, front=True))
    def bars(k):
        im = Image.new("RGBA", (860, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, 859, 559], 28, fill=WHITE + (255,)); d.text((40, 52), "Hard running, 6 soccer players", font=F(46), fill=INK, anchor="lm")
        for y, lab, w, col in ((110, "Bread and spuds cut", 500, (176, 184, 196)), (330, "2 days of loads of carbs", int(500 + 165 * k), BLUE)):
            d.text((40, y + 32), lab, font=F(40, "SemiBold"), fill=(80, 90, 105), anchor="lm"); d.rounded_rectangle([40, y + 66, 40 + w, y + 156], 14, fill=col + (255,))
        if k >= 1: d.text((725, 441), "+⅓", font=F(74), fill=BLUE, anchor="lm")
        d.text((40, 526), "Balsom and others, 1999", font=F(28, "Regular"), fill=(120, 130, 145), anchor="lm")
        return np.array(im)
    EL.append(E(box(["6 soccer players"], 62), 19.9, 21.2, 540, 420)); EL.append(E(bars(0), 21.2, 23.3, 540, 560, "pop"))
    for i in range(9): EL.append(E(bars((i + 1) / 9), 23.3 + i * .05, 23.35 + i * .05 if i < 8 else 26.1, 540, 560, "cut"))
    def week(n):
        im = Image.new("RGBA", (960, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, 959, 329], 28, fill=WHITE + (255,)); sl = Image.fromarray(BREAD)
        for i, D in enumerate("MTWTFSS"):
            x = 30 + 128.6 * i + 64; on = i != 4
            d.text((x, 56), D, font=F(50), fill=INK if on else (170, 178, 190), anchor="mm")
            if on and i < n: im.alpha_composite(sl, (int(x - sl.width / 2), 132))
            if i in (1, 3) and n > i or i == 6 and n > 6: d.text((x, 270), "Match" if i == 6 else "Train", font=F(36), fill=BLUE, anchor="mm")
        return np.array(im)
    b = Image.open("cut/bread.png"); BREAD = np.array(b.resize((112, 55), Image.LANCZOS))
    st = [(30.5, 0), (30.75, 2), (31.45, 4), (32.6, 7), (35.3, 0)]
    for (a, n), (z, _) in zip(st, st[1:]): EL.append(E(week(n), a, z, 540, 520, "pop" if n == 0 else "cut"))
    for i in range(9): EL.append(E(phone(f"mt/tr{i}.png", 690, 640, 1660), 39.9 if i == 0 else 43.0 + .22 * i, 43.22 + .22 * i if i < 8 else 99, 540, 500, "up" if i == 0 else "cut"))
    EL.append(E(TAG, 40.9, 99, 540, 860, "pop"))
elif MODE == "split":
    PH = 690; V = lambda c, a: Clip(c, a)
    BLK = cover("pf/j/wf0_5.jpg", W, PH, .72, .55, 1.0)
    BG = [(0, V("1469", 1.6)), (1.55, BLK), (3.8, V("1474", 6.6)), (5.95, V("1468", 1.4)), (7.75, V("1474", 10.0)), (10.45, V("1479", .1)), (12.65, V("1476", 12.6)), (14.3, V("1469", 18.2)), (16.5, V("1473", 10.6)), (18.85, BLK),
          (21.1, cover(IMG + "bagel-white.jpg", W, PH, .5, .55)), (27.1, V("1470", 1.4)), (31.2, cover("pf/j/we0_0.jpg", W, PH, .5, .5)), (34.55, V("1475", 10.2)), (36.5, V("1482", 8.4)), (39.2, None)]
    BG[-1] = (39.2, (cv2.GaussianBlur(cover(OLD + "flood/18.jpg", W, PH), (0, 0), 22) * .7).astype(np.uint8))
    EL += [E(box(["10K"], 60), 6.7, 7.75, 910, 330, front=True), E(box(["14K"], 60), 8.0, 10.45, 910, 330, front=True), E(box(["1 hour before"], 56), 24.5, 27.1, 540, 290, front=True),
           E(box(["Out the door at 7:00"], 56), 28.2, 31.1, 540, 290, front=True), E(box(["First gel at 20 minutes"], 56), 35.5, 36.5, 540, 290, front=True)]
    for i in range(9): EL.append(E(phone(f"tool/t{i}.png", 545, 455, 1600), 39.4 if i == 0 else 41.3 + .22 * i, 41.52 + .22 * i if i < 8 else 99, 330, 330, "up" if i == 0 else "cut", True))
    EL.append(E(TAG, 42.9, 99, 835, 330, "pop", True)); SEAM = box(["Stop running 18K", "on a black coffee"], 62, BLUE)
else:
    g = np.zeros((H, W, 3), np.float32); g[:] = (47, 138, 78)
    for i in range(0, H, 240): g[i:i + 120] *= .93
    cv2.line(g, (0, 1000), (W, 1000), (150, 200, 165), 7)
    v = 1 - .3 * np.linalg.norm(np.stack(np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)), 2), axis=2)[..., None] ** 2; BG = [(0, (g * v).clip(0, 255).astype(np.uint8))]
    spag = "cut/spag.png"
    def subs():
        im = Image.new("RGBA", (760, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, 759, 379], 34, fill=(18, 20, 26, 255), outline=(70, 76, 88, 255), width=8); d.line([380, 40, 380, 340], fill=(70, 76, 88, 255), width=6)
        for x, n, c, l in ((190, "14", (255, 72, 60), "OFF"), (570, "22", (66, 230, 110), "ON")): d.text((x, 160), n, font=F(210), fill=c, anchor="mm"); d.text((x, 315), l, font=F(56), fill=c, anchor="mm")
        return np.array(im)
    def cross(im):
        im = Image.fromarray(im); d = ImageDraw.Draw(im); d.line([16, im.height / 2, im.width - 16, im.height / 2], fill=(226, 52, 46, 255), width=12); return np.array(im)
    c12 = box(["Lunch at 12:00"], 60)
    EL += [E(sticker(spag, 560), 0, 5.4, 540, 640, bob=5), E(box(["Pasta at 12 is too late", "for a 2pm match"], 62, BLUE), 0, 5.4, 540, 310),
           E(sticker(subs(), 760, 0, 0), 5.6, 11.4, 540, 520, "drop"),
           E(sticker(spag, 600), 11.7, 17.5, 540, 620, "pop", bob=5), E(c12, 14.6, 16.6, 540, 290), E(cross(c12), 16.6, 17.5, 540, 290, "cut")]
    WU, HT = "Warm-up", "Half-time"
    R = lambda a, b, c: rows([("10:30", a), (WU, b), (HT, c)], 900, 50, 128)
    # the card is 3 rows of 128 px; food sits on the right of its row
    y0 = 460; ry = [y0 - 128, y0, y0 + 128]
    EL += [E(R("Pasta", None, None), 17.7, 19.8, 540, y0, "drop"), E(R("2 bagels, jam", None, None), 19.8, 21.1, 540, y0, "cut"), E(R("Pasta or bagels", None, None), 21.1, 23.1, 540, y0, "cut"), E(R("Pasta or bagels", "Banana", None), 23.1, 28.4, 540, y0, "cut"),
           E(R("Pasta or bagels", "Banana", "Banana"), 33.8, 40.5, 540, y0, "cut"),
           E(sticker(spag, 128, 0, 5), 18.8, 19.8, 880, ry[0]), E(sticker("cut/bagel.png", 135, 0, 5), 19.9, 21.2, 890, ry[0]), E(sticker("cut/oj2.png", 140, 0, 5), 21.3, 28.4, 890, ry[0]),
           E(sticker("cut/banana.png", 128, 0, 5), 23.2, 28.4, 890, ry[1]), E(sticker("cut/oj2.png", 140, 0, 5), 33.8, 40.5, 890, ry[0], "cut"), E(sticker("cut/banana.png", 128, 0, 5), 33.8, 40.5, 890, ry[1], "cut"), E(sticker("cut/banana.png", 128, 0, 5), 33.9, 40.5, 890, ry[2])]
    EL += [E(sticker("cut/orange.png", 620), 29.4, 31.3, 540, 520, "pop", bob=5)]
    for i in range(12): EL.append(E(sticker("cut/wedge.png", 138, 0, 5), 31.35 + i * .055, 33.75, 150 + (i % 4) * 150, 380 + (i // 4) * 135))
    EL += [E(box(["12 wedges"], 50), 31.7, 33.75, 375, 270), E(box(["="], 90, pad=(24, 4)), 32.2, 33.75, 745, 515), E(sticker("cut/banana.png", 270, 0, 7), 32.4, 33.75, 915, 510), E(box(["1 banana"], 50), 32.5, 33.75, 900, 270)]
    for i, (z0, z1) in enumerate([(40.8, 43.5), (43.5, 43.8), (43.8, 45.0)]): EL.append(E(phone(f"mt/s{i}.png", 660, 640, 1660), z0, z1, 540, 480, "up" if i == 0 else "cut"))
    for i in range(9): EL.append(E(phone(f"mt/md{i}.png", 660, 640, 1660), 45.0 + .2 * i, 45.2 + .2 * i if i < 8 else 99, 540, 480, "cut"))
    EL.append(E(TAG, 41.4, 99, 540, 840, "pop"))

CUTS = np.cumsum([b - a for a, b in json.load(open(T + "keep.json"))]); DY = 110


def frame(n, car, pha=None, fgr=None):
    t = n / FPS
    if BG:
        i = max(k for k, b in enumerate(BG) if b[0] <= t + 1e-3); s, p = BG[i]; u = t - s; bg = p.at(u) if isinstance(p, Clip) else p if MODE == "board" else push(p, 1 + .014 * u)
    if MODE == "split":
        fr = np.empty((H, W, 3), np.float32); z = 1.0 if int(np.searchsorted(CUTS, t + 1e-3)) % 2 == 0 else 1.035; c = cv2.resize(car, (W, H), interpolation=cv2.INTER_LANCZOS4)
        c = cv2.warpAffine(c, np.float32([[z, 0, (1 - z) * 540], [0, z, (1 - z) * 1050 + 90]]), (W, H), borderMode=cv2.BORDER_REFLECT); fr[:] = (c.astype(np.float32) / 255) ** .92 * 255
        fr[:PH] = bg[560:560 + PH] if bg.shape[0] == H else bg
    elif MODE == "around":
        z = 1.0 if int(np.searchsorted(CUTS, t + 1e-3)) % 2 == 0 else 1.03; M = np.float32([[1.5 * z, 0, (1 - z) * 540], [0, 1.5 * z, (1 - z) * 1100 + DY]])
        c = (cv2.warpAffine(car, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32) / 255) ** .9 * 255
        al = cv2.warpAffine(pha, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)[..., None] / 255; al[:DY] = 0; fr = c * .8
    else: fr = bg.astype(np.float32).copy()
    for e in EL:
        if not e.front: e.draw(fr, t)
    if MODE == "around": fr = fr * (1 - al) + c * al
    if G:
        sc, pad = 1.42, 24; h = int(1280 * sc); w = int((720 + 2 * pad) * sc); x, y = (W - w) // 2, 930 - int(480 * sc)
        pha = cv2.copyMakeBorder(pha, 0, 0, pad, pad, cv2.BORDER_REPLICATE); fgr = cv2.copyMakeBorder(fgr, 0, 0, pad, pad, cv2.BORDER_REPLICATE)
        a = np.clip((cv2.resize(pha.astype(np.float32) / 255, (w, h)) - .04) / .92, 0, 1)[:H - y, -x:-x + W]
        f = np.clip((cv2.resize(fgr, (w, h), interpolation=cv2.INTER_LANCZOS4)[:H - y, -x:-x + W].astype(np.float32) / 255) ** .86 * 1.02, 0, 1) * 255
        full = np.zeros((H, W), np.float32); full[y:] = a; fr *= 1 - cv2.resize(cv2.GaussianBlur(cv2.resize(full, (270, 480)), (0, 0), 9), (W, H))[..., None] * .33
        al = a[..., None]; fr[y:] = fr[y:] * (1 - al) + f * al
    for e in EL:
        if e.front: e.draw(fr, t)
    if MODE == "split": put(fr, SEAM, 540, PH + 6)
    return fr.clip(0, 255).astype(np.uint8)


def reader(p):
    g = p.endswith("pha.mkv"); pr = subprocess.Popen(["ffmpeg", "-v", "quiet", "-i", p, "-f", "rawvideo", "-pix_fmt", "gray" if g else "rgb24", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8); ch = 1 if g else 3
    while True:
        b = pr.stdout.read(720 * 1280 * ch)
        if len(b) < 720 * 1280 * ch: return
        a = np.frombuffer(b, np.uint8); yield a.reshape(1280, 720) if g else a.reshape(1280, 720, 3)


R_ = [reader(T + "cut_v.mp4")] + ([reader(T + "pha.mkv")] if MODE != "split" else []) + ([reader(T + "fgr.mkv")] if G else [])
if stills:
    want = {round(t * FPS): t for t in stills}
    for n, fs in enumerate(zip(*R_)):
        if n in want: Image.fromarray(frame(n, *fs)).resize((360, 640), Image.LANCZOS).save(f"{out}_{want[n]:05.2f}.png")
        if n > max(want): break
else:
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", T + "cut.wav", "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "fast",
        "-crf", "18", "-maxrate", "14M", "-bufsize", "28M", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for n, fs in enumerate(zip(*R_)): enc.stdin.write(frame(n, *fs).tobytes())
    enc.stdin.close(); enc.wait(); print("done", n + 1)

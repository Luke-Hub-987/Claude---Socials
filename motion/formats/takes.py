#!/usr/bin/env python3
"""Four takes, four looks (29 Dec, P310). usage: takes.py <cereal|bread|coffee|pasta> <work dir> <out.mp4> [--stills t,t,...]

cereal  "around": Luke in the car, food and times popping up behind and beside his head
bread   "green":  Luke cut out in front of photos and his own running video
coffee  "split":  his own Torc run on top, Luke talking below
cereal-cut  "cut":  him full screen, cutting to full-screen photos and a hand-drawn plan (Oren sitting down, Miranda)
bread-small "small": him small in the bottom left over full-screen photos (Oren's green screen)
pasta   "photo":  full-screen food and match photos, Luke talking in a small window
work dir: t_<name>/{cut_v.mp4,cut.wav,keep.json,pha.mkv,fgr.mkv}, cut/ (cut-outs), px/h (photos: Pexels and Wikimedia Commons), mt/ and tool/ (live tool screens), mz_*.mp4.
No captions (P291). Every scene is timed to the words in t_<name>/words.json. Run check_sync.py on the result (P309).
"""
import sys, os, subprocess, json
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
name, work, out = sys.argv[1:4]; LOOK = {f"{n}-{m}": n for n in ("cereal", "bread", "coffee", "pasta") for m in ("cut", "small")}; stills = [float(x) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 else None
os.chdir(work); cv2.setNumThreads(2)
W, H, FPS = 1080, 1920, 30; T = f"t2_{LOOK[name]}/" if name in LOOK else f"t_{name}/"          # t2_ = the pauses taken out with tighten.py (P317)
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


def runon(im):
    """the photo's own table or wall carried on below it, so nothing repeats"""
    low = cv2.GaussianBlur(np.repeat(np.median(im[-60:], axis=0, keepdims=True).astype(np.float32), 200, axis=0), (0, 0), 330, borderType=cv2.BORDER_REPLICATE)[100:101]; ph = im.shape[0]; full = np.repeat(low, H, axis=0); full[:ph] = im
    m = np.clip((np.arange(H) - (ph - 220)) / 220, 0, 1)[:, None, None]; m = m * m * (3 - 2 * m); return (full * (1 - m) + low * m).clip(0, 255).astype(np.uint8)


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
        if s.bob: y += s.bob * np.sin(t * 2.1 + s.x)
        put(fr, s.im, x, y, k, a)


TAG = box(["Link in our bio"], 50, pad=(30, 16)); EL = []; BG = []; MODE = name.split("-")[1] if name in LOOK else {"cereal": "around", "bread": "green", "coffee": "split", "pasta": "photo"}[name]
G = MODE == "green"


def rows(items, w=760, fs=50, rh=96):
    """a white card: time on the left in blue, what to eat on the right; an unopened row shows a question mark"""
    im = Image.new("RGBA", (w, rh * len(items) + 36), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, im.height - 1], 26, fill=WHITE + (255,))
    for i, (a, b) in enumerate(items):
        y = 18 + rh * (i + .5)
        if i: d.line([36, 18 + rh * i, w - 36, 18 + rh * i], fill=(226, 230, 236, 255), width=3)
        d.text((40, y), a, font=F(fs), fill=BLUE, anchor="lm")
        d.text((40 + (170 if ":" in a and len(a) < 6 else 330), y), b or "?", font=F(fs, "SemiBold"), fill=INK if b else (150, 158, 170), anchor="lm")
    return np.array(im)


X = "px/h/"; bowl = lambda n, w: sticker(f"cut/{n}.png", w, 0, 0)
def heading(small, big, fs=104, ink=(255, 255, 255)):
    """small plain line over a big serif line; white gets a soft shadow, dark ink sits on a pale photo"""
    im = Image.new("RGBA", (W, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype("fonts/InterTight-700.ttf", 54); g = ImageFont.truetype("fonts/Gloock.ttf", fs)
    d.text((W / 2, 60), small, font=f, fill=ink, anchor="mm")
    for i, t in enumerate(big): d.text((W / 2, 60 + 45 + fs * .62 + i * fs * 1.02), t, font=g, fill=ink, anchor="mm")
    a = np.array(im)
    if ink != (255, 255, 255): return a
    sh = cv2.GaussianBlur(a[..., 3], (0, 0), 14).astype(np.float32) * .75; al = a[..., 3].astype(np.float32); A = al + sh * (1 - al / 255)
    return np.dstack([a[..., :3] * (al / np.maximum(A, 1))[..., None], A]).clip(0, 255).astype(np.uint8)


def chalk(photo, draw):
    """a hand-drawn plan over a dark, blurred match photo, never a white page (P317)"""
    im = Image.fromarray((cv2.GaussianBlur(photo, (0, 0), 16).astype(np.float32) * .34).astype(np.uint8)); draw(ImageDraw.Draw(im)); return np.array(im)


HF = lambda s: ImageFont.truetype("fonts/PatrickHand.ttf", s); PEN, DIM, POP = (255, 255, 255), (196, 202, 212), (255, 226, 92)
def wob(d, pts, w=6, fill=PEN):
    rnd = np.random.default_rng(int(sum(map(sum, pts)))); P2 = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(2, int(np.hypot(x1 - x0, y1 - y0) / 45)); P2 += [(x0 + (x1 - x0) * k / n + rnd.normal(0, 2.2), y0 + (y1 - y0) * k / n + rnd.normal(0, 2.2)) for k in range(n)]
    d.line(P2 + [pts[-1]], fill=fill, width=w, joint="curve")


def shade(im, k=.5):
    """darken the top of a photo so the title reads"""
    m = np.clip((900 - np.arange(H)) / 420, 0, 1)[:, None, None]; return (im * (1 - k * m)).astype(np.uint8)


def day(photo, title, items, n, y0=640, x=330):
    """times down the left, what to eat on the right; bit n says which rows are filled in, the last one filled is yellow"""
    def f(d):
        d.text((W / 2, y0 - 250), title, font=HF(116), fill=PEN, anchor="mm"); tw = d.textlength(title, font=HF(116)) / 2; wob(d, [(W / 2 - tw, y0 - 175), (W / 2 + tw, y0 - 179)]); st = 250; wob(d, [(x, y0), (x, y0 + st * (len(items) - 1))], 7)
        for i, (a, b, c) in enumerate(items):
            y = y0 + i * st; on = (n >> i) & 1; d.ellipse([x - 24, y - 24, x + 24, y + 24], fill=PEN if on else (40, 44, 52), outline=PEN, width=6); d.text((x - 50, y), a, font=HF(84), fill=PEN, anchor="rm"); d.text((x + 70, y), b if on else "?", font=HF(88), fill=POP if on and c else PEN, anchor="lm")
    return chalk(photo, f)


if MODE == "around":
    EL += [E(bowl("cereal", 560), 0, 5.55, 540, 660, bob=5), E(box(["Cereal, not dinner,", "before GAA at 7:30"], 62, BLUE), 0, 4.9, 540, 290, front=True),
           E(bowl("pasta", 600), 5.7, 9.3, 540, 640, "drop"), E(box(["Dinner at 6:00"], 54), 6.0, 9.2, 540, 270, front=True),
           E(printed(X + "runs.jpg", 920, 1.45, -3, .66, .62, 1.7), 10.2, 13.8, 540, 560, "up"),
           E(bowl("cereal", 640), 14.8, 21.0, 540, 700, "up", bob=5), E(box(["Low-fat milk"], 48), 16.1, 17.4, 540, 290, front=True), E(box(["Over 40g of carbs"], 62), 17.4, 21.0, 540, 300, front=True)]
    r = lambda *a: rows([("1:00", a[0]), ("6:00", a[1]), ("9:00", a[2])]); c = "Cereal, low-fat milk"
    EL += [E(r(None, c, None), 21.0, 25.7, 540, 370, "drop", True), E(r(None, c, "Dinner"), 25.7, 31.0, 540, 370, "cut", True), E(r("Rice or pasta", c, "Dinner"), 31.0, 35.6, 540, 370, "cut", True),
           E(bowl("cereal", 330), 21.3, 25.6, 215, 760, bob=5), E(bowl("pasta", 350), 25.8, 29.3, 865, 750, bob=5), E(bowl("leafbowl", 350), 29.35, 31.0, 215, 750, bob=5),
           E(bowl("rice", 340), 31.1, 35.6, 215, 750, bob=5), E(bowl("pasta", 350), 31.7, 35.6, 865, 750, bob=5)]
    for i in range(9): EL.append(E(phone(f"mt/tr{i}.png", 610, 640, 1660), 35.8 if i == 0 else 38.3 + .22 * i, 38.52 + .22 * i if i < 8 else 99, 540, 470, "up" if i == 0 else "cut", True))
    EL.append(E(TAG, 37.0, 99, 540, 800, "pop", True))
elif MODE == "green":
    PH = 1400; P = lambda p, *a: ground(cover(X + p, W, PH, *a), PH)
    BG = [(0, P("loaf.jpg", .5, .62, 1.0)), (4.6, P("leaf.jpg", .5, .5, 1.0)), (8.5, P("night.jpg", .25, .5)), (10.9, P("tired.jpg", .5, .3)), (13.4, Clip("1469", 1.0, 330)),
          (18.4, P("stadium.jpg", .4, .5)), (26.2, P("spuds.jpg", .5, .5)), (30.35, P("loaf.jpg", .5, .62, 1.0)), (35.4, P("tired.jpg", .5, .3, 1.15)), (37.1, P("fridge.jpg", .5, .1)), (39.75, None)]
    BG[-1] = (39.75, (cv2.GaussianBlur(P("night.jpg", .25, .5), (0, 0), 24) * .7).astype(np.uint8))
    EL.append(E(box(["Don't cut bread in January", "if you play GAA"], 62, BLUE), 0, 4.5, 540, 330))
    def bars(k):
        im = Image.new("RGBA", (860, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, 859, 559], 28, fill=WHITE + (255,)); d.text((40, 52), "Hard running, 6 soccer players", font=F(46), fill=INK, anchor="lm")
        for y, lab, w, col in ((110, "Bread and spuds cut", 500, (176, 184, 196)), (330, "2 days of loads of carbs", int(500 + 165 * k), BLUE)):
            d.text((40, y + 32), lab, font=F(40, "SemiBold"), fill=(80, 90, 105), anchor="lm"); d.rounded_rectangle([40, y + 66, 40 + w, y + 156], 14, fill=col + (255,))
        if k >= 1: d.text((725, 441), "+⅓", font=F(74), fill=BLUE, anchor="lm")
        d.text((40, 526), "Balsom and others, 1999", font=F(28, "Regular"), fill=(120, 130, 145), anchor="lm")
        return np.array(im)
    EL.append(E(bars(0), 20.8, 23.3, 540, 540, "pop"))
    for i in range(9): EL.append(E(bars((i + 1) / 9), 23.3 + i * .05, 23.35 + i * .05 if i < 8 else 26.1, 540, 540, "cut"))
    sl = Image.open("cut/c_slice.png").convert("RGBA").resize((108, 65), Image.LANCZOS)
    def week(n):
        im = Image.new("RGBA", (960, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, 959, 329], 28, fill=WHITE + (255,))
        for i, D in enumerate("MTWTFSS"):
            x = 30 + 128.6 * i + 64; on = i != 4
            d.text((x, 60), D, font=F(50), fill=INK if on else (170, 178, 190), anchor="mm")
            if on and i < n: im.alpha_composite(sl, (int(x - sl.width / 2), 128))
            if i in (1, 3) and n > i or i == 6 and n > 6: d.text((x, 262), "Match" if i == 6 else "Train", font=F(36), fill=BLUE, anchor="mm")
        return np.array(im)
    st = [(30.5, 0), (30.75, 2), (31.45, 4), (32.6, 7), (35.3, 0)]
    for (a, n), (z, _) in zip(st, st[1:]): EL.append(E(week(n), a, z, 540, 420, "pop" if n == 0 else "cut"))
    for i in range(9): EL.append(E(phone(f"mt/tr{i}.png", 690, 640, 1660), 39.9 if i == 0 else 43.0 + .22 * i, 43.22 + .22 * i if i < 8 else 99, 540, 500, "up" if i == 0 else "cut"))
    EL.append(E(TAG, 40.9, 99, 540, 860, "pop"))
elif MODE == "split":
    PH = 690; V = lambda c, a: Clip(c, a); C = lambda p, *a: cover(X + p, W, PH, *a); BLK = C("coffee_wood.jpg", .62, .5, 1.0)
    BG = [(0, V("1469", 1.6)), (1.55, BLK), (3.8, V("1474", 6.6)), (5.95, V("1468", 1.4)), (7.75, V("1474", 10.0)), (10.45, V("1479", .1)), (12.65, V("1476", 12.6)), (14.3, V("1469", 18.2)), (16.5, V("1473", 10.6)), (18.85, BLK),
          (21.1, C("bagel.jpg", .55, .84, 1.0)), (27.1, V("1470", 1.4)), (31.2, C("oj.jpg", .5, .52, 1.0)), (34.55, V("1475", 10.2)), (36.5, V("1482", 8.4)), (39.2, (cv2.GaussianBlur(C("night.jpg", .3, .5), (0, 0), 22) * .75).astype(np.uint8))]
    EL += [E(box(["10K"], 60), 6.7, 7.75, 910, 330, front=True), E(box(["14K"], 60), 8.0, 10.45, 910, 330, front=True), E(box(["An hour before"], 52), 24.5, 27.1, 250, 150, front=True),
           E(box(["Out the door at 7:00"], 56), 28.2, 31.1, 540, 250, front=True), E(box(["First gel at 20 minutes"], 56), 35.5, 36.5, 540, 290, front=True)]
    for i in range(9): EL.append(E(phone(f"tool/t{i}.png", 545, 455, 1600), 39.4 if i == 0 else 41.3 + .22 * i, 41.52 + .22 * i if i < 8 else 99, 330, 330, "up" if i == 0 else "cut", True))
    EL.append(E(TAG, 42.9, 99, 835, 330, "pop", True)); SEAM = box(["Stop running 18K", "on a black coffee"], 62, BLUE)
elif MODE == "cut":                                             # him full screen, cutting to full-screen photos
    P = lambda p, *a: cover("px/r/" + p + ".jpg", W, H, *a); Q = lambda p, *a: cover(X + p + ".jpg", W, H, *a); w_ = LOOK[name]
    if w_ == "cereal":
        PL = [("1:00", "Rice or pasta", 0), ("6:00", "Big bowl of cereal", 1), ("9:00", "Dinner", 0)]; NT = P("0023d1df", .52, .5)
        BG = [(0, None), (1.83, shade(P("rt1_0", .45, .5), .4)), (3.03, None), (5.07, P("spag_0", .42, .6)), (5.93, P("hu1_2", .25, .5)), (7.3, None), (8.17, P("0008c0f1", .84, .5)), (9.77, P("00239ea0", .5, .5)), (11.6, None), (12.43, Q("cereal", .45, .5)), (13.8, Q("cereal", .5, .55, 1.6)), (14.8, None),
              (16.67, P("0024c214", .66, .5)), (18.3, day(NT, "Training at 7:30", PL, 2)), (20.27, P("0023d1ab", .37, .5)), (22.27, P("ja3_0", .6, .6)), (23.97, None), (26, P("sa1_0", .5, .5)), (27.2, P("sn2_0", .55, .5)), (28.17, day(NT, "Training at 7:30", PL, 7)), (29.57, None), (30.4, P("0009325e", .64, .5)), (31.6, None)]
        EL += [E(heading("BEFORE GAA AT 7:30", ["Cereal,", "not dinner"], 156), 0, 3.03, 540, 520, front=True), E(box(["Over 40g of carbs"], 62), 14.97, 16.67, 540, 420, front=True)]
        ask, sh, top, x0, x1, yy = 32.43, "mt/tr", 34.6, 640, 1660, 440
    else:
        BG = [(0, None), (0.97, shade(Q("coffee", .5, .2, 1.18), .3)), (2.17, shade(P("co3_0", .6, .5), .55)), (3.37, P("dm2_7", .5, .5)), (5.3, P("dm4_0", .66, .5)), (7.17, Clip("1469", 1.5)), (9.17, None), (10.37, P("dm5_0", .55, .5)), (11.8, Clip("1476", 1.0)), (13.53, None), (17, P("co3_3", .5, .5)), (19.03, None), (19.8, Q("bagel", .55, 1.0, 1.25)), (21.73, None),
              (24.03, Clip("1470", 1.4)), (25.37, None), (28.5, Q("oj_top", .55, .45, 1.15)), (30.43, None), (31.63, Clip("1474", 6.6)), (33.17, P("dm2_4", .43, .5)), (35.5, None)]
        EL += [E(heading("STOP RUNNING 18K", ["on a black", "coffee"], 156), 0, 3.37, 540, 520, front=True), E(box(["An hour before"], 62), 21.83, 23.43, 540, 420, front=True), E(box(["First gel at 20 minutes"], 62), 31.83, 33.17, 540, 420, front=True)]
        ask, sh, top, x0, x1, yy = 35.8, "tool/t", 37.8, 455, 1600, 440
    for i in range(9): EL.append(E(phone(f"{sh}{i}.png", 610, x0, x1), ask if i == 0 else top + .22 * i, top + .22 * (i + 1) if i < 8 else 99, 540, yy, "up" if i == 0 else "cut", True))
    EL.append(E(TAG, ask + 1, 99, 540, yy + 340, "pop", True))
elif MODE == "small":                                           # him in the bottom left, photos and drawings above him
    def P(p, cx=.5, cy=.5, z=1.0, d="px/r/", ph=1640):
        im = cover(d + p + ".jpg", W, ph, cx, cy, z); return ground(im, ph)
    Q = lambda p, *a: P(p, *a, d=X); w_ = LOOK[name]; HIDE = []
    if w_ == "bread":
        MUD = P("000aab2d", .45, .5)
        def third(d):
            d.text((W / 2, 230), "Hard running in a game", font=HF(104), fill=PEN, anchor="mm"); d.text((W / 2, 320), "6 soccer players", font=HF(70), fill=DIM, anchor="mm")
            for x, h, t, c in ((190, 360, "carbs cut", DIM), (520, 480, "2 days of carbs", POP)):
                y = 930; wob(d, [(x, y), (x, y - h), (x + 250, y - h), (x + 250, y)], 8, c); [wob(d, [(x + 14, y - 10 - k), (x + 236, y - 46 - k)], 4, c) for k in range(0, h - 50, 34)]; d.text((x + 125, y - h - 46), t, font=HF(62), fill=c, anchor="mm")
            wob(d, [(130, 932), (840, 932)], 7); [d.text((800, 600 + 74 * i), t, font=HF(78), fill=POP, anchor="lm") for i, t in enumerate(("a third", "more"))]
        def wk(n):
            def f(d):
                d.text((W / 2, 215), "Eat the bread", font=HF(116), fill=PEN, anchor="mm"); wob(d, [(260, 288), (830, 284)])
                for i, (a, b) in enumerate([("Mon", ""), ("Tue", "Train"), ("Wed", ""), ("Thu", "Train"), ("Fri", ""), ("Sat", ""), ("Sun", "Match")]):
                    y = 366 + i * 88; d.text((200, y), a, font=HF(80), fill=PEN if i != 4 else DIM, anchor="lm"); d.text((620, y), b, font=HF(80), fill=POP, anchor="lm") if n > i else None
                    if i < n and i != 4: wob(d, [(440, y + 4), (466, y + 30), (520, y - 32)], 9)
            return chalk(MUD, f)
        BG = [(0, shade(P("br4_0", .5, .5))), (3.37, P("ja1_0", .62, .5)), (4.2, P("br3_2", .3, .5)), (5.07, P("sp5_0", .5, .5)), (5.83, P("000aab2b", .45, .5)), (7.5, P("rt1_0", .4, .5)), (8.7, P("00092977", .54, .6)), (10.03, P("ja1_0", .68, .5, 1.25)), (11.8, P("0023d1df", .5, .5)), (13.37, P("xc3_0", .4, .5)), (14.7, P("sa1_0", .5, .5)), (15.67, P("0009325e", .62, .5)),
              (16.83, P("be3_0", .3, .7, 1.15)), (19.47, P("spag_0", .42, .6)), (21.1, chalk(MUD, third)), (23.7, P("br3_2", .3, .5, 1.15)), (24.43, P("sp5_0", .5, .5, 1.1)), (25.43, P("0008c0f1", .8, .5)), (27.07, wk(0)), (27.6, wk(2)), (28.1, wk(4)), (29.13, wk(7)), (31.4, MUD), (33.07, Q("fridge", .5, .3)), (35.73, (cv2.GaussianBlur(P("0023d1df"), (0, 0), 20) * .6).astype(np.uint8))]
        EL.append(E(heading("IF YOU PLAY GAA IN JANUARY", ["Don't cut", "the bread"], 156), 0, 3.37, 540, 450)); ask, sh, top = 35.87, "mt/tr", 38.5; SC = [(f"{sh}{i}.png", ask if i == 0 else top + .22 * i) for i in range(9)]
    else:
        MT = P("0023d1df"); PL = [("10:30", "Pasta or bagels", 1), ("Warm-up", "Banana", 0), ("Half-time", "Banana", 0)]; SPAG = P("spag_0", .42, .6)
        BG = [(0, shade(P("spag_0", .42, .3, 1.0), .62)), (3.27, P("spag_0", .46, .75, 1.35)), (4.97, P("fl2_0", .68, .5)), (6.5, P("be7_0", .8, .5)), (8.1, MT), (9.97, P("000aab2b", .45, .5)), (11.37, SPAG), (12.67, P("0009325e", .62, .5)), (14.17, P("bu3_0", .42, .5)), (15.73, P("spag_0", .46, .75, 1.35)), (17.47, Q("bagel", .5, 1.0, 1.15)), (18.83, Q("oj_top", .55, .4, 1.1)), (20.1, Q("banana", .585, .5)),
              (22.93, day(MT, "Match at 2:00", PL, 3, 500, 420)), (24.9, Q("oranges", .45, .5)), (26.5, Q("orange_plate", .5, .5)), (29.17, Q("banana", .585, .5, 1.15)), (32, P("be7_0", .3, .5)), (33.83, (cv2.GaussianBlur(MT, (0, 0), 20) * .6).astype(np.uint8))]
        EL += [E(heading("IF YOUR MATCH IS AT 2PM", ["Pasta at 12", "is too late"], 156), 0, 3.27, 540, 450), E(box(["10:30", "Big bowl of pasta"], 62), 3.57, 4.97, 540, 330), E(box(["10:30", "Big bowl of pasta"], 62), 15.87, 17.47, 540, 330), E(box(["Or 2 bagels with jam"], 62), 17.47, 18.83, 540, 330, "cut"), E(box(["And a glass of juice"], 62), 18.83, 20.1, 540, 330, "cut"),
               E(box(["Near the warm-up", "Banana, or a few jellies"], 62), 20.3, 22.93, 540, 330), E(box(["12 wedges of orange", "= 1 banana"], 62), 26.97, 29.17, 540, 330), E(box(["Half-time", "Banana, jellies or a gel"], 62), 29.27, 32, 540, 330)]
        ask = 34.03; SC = [(f"mt/s{i}.png", t) for i, t in enumerate((ask, 36.9, 37.6))] + [(f"mt/md{i}.png", 39 + .2 * i) for i in range(9)]
    for i, (p, t) in enumerate(SC): EL.append(E(phone(p, 690, 640, 1660), t, SC[i + 1][1] if i + 1 < len(SC) else 99, 540, 480, "up" if i == 0 else "cut"))
    EL.append(E(TAG, ask + 1, 99, 740, 850, "pop"))
else:                                                           # photo: full-screen photos, him in a small window
    P = lambda p, *a: cover(X + p, W, H, *a); U = lambda p, ph, *a: runon(cover(X + p, W, ph, *a))      # U: subject in the top part, clear of his window
    BAN = U("banana.jpg", 1250, .585, .5); BAG = U("bagel.jpg", 1300, .47, 1.0, 1.3)
    BG = [(0, P("pasta_side.jpg", .5, .62)), (3.4, P("pasta_bowl.jpg", .5, .62)), (5.5, P("club2.jpg", .33, .5)), (9.05, P("catch.jpg", .5, .5)), (11.45, P("pasta_table.jpg", .47, .3)), (15.5, P("club2.jpg", .52, .5)),
          (17.6, P("pasta_side.jpg", .5, .62, 1.1)), (19.75, BAG), (21.15, P("oj_top.jpg", .5, .45, 1.0)), (22.8, BAN), (25.95, P("pasta_bowl.jpg", .5, .62)), (28.35, P("oranges.jpg", .45, .5)),
          (33.4, BAN), (35.95, P("catch.jpg", .5, .4, 1.1)), (38.6, P("pasta_bowl.jpg", .5, .62)), (40.6, (cv2.GaussianBlur(P("club2.jpg", .47, .5), (0, 0), 26) * .8).astype(np.uint8))]
    y = 330
    EL += [E(box(["Pasta at 12 is too late", "for a 2pm match"], 62, BLUE), 0, 5.4, 540, y, front=True), E(box(["12:00 is too late"], 62), 14.6, 17.5, 540, y, front=True),
           E(box(["10:30", "Big bowl of pasta"], 62), 17.8, 19.75, 540, y, front=True), E(box(["10:30", "Or 2 bagels and jam"], 62), 19.75, 21.15, 540, y, "cut", True), E(box(["10:30", "And a glass of juice"], 62), 21.15, 22.7, 540, y, "cut", True),
           E(box(["After the warm-up", "Banana"], 62), 23.1, 25.9, 540, y, front=True), E(box(["12 wedges of orange", "= 1 banana"], 62), 31.6, 33.4, 540, y, front=True), E(box(["Half-time", "Another banana"], 62), 33.5, 35.9, 540, y, front=True),
           E(rows([("10:30", "Pasta, or 2 bagels"), ("Warm-up", "Banana"), ("Half-time", "Banana")], 900, 50, 128), 38.7, 40.6, 540, 460, "drop", True)]
    for i, (z0, z1) in enumerate([(40.8, 43.5), (43.5, 43.8), (43.8, 45.0)]): EL.append(E(phone(f"mt/s{i}.png", 660, 640, 1660), z0, z1, 540, 480, "up" if i == 0 else "cut", True))
    for i in range(9): EL.append(E(phone(f"mt/md{i}.png", 660, 640, 1660), 45.0 + .2 * i, 45.2 + .2 * i if i < 8 else 99, 540, 480, "cut", True))
    EL.append(E(TAG, 41.4, 99, 540, 850, "pop", True))
    WW, WH, WX, WY = 440, 570, 50, 1010; m_ = Image.new("L", (WW, WH), 0); ImageDraw.Draw(m_).rounded_rectangle([0, 0, WW - 1, WH - 1], 40, fill=255); WM = np.array(m_).astype(np.float32)[..., None] / 255
    f_ = Image.new("RGBA", (WW + 16, WH + 16), (0, 0, 0, 0)); ImageDraw.Draw(f_).rounded_rectangle([0, 0, WW + 15, WH + 15], 48, fill=WHITE + (255,)); FRM = sticker(f_, WW + 16, 0, 0)

CUTS = np.cumsum([b - a for a, b in json.load(open(T + "keep.json"))]); DY = 110


def frame(n, car, pha=None, fgr=None):
    t = n / FPS
    if BG:
        i = max(k for k, b in enumerate(BG) if b[0] <= t + 1e-3); s, p = BG[i]; u = t - s; bg = None if p is None else p.at(u) if isinstance(p, Clip) else push(p, 1 + (.03 if MODE in ("cut", "small") else .014) * u) if p.shape[0] == H else p
    if MODE == "split":
        fr = np.empty((H, W, 3), np.float32); z = 1.0 if int(np.searchsorted(CUTS, t + 1e-3)) % 2 == 0 else 1.035; c = cv2.resize(car, (W, H), interpolation=cv2.INTER_LANCZOS4)
        c = cv2.warpAffine(c, np.float32([[z, 0, (1 - z) * 540], [0, z, (1 - z) * 1050 + 90]]), (W, H), borderMode=cv2.BORDER_REFLECT); fr[:] = (c.astype(np.float32) / 255) ** .92 * 255
        fr[:PH] = bg[560:560 + PH] if bg.shape[0] == H else bg
    elif MODE == "around":
        z = 1.0 if int(np.searchsorted(CUTS, t + 1e-3)) % 2 == 0 else 1.03; M = np.float32([[1.5 * z, 0, (1 - z) * 540], [0, 1.5 * z, (1 - z) * 1100 + DY]])
        c = (cv2.warpAffine(car, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32) / 255) ** .9 * 255
        al = cv2.warpAffine(pha, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)[..., None] / 255; al[:DY] = 0; fr = c * .8
    elif MODE == "cut" and bg is None:
        z = 1.5 * (1.0 if int(np.searchsorted(CUTS, t + 1e-3)) % 2 == 0 else 1.06); fr = (cv2.warpAffine(car, np.float32([[z, 0, 540 - 360 * z], [0, z, 1130 - 740 * z]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32) / 255) ** .9 * 255
    else: fr = bg.astype(np.float32).copy()
    if MODE == "photo":
        z = 1.0 if int(np.searchsorted(CUTS, t + 1e-3)) % 2 == 0 else 1.05; cw = 560 / z; ch = cw * WH / WW; x, y = 360 - cw / 2, 800 - ch * .5
        c = cv2.warpAffine(car, np.float32([[WW / cw, 0, -x * WW / cw], [0, WW / cw, -y * WW / cw]]), (WW, WH), flags=cv2.INTER_AREA if cw > WW else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        put(fr, FRM, WX + WW / 2, WY + WH / 2); c = (c.astype(np.float32) / 255) ** .9 * 255; fr[WY:WY + WH, WX:WX + WW] = fr[WY:WY + WH, WX:WX + WW] * (1 - WM) + c * WM
    for e in EL:
        if not e.front: e.draw(fr, t)
    if MODE == "around": fr = fr * (1 - al) + c * al
    if MODE == "small":                                          # bottom left, over a dark foot
        k = np.clip((np.arange(H) - 1080) / 700, 0, 1)[:, None, None]; fr = fr * (1 - .62 * k)
        sc = 1.2; M = np.float32([[sc, 0, -128], [0, sc, 620]]); a = np.clip((cv2.warpAffine(pha, M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32) / 255 - .04) / .92, 0, 1); f = (np.clip(cv2.warpAffine(fgr, M, (W, H), flags=cv2.INTER_CUBIC).astype(np.float32) / 255, 0, 1) ** .86 * 1.02).clip(0, 1) * 255
        a *= np.clip((735 - np.arange(W)) / 26, 0, 1)[None, :]; fr = fr * (1 - a[..., None]) + f * a[..., None]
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


R_ = [reader(T + "cut_v.mp4")] + ([reader(T + "pha.mkv")] if MODE in ("around", "green", "small") else []) + ([reader(T + "fgr.mkv")] if G or MODE == "small" else [])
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

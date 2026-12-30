"""The house look (P314, P317): boxes, photo crops, the big serif title and the hand-drawn plans. Run from the work folder (fonts/ and photos are relative to it)."""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920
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


def phone(p, w):
    """the live tool: just the dark clock card, so no pale page round it (P322). Made by tool_shots.js"""
    im = Image.open(p).convert("RGB"); im = im.crop((3, 3, im.width - 3, im.height - 6)); im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], int(w * .06), fill=255); im.putalpha(m); return np.array(im)


def mood(im, force=False):
    """no white anywhere (P321): a pale sky goes stormy from the top down, a pale table goes darker and richer at the edges"""
    a = im.astype(np.float32) / 255; h, w = a.shape[:2]; lo, hi = a.min(2), a.max(2); pale = (lo > .7) & (hi - lo < .14); p, top = pale.mean(), pale[:h // 3].mean()
    if not force and p < .08 and top < .2: return im
    y = np.arange(h)[:, None] / h; x = np.arange(w)[None] / w; k = np.ones((h, w), np.float32)
    if force or top > .35: k *= 1 - .62 * np.clip(1 - y / .62, 0, 1) ** .8
    k *= 1 - .42 * np.clip(np.hypot((x - .5) / .72, (y - .5) / .72) - .35, 0, 1)
    soft = cv2.GaussianBlur(np.clip((lo - .52) / .24, 0, 1) * np.clip(1 - (hi - lo - (.24 if force else .1)) / (.2 if force else .12), 0, 1), (0, 0), 7 if force else 1.5); k = 1 - (1 - k) * (.3 + .7 * soft)      # the sky takes it, not the face
    return ((a ** (1.12 + .25 * soft[..., None])) * k[..., None] * 255).clip(0, 255).astype(np.uint8)


def cover(p, PW, PH, cx=.5, cy=.5, z=1.0, dim=1.0):
    im = np.array(Image.open(p).convert("RGB")); h, w = im.shape[:2]; s = max(PW / w, PH / h) * z; cw, ch = PW / s, PH / s
    x, y = min(max(cx * w - cw / 2, 0), w - cw), min(max(cy * h - ch / 2, 0), h - ch)
    im = cv2.resize(im[int(y):int(y + ch), int(x):int(x + cw)], (PW, PH), interpolation=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA).astype(np.float32) / 255
    return mood((np.clip((im - .5) * 1.05 + .49, 0, 1) * 255 * dim).astype(np.uint8))


def ground(im, PH):
    """photo on top, melting into its own blur below"""
    full = np.vstack([im, im[::-1][1:H - PH + 1]]).astype(np.float32); b = cv2.GaussianBlur(full, (0, 0), 30)
    m = np.clip((np.arange(H) - (PH - 330)) / 300, 0, 1)[:, None, None]; m = m * m * (3 - 2 * m); return ((full * (1 - m) + b * m) * (1 - .22 * m)).clip(0, 255).astype(np.uint8)


def runon(im):
    """the photo's own table or wall carried on below it, so nothing repeats"""
    low = cv2.GaussianBlur(np.repeat(np.median(im[-60:], axis=0, keepdims=True).astype(np.float32), 200, axis=0), (0, 0), 330, borderType=cv2.BORDER_REPLICATE)[100:101]; ph = im.shape[0]; full = np.repeat(low, H, axis=0); full[:ph] = im
    m = np.clip((np.arange(H) - (ph - 220)) / 220, 0, 1)[:, None, None]; m = m * m * (3 - 2 * m); return (full * (1 - m) + low * m).clip(0, 255).astype(np.uint8)


def push(im, k): h, w = im.shape[:2]; return cv2.warpAffine(im, np.float32([[k, 0, (1 - k) * w / 2], [0, k, (1 - k) * h * .4]]), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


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


def prop(p, w, rot=0):
    """a cut-out for the hook: no white edge, a soft shadow, like Oren's and Miranda's"""
    return sticker(p, w, rot, 0)


def above(im, top):
    """more sky or grass above a photo, so the title clears the face: the top edge carried up and softened, never a mirror image"""
    h, w = im.shape[:2]; edge = np.repeat(cv2.GaussianBlur(im[:24].astype(np.float32).mean(0, keepdims=True), (0, 0), w / 5), h, axis=0); full = edge.copy(); full[top:] = im[:h - top]
    m = np.clip((np.arange(h) - top) / (h * .09), 0, 1)[:, None, None]; m = m * m * (3 - 2 * m); return (full * m + edge * (1 - m)).clip(0, 255).astype(np.uint8)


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


def wedges(photo, total):
    """12 orange wedges, then what they add up to: drawn, because no real photo shows the count"""
    def f(d):
        O = (255, 170, 60)
        for i in range(12):
            x, y = 200 + (i % 4) * 226, 330 + (i // 4) * 170; A = [(x - 84 * np.cos(t), y + 74 * np.sin(t)) for t in np.linspace(0, np.pi, 9)]; wob(d, A + [A[0]], 8, O)
            for t in (.3, .5, .7): wob(d, [(x, y + 6), (x - 70 * np.cos(np.pi * t), y + 60 * np.sin(np.pi * t))], 4, O)
        d.text((W / 2, 220), "12 wedges of orange", font=HF(108), fill=PEN, anchor="mm")
        if total: d.text((W / 2, 890), "= 1 banana", font=HF(130), fill=POP, anchor="mm")
    return chalk(photo, f)


def tiktok(lines, fs=62, font="dn/TikTokSans-600.ttf"):
    """TikTok's own text: black on a white box that hugs each line"""
    k = 3; f = ImageFont.truetype(font, fs * k); lh = int(fs * 1.32) * k; px, py = int(fs * .42) * k, int(fs * .16) * k; d = ImageDraw.Draw(Image.new("L", (1, 1))); ws = [d.textlength(t, font=f) for t in lines]
    w, h, m = int(max(ws)) + 2 * px + 40 * k, lh * len(lines) + 2 * py + 40 * k, 20 * k; M = Image.new("L", (w, h), 0); d = ImageDraw.Draw(M)
    for i, a in enumerate(ws): d.rectangle([w / 2 - a / 2 - px, m + i * lh, w / 2 + a / 2 + px, m + (i + 1) * lh + 2 * py], fill=255)
    M = Image.fromarray(np.where(cv2.GaussianBlur(np.array(M), (0, 0), fs * .2 * k) > 127, 255, 0).astype(np.uint8)); im = Image.new("RGBA", (w, h), (255, 255, 255, 0)); im.putalpha(M); d = ImageDraw.Draw(im)
    for i, t in enumerate(lines): d.text((w / 2, m + py + (i + .5) * lh), t, font=f, fill=(0, 0, 0, 255), anchor="mm")
    return np.array(im.resize((w // k, h // k), Image.LANCZOS))

#!/usr/bin/env python3
"""Photo carousels from the same ideas (P310, P311): one full photo a slide, one or two lines on it. usage: carousel_photo.py <work dir> <out dir>"""
import sys, os
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
work, out = sys.argv[1:3]; os.chdir(work); W, H = 1080, 1350; FD = "/usr/share/fonts/opentype/inter/Inter-"; F = lambda s, w="Bold": ImageFont.truetype(f"{FD}{w}.otf", s); X = "px/h/"
BLUE, INK = (36, 139, 242), (17, 24, 39)


def photo(p, cx=.5, cy=.5, z=1.0):
    im = np.array(Image.open(X + p).convert("RGB")); h, w = im.shape[:2]; s = max(W / w, H / h) * z; cw, ch = W / s, H / s; x, y = min(max(cx * w - cw / 2, 0), w - cw), min(max(cy * h - ch / 2, 0), h - ch)
    im = cv2.resize(im[int(y):int(y + ch), int(x):int(x + cw)], (W, H), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4).astype(np.float32) / 255
    return Image.fromarray((np.clip((im - .5) * 1.04 + .5, 0, 1) * 255).astype(np.uint8))


def label(im, lines, y, blue=False, fs=64):
    d = ImageDraw.Draw(im); f = F(fs, "SemiBold" if blue else "Bold"); L = int(fs * 1.22); w = max(d.textlength(t, font=f) for t in lines) + 76; h = L * len(lines) + 50
    d.rounded_rectangle([W / 2 - w / 2, y, W / 2 + w / 2, y + h], 20, fill=BLUE if blue else "white")
    for i, t in enumerate(lines): d.text((W / 2, y + 25 + L * (i + .5)), t, font=f, fill="white" if blue or False else (BLUE if i == 0 and len(lines) > 1 and lines[0][0] in "0123456789AH" else INK), anchor="mm")


def table(im, head, rows, y):
    d = ImageDraw.Draw(im); rh = 112; h = rh * len(rows) + 130; d.rounded_rectangle([60, y, W - 60, y + h], 28, fill="white"); d.text((108, y + 66), head, font=F(56), fill=INK, anchor="lm"); col = max(d.textlength(a, font=F(50)) for a, _ in rows) + 150
    for i, (a, b) in enumerate(rows):
        yy = y + 112 + rh * (i + .5); d.line([108, yy - rh / 2, W - 108, yy - rh / 2], fill=(226, 230, 236), width=3); d.text((108, yy), a, font=F(50), fill=BLUE, anchor="lm"); d.text((col, yy), b, font=F(50, "SemiBold"), fill=INK, anchor="lm")


C = {
 "pasta": [(("pasta_side.jpg", .5, .56), ["Pasta at 12 is too late", "for a 2pm match"], 110, True), (("pasta_table.jpg", .47, .3), ["10:30", "Big bowl of pasta"], 1060), (("bagel.jpg", .47, 1.0, 1.25), ["Or 2 bagels with jam", "and a glass of juice"], 110),
           (("banana.jpg", .585, .5), ["After the warm-up", "A banana"], 110), (("oranges.jpg", .5, .5), ["Half-time", "You'd need 12 orange wedges to", "match 1 banana, so bring another"], 110, False, 56),
           (("catch.jpg", .5, .3), "Match at 2", [("10:30", "Pasta, or 2 bagels"), ("Warm-up", "Banana after it"), ("Half-time", "Banana")], 640)],
 "cereal": [(("cereal.jpg", .47, .55), ["Cereal, not dinner,", "before GAA at 7:30"], 110, True), (("pasta_bowl.jpg", .5, .62), ["Eat your dinner at 6 and", "you'll feel it in every sprint"], 110, False, 60), (("cereal.jpg", .47, .6, 1.25), ["6:00", "Big bowl of Rice Krispies,", "low-fat milk. Over 40g of carbs"], 960, False, 58),
            (("rice.jpg", .5, .5), ["1:00", "Have rice or pasta. The cereal won't", "make up for a few leaves at lunch"], 100, False, 52), (("pasta_side.jpg", .5, .56), ["9:00", "Your dinner's still there"], 110),
            (("night.jpg", .3, .5), "Training at 7:30", [("1:00", "Rice or pasta"), ("6:00", "Cereal, low-fat milk"), ("9:00", "Dinner")], 420)]}
for n, S in C.items():
    for i, s in enumerate(S, 1):
        im = photo(*s[0])
        if isinstance(s[1], str): table(im, *s[1:]); label(im, ["Your own times: link in our bio"], 1190, True, 50)
        else: label(im, s[1], s[2], *(s[3:]))
        im.save(f"{out}/carousel-{n}-{i}.jpg", quality=94)

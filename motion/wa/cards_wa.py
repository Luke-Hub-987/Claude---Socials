#!/usr/bin/env python3
"""Top-zone cut-in cards for the Working Athlete reels (P280 v3, 8 Dec).

Every card is 800 x 305, rounded 16 px, with a subtle border and shadow,
placed at y 245-550, x 140-940 on a 1080 x 1920 transparent frame, so the
Instagram 3:4 profile-grid crop (240 px off the top) never clips it.
No solid blue text boxes (they collide with the blue OST pill): rules,
timelines and comparisons are WHITE cards with navy text, real photos and
tick/cross badges.
Kinds: photo, split, trio, label, compare, duo, timeline, gauge.
"""
import math, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
CW, CH = 800, 305
CX0, CY0 = 140, 245
R = 16
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
XBOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
GREEN, RED, AMBER = (22, 163, 74), (220, 38, 38), (245, 158, 11)
NAVY, GREY, BLUE = (15, 27, 51), (88, 96, 110), (0, 149, 246)


def set_geom(cw=800, ch=305, cy0=245, r=16):
    """Card size and position for a batch (v4, 9 Dec: 880 x 277 at y 248)."""
    global CW, CH, CX0, CY0, R
    CW, CH, CY0, R = cw, ch, cy0, r
    CX0 = (W - cw) // 2


def font(p, s):
    return ImageFont.truetype(p, s)


def fit(path, w, h, mode="cover", focus=(0.5, 0.5), bg="white"):
    im = Image.open(path).convert("RGB")
    if mode == "contain":
        im.thumbnail((w, h), Image.LANCZOS)
        out = Image.new("RGB", (w, h), bg)
        out.paste(im, ((w - im.width) // 2, (h - im.height) // 2))
        return out
    s = max(w / im.width, h / im.height)
    im = im.resize((max(w, round(im.width * s)), max(h, round(im.height * s))), Image.LANCZOS)
    x = int((im.width - w) * focus[0]); y = int((im.height - h) * focus[1])
    return im.crop((x, y, x + w, y + h))


def tiles(paths, w, h, modes=None, gap=4):
    """One or more photos side by side in a w x h box."""
    paths = paths if isinstance(paths, list) else [paths]
    n = len(paths); tw = (w - gap * (n - 1)) // n
    out = Image.new("RGB", (w, h), "white")
    for i, p in enumerate(paths):
        out.paste(fit(p, tw, h, (modes or ["cover"] * n)[i]), (i * (tw + gap), 0))
    return out


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) > maxw and cur:
            lines.append(cur); cur = w_
        else:
            cur = t
    return lines + ([cur] if cur else [])


def tag(card, text, pos="bl", size=30, fg="white", bg=(17, 17, 17, 225)):
    d = ImageDraw.Draw(card)
    f = font(BOLD, size)
    b = d.textbbox((0, 0), text, font=f)
    tw, th = b[2] - b[0], b[3] - b[1]
    px, py = 16, 10
    bw, bh = tw + 2 * px, th + 2 * py
    x = 14 if pos[1] == "l" else (CW - bw - 14 if pos[1] == "r" else (CW - bw) // 2)
    y = CH - bh - 14 if pos[0] == "b" else 14
    ov = Image.new("RGBA", card.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle([x, y, x + bw, y + bh], 12, fill=bg)
    ImageDraw.Draw(ov).text((x + px - b[0], y + py - b[1]), text, font=f, fill=fg)
    card.alpha_composite(ov)


def mark(card, x, y, ok, r=28):
    d = ImageDraw.Draw(card)
    d.ellipse([x - r, y - r, x + r, y + r], fill=GREEN if ok else RED, outline="white", width=4)
    if ok:
        d.line([(x - r * .45, y + r * .02), (x - r * .1, y + r * .35), (x + r * .5, y - r * .35)], fill="white", width=max(4, r // 4), joint="curve")
    else:
        k = r * .38
        d.line([(x - k, y - k), (x + k, y + k)], fill="white", width=max(4, r // 4))
        d.line([(x - k, y + k), (x + k, y - k)], fill="white", width=max(4, r // 4))


def frame(card):
    """Rounded card with a light border and a soft shadow on a full transparent frame."""
    mask = Image.new("L", (CW, CH), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, CW - 1, CH - 1], R, fill=255)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([CX0, CY0 + 10, CX0 + CW, CY0 + CH + 10], R, fill=(0, 0, 0, 170))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))   # P284: a darker shadow for depth
    c = card.convert("RGBA"); c.putalpha(mask)
    out.alpha_composite(c, (CX0, CY0))
    ImageDraw.Draw(out).rounded_rectangle([CX0, CY0, CX0 + CW - 1, CY0 + CH - 1], R, outline=(226, 230, 236, 255), width=3)
    return out


def photo(path, label=None, mode="cover", focus=(0.5, 0.5), label_pos="bl", bg="white"):
    c = fit(path, CW, CH, mode, focus, bg).convert("RGBA")
    if label:
        tag(c, label, label_pos)
    return frame(c)


def split(a, b, la, lb, oka=True, okb=False, modes=("contain", "contain"), focus=((.5, .5), (.5, .5))):
    c = Image.new("RGBA", (CW, CH), "white")
    hw = CW // 2
    for i, (p, m, f) in enumerate(zip((a, b), modes, focus)):
        c.paste(fit(p, hw - 3, CH, m, f), (i * (hw + 3), 0))
    ImageDraw.Draw(c).rectangle([hw - 3, 0, hw + 3, CH], fill=(230, 232, 236))
    tag(c, la, "bl", 28, bg=(GREEN + (235,)) if oka else (RED + (235,)))
    tag(c, lb, "br", 28, bg=(GREEN + (235,)) if okb else (RED + (235,)))
    mark(c, 42, 42, oka); mark(c, CW - 42, 42, okb)
    return frame(c)


def trio(paths, labels, title=None, modes=None):
    c = Image.new("RGBA", (CW, CH), "white")
    n = len(paths); w = (CW - (n - 1) * 6) // n
    top = 56 if title else 0
    for i, p in enumerate(paths):
        c.paste(fit(p, w, CH - top - 50, (modes or ["contain"] * n)[i]), (i * (w + 6), top))
    d = ImageDraw.Draw(c)
    if title:
        f = font(XBOLD, 34); b = d.textbbox((0, 0), title, font=f)
        d.rectangle([0, 0, CW, top], fill=BLUE)
        d.text(((CW - (b[2] - b[0])) // 2 - b[0], (top - (b[3] - b[1])) // 2 - b[1]), title, font=f, fill="white")
    f = font(BOLD, 28)
    for i, t in enumerate(labels):
        b = d.textbbox((0, 0), t, font=f)
        d.text((i * (w + 6) + (w - (b[2] - b[0])) // 2 - b[0], CH - 40 - b[1]), t, font=f, fill=NAVY)
    return frame(c)


def label(rows, head="Nutrition (per bar)", foot=None):
    """A nutrition-panel crop. rows: (name, value, highlight, indent)."""
    c = Image.new("RGBA", (CW, CH), "white")
    d = ImageDraw.Draw(c)
    fh, fr = font(XBOLD, 36), font(SEMI, 36)
    d.rectangle([20, 18, CW - 20, CH - 18], outline=NAVY, width=4)
    d.text((38, 32), head, font=fh, fill=NAVY)
    d.line([(20, 86), (CW - 20, 86)], fill=NAVY, width=7)
    y = 98
    for name, val, hi, ind in rows:
        if hi:
            d.rectangle([26, y - 4, CW - 26, y + 48], fill=(255, 225, 60))
        d.text((38 + (34 if ind else 0), y + 2), name, font=fh if hi else fr, fill=NAVY)
        if val:
            b = d.textbbox((0, 0), val, font=fh)
            d.text((CW - 38 - (b[2] - b[0]), y + 2), val, font=fh, fill=NAVY)
        y += 60
        d.line([(26, y - 8), (CW - 26, y - 8)], fill=(160, 160, 160), width=2)
    return frame(c)


def compare(paths, title, sub, ok=True, img_w=330, modes=None):
    """White card: photo(s) left, badge + title + sub right."""
    c = Image.new("RGBA", (CW, CH), "white")
    c.paste(tiles(paths, img_w, CH, modes), (0, 0))
    d = ImageDraw.Draw(c)
    x0 = img_w + 34; maxw = CW - x0 - 28
    mark(c, x0 + 28, 58, ok, 28)
    ft, fs = font(XBOLD, 46), font(BOLD, 31)
    y = 104
    for l in wrap(d, title, ft, maxw):
        d.text((x0, y), l, font=ft, fill=NAVY); y += 54
    y += 8
    for l in wrap(d, sub, fs, maxw):
        d.text((x0, y), l, font=fs, fill=GREY); y += 40
    return frame(c)


def duo(a, b, ta, tb, sa="", sb="", oka=False, okb=True, modes_a=None, modes_b=None):
    """Two white columns: photo(s), badge, title, sub."""
    c = Image.new("RGBA", (CW, CH), "white")
    hw = (CW - 6) // 2; ih = 158
    for i, (p, m) in enumerate(((a, modes_a), (b, modes_b))):
        c.paste(tiles(p, hw, ih, m), (i * (hw + 6), 0))
    d = ImageDraw.Draw(c)
    d.rectangle([hw, 0, hw + 5, CH], fill=(230, 232, 236))
    ft, fs = font(XBOLD, 31), font(BOLD, 27)
    for i, (t, s, ok) in enumerate(((ta, sa, oka), (tb, sb, okb))):
        x0 = i * (hw + 6)
        mark(c, x0 + 36, ih + 40, ok, 22)
        y = ih + 22
        for l in wrap(d, t, ft, hw - 90):
            d.text((x0 + 70, y), l, font=ft, fill=NAVY); y += 37
        y += 4
        for l in wrap(d, s, fs, hw - 90):
            d.text((x0 + 70, y), l, font=fs, fill=GREY); y += 33
    return frame(c)


def draw_gauge(img, cx, cy, r, level, label_e="E", label_f="F"):
    d = ImageDraw.Draw(img)
    box = [cx - r, cy - r, cx + r, cy + r]
    for a0, a1, col in ((180, 225, RED), (225, 270, AMBER), (270, 360, GREEN)):
        d.arc(box, a0, a1, fill=col, width=max(10, r // 6))
    ang = math.radians(180 + 180 * level)
    nx, ny = cx + (r - 16) * math.cos(ang), cy + (r - 16) * math.sin(ang)
    d.line([(cx, cy), (nx, ny)], fill=NAVY, width=max(5, r // 14))
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=NAVY)
    f = font(XBOLD, max(20, r // 4))
    d.text((cx - r - 4, cy + 8), label_e, font=f, fill=RED)
    d.text((cx + r - 18, cy + 8), label_f, font=f, fill=GREEN)


def gauge(title, sub, level=0.12):
    """White card: a fuel gauge reading low, plus the line."""
    c = Image.new("RGBA", (CW, CH), "white")
    draw_gauge(c, 175, 200, 130, level)
    d = ImageDraw.Draw(c)
    x0 = 345; maxw = CW - x0 - 30
    ft, fs = font(XBOLD, 50), font(BOLD, 31)
    lines_t = wrap(d, title, ft, maxw); lines_s = wrap(d, sub, fs, maxw)
    y = (CH - (len(lines_t) * 58 + 12 + len(lines_s) * 40)) // 2
    for l in lines_t:
        d.text((x0, y), l, font=ft, fill=NAVY); y += 58
    y += 12
    for l in lines_s:
        d.text((x0, y), l, font=fs, fill=GREY); y += 40
    return frame(c)


def timeline(items):
    """White card: 3 steps left to right with arrows. item: {img|gauge|text, label, ok?}."""
    c = Image.new("RGBA", (CW, CH), "white")
    n = len(items); gap = 40; w = (CW - gap * (n - 1) - 24) // n; ih = 190
    d = ImageDraw.Draw(c)
    fl = font(XBOLD, 29)
    for i, it in enumerate(items):
        x0 = 12 + i * (w + gap)
        if "img" in it:
            tile = fit(it["img"], w, ih, it.get("mode", "cover"), tuple(it.get("focus", (.5, .5))))
            m = Image.new("L", (w, ih), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, ih - 1], 12, fill=255)
            c.paste(tile, (x0, 14), m)
        elif "gauge" in it:
            draw_gauge(c, x0 + w // 2, 14 + ih - 40, min(w // 2 - 14, 110), it["gauge"])
        if "ok" in it:
            mark(c, x0 + w - 24, 38, it["ok"], 20)
        lines = wrap(d, it["label"], fl, w)
        y = 14 + ih + 14
        for l in lines:
            b = d.textbbox((0, 0), l, font=fl)
            d.text((x0 + (w - (b[2] - b[0])) // 2 - b[0], y), l, font=fl, fill=tuple(it.get("color", NAVY))); y += 35
        if i < n - 1:
            ax = x0 + w + 6; ay = 14 + ih // 2
            d.line([(ax, ay), (ax + gap - 14, ay)], fill=NAVY, width=6)
            d.polygon([(ax + gap - 6, ay), (ax + gap - 20, ay - 11), (ax + gap - 20, ay + 11)], fill=NAVY)
    return frame(c)


def rows(items, title=None):
    """White card: one row per line, each with a tick/cross badge (or none), bold text and an optional grey sub."""
    c = Image.new("RGBA", (CW, CH), "white")
    d = ImageDraw.Draw(c)
    big = 40 if CH >= 300 else 34
    ft, fs, fh = font(XBOLD, big), font(BOLD, 26 if CH < 300 else 28), font(XBOLD, 30)
    y = 22
    if title:
        d.text((30, y), title, font=fh, fill=GREY); y += 48
    n = len(items); slot = (CH - y - 14) // n
    for it in items:
        cy = y + slot // 2
        x0 = 30
        if it.get("warn"):              # amber caution badge (v5)
            r_ = 26; d.ellipse([x0, cy - r_, x0 + 2 * r_, cy + r_], fill=AMBER, outline="white", width=4)
            fb = font(XBOLD, 36); d.text((x0 + r_, cy + 1), "!", font=fb, fill="white", anchor="mm"); x0 += 70
        elif "ok" in it:
            mark(c, x0 + 26, cy, it["ok"], 26); x0 += 70
        lines = wrap(d, it["text"], ft, CW - x0 - 30)
        hh = len(lines) * (big + 6) + (32 if it.get("sub") else 0)
        yy = cy - hh // 2
        for l in lines:
            d.text((x0, yy), l, font=ft, fill=(17, 24, 39)); yy += big + 6
        if it.get("sub"):
            d.text((x0, yy + 2), it["sub"], font=fs, fill=GREY)
        y += slot
        if it is not items[-1]:
            d.line([(30, y), (CW - 30, y)], fill=(229, 231, 235), width=3)
    return frame(c)


KINDS = {"photo": photo, "split": split, "trio": trio, "label": label, "compare": compare,
         "duo": duo, "gauge": gauge, "timeline": timeline, "rows": rows}


def build(spec, img_root, out_dir):
    """spec: {name: [kind, args]} with image paths relative to img_root."""
    os.makedirs(out_dir, exist_ok=True)
    P = lambda p: [P(x) for x in p] if isinstance(p, list) else (p if os.path.isabs(p) else os.path.join(img_root, p))
    for name, (kind, kw) in spec.items():
        kw = dict(kw)
        for k in ("path", "a", "b", "paths"):
            if k in kw:
                kw[k] = P(kw[k])
        if kind == "timeline":
            kw["items"] = [dict(it, img=P(it["img"])) if "img" in it else it for it in kw["items"]]
        if "focus" in kw and kind == "photo":
            kw["focus"] = tuple(kw["focus"])
        if "focus" in kw and kind == "split":
            kw["focus"] = tuple(tuple(f) for f in kw["focus"])
        if kind == "label":
            kw["rows"] = [tuple(r) for r in kw["rows"]]
        KINDS[kind](**kw).save(os.path.join(out_dir, name + ".png"))

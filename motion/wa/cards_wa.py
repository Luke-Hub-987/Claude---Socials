#!/usr/bin/env python3
"""Top-zone cut-in cards for the Working Athlete reels (P280 v2, 8 Dec).

Every card is 800 x 380, rounded 16 px, white with a subtle border and shadow,
placed at y 210-590, x 140-940 on a 1080 x 1920 transparent frame.
Card kinds: photo, split (tick vs cross), trio, label (nutrition panel), text.
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
CW, CH = 800, 380
CX0, CY0 = 140, 210
R = 16
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
XBOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
GREEN, RED, INK, BLUE = (22, 163, 74), (220, 38, 38), (17, 17, 17), (0, 149, 246)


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
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - w) * focus[0]); y = int((im.height - h) * focus[1])
    return im.crop((x, y, x + w, y + h))


def tag(card, text, pos="bl", size=32, fg="white", bg=(17, 17, 17, 225)):
    d = ImageDraw.Draw(card)
    f = font(BOLD, size)
    b = d.textbbox((0, 0), text, font=f)
    tw, th = b[2] - b[0], b[3] - b[1]
    px, py = 18, 11
    bw, bh = tw + 2 * px, th + 2 * py
    x = 16 if pos[1] == "l" else (CW - bw - 16 if pos[1] == "r" else (CW - bw) // 2)
    y = CH - bh - 16 if pos[0] == "b" else 16
    ov = Image.new("RGBA", card.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle([x, y, x + bw, y + bh], 12, fill=bg)
    ImageDraw.Draw(ov).text((x + px - b[0], y + py - b[1]), text, font=f, fill=fg)
    card.alpha_composite(ov)


def mark(card, x, y, ok, r=30):
    d = ImageDraw.Draw(card)
    d.ellipse([x - r, y - r, x + r, y + r], fill=GREEN if ok else RED, outline="white", width=4)
    if ok:
        d.line([(x - r * .45, y + r * .02), (x - r * .1, y + r * .35), (x + r * .5, y - r * .35)], fill="white", width=8, joint="curve")
    else:
        k = r * .38
        d.line([(x - k, y - k), (x + k, y + k)], fill="white", width=8)
        d.line([(x - k, y + k), (x + k, y - k)], fill="white", width=8)


def frame(card):
    """Rounded card with border + soft shadow on a full transparent frame."""
    mask = Image.new("L", (CW, CH), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, CW - 1, CH - 1], R, fill=255)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([CX0, CY0 + 6, CX0 + CW, CY0 + CH + 6], R, fill=(0, 0, 0, 90))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    c = card.convert("RGBA"); c.putalpha(mask)
    out.alpha_composite(c, (CX0, CY0))
    ImageDraw.Draw(out).rounded_rectangle([CX0, CY0, CX0 + CW - 1, CY0 + CH - 1], R, outline=(255, 255, 255, 200), width=3)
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
        c.paste(fit(p, hw - 6, CH, m, f), (i * (hw + 6), 0))
    ImageDraw.Draw(c).rectangle([hw - 3, 0, hw + 3, CH], fill=(230, 232, 236))
    tag(c, la, "bl", 30, bg=(GREEN + (235,)) if oka else (RED + (235,)))
    tag(c, lb, "br", 30, bg=(GREEN + (235,)) if okb else (RED + (235,)))
    mark(c, 46, 46, oka); mark(c, CW - 46, 46, okb)
    return frame(c)


def trio(paths, labels, title=None, modes=None):
    c = Image.new("RGBA", (CW, CH), "white")
    n = len(paths); w = (CW - (n - 1) * 6) // n
    top = 64 if title else 0
    for i, p in enumerate(paths):
        c.paste(fit(p, w, CH - top - 54, (modes or ["contain"] * n)[i]), (i * (w + 6), top))
    d = ImageDraw.Draw(c)
    if title:
        f = font(XBOLD, 38); b = d.textbbox((0, 0), title, font=f)
        d.rectangle([0, 0, CW, top], fill=BLUE)
        d.text(((CW - (b[2] - b[0])) // 2 - b[0], (top - (b[3] - b[1])) // 2 - b[1]), title, font=f, fill="white")
    f = font(BOLD, 30)
    for i, t in enumerate(labels):
        b = d.textbbox((0, 0), t, font=f)
        d.text((i * (w + 6) + (w - (b[2] - b[0])) // 2 - b[0], CH - 44 - b[1]), t, font=f, fill=INK)
    return frame(c)


def label(rows, head="Nutrition (per bar)", foot=None):
    """rows: (name, value, highlight, indent)."""
    c = Image.new("RGBA", (CW, CH), "white")
    d = ImageDraw.Draw(c)
    fh, fr, fs = font(XBOLD, 40), font(SEMI, 40), font(BOLD, 28)
    d.rectangle([24, 22, CW - 24, CH - 22], outline=INK, width=4)
    d.text((44, 38), head, font=fh, fill=INK)
    d.line([(24, 98), (CW - 24, 98)], fill=INK, width=8)
    y = 112
    for name, val, hi, ind in rows:
        if hi:
            d.rectangle([30, y - 4, CW - 30, y + 54], fill=(255, 225, 60))
        d.text((44 + (36 if ind else 0), y + 4), name, font=fh if hi else fr, fill=INK)
        if val:
            b = d.textbbox((0, 0), val, font=fh)
            d.text((CW - 44 - (b[2] - b[0]), y + 4), val, font=fh, fill=INK)
        y += 66
        d.line([(30, y - 8), (CW - 30, y - 8)], fill=(150, 150, 150), width=2)
    if foot:
        b = d.textbbox((0, 0), foot, font=fs)
        d.text(((CW - (b[2] - b[0])) // 2, CH - 70), foot, font=fs, fill=(80, 80, 80))
    return frame(c)


def text(big, small=None, bg=BLUE, fg="white"):
    c = Image.new("RGBA", (CW, CH), bg)
    d = ImageDraw.Draw(c)
    fb, fs = font(XBOLD, 64), font(BOLD, 36)
    lines = big.split("\n")
    hs = [d.textbbox((0, 0), l, font=fb) for l in lines]
    tot = sum(b[3] - b[1] for b in hs) + 18 * (len(lines) - 1) + ((70 + 46 * (len(small) > 30)) if small else 0)
    y = (CH - tot) // 2
    for l, b in zip(lines, hs):
        d.text(((CW - (b[2] - b[0])) // 2 - b[0], y - b[1]), l, font=fb, fill=fg); y += b[3] - b[1] + 18
    if small:
        lines_s, cur = [], ""
        for w_ in small.split():
            t_ = (cur + " " + w_).strip()
            if d.textlength(t_, font=fs) > CW - 80 and cur:
                lines_s.append(cur); cur = w_
            else:
                cur = t_
        lines_s.append(cur)
        for l_ in lines_s:
            b = d.textbbox((0, 0), l_, font=fs)
            d.text(((CW - (b[2] - b[0])) // 2 - b[0], y + 24 - b[1]), l_, font=fs, fill=fg)
            y += 46
    return frame(c)


def build(spec, img_root, out_dir):
    """spec: {name: [kind, args...]} with image paths relative to img_root."""
    os.makedirs(out_dir, exist_ok=True)
    P = lambda p: p if os.path.isabs(p) else os.path.join(img_root, p)
    for name, (kind, kw) in spec.items():
        kw = dict(kw)
        for k in ("path", "a", "b"):
            if k in kw:
                kw[k] = P(kw[k])
        if "paths" in kw:
            kw["paths"] = [P(p) for p in kw["paths"]]
        if "focus" in kw and kind == "photo":
            kw["focus"] = tuple(kw["focus"])
        if "focus" in kw and kind == "split":
            kw["focus"] = tuple(tuple(f) for f in kw["focus"])
        if kind == "label":
            kw["rows"] = [tuple(r) for r in kw["rows"]]
        img = {"photo": photo, "split": split, "trio": trio, "label": label, "text": text}[kind](**kw)
        img.save(os.path.join(out_dir, name + ".png"))

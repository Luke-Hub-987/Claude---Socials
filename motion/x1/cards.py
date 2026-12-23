"""ENGINE ROOM protocol cards and seam pills for Batch 1 (Luke, 21 Dec).
Mode A: a 1080 x 650 'screenshot artifact' card for the top zone (rows kept above y 560).
Mode B: a 980 px wide floating card (93% #111419) on a 1080 x 1920 transparent layer, bottom kept above Luke's head.
Everything is drawn at 2x and downsampled with Lanczos."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont

S = 2
MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf"
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
BG, GRID, BLUE, GREY, CUE, WHITE = "#111419", "#242A35", "#248BF2", "#8A94A6", "#7CC0FF", "#FFFFFF"
EMO = ("❌", "⚠️", "✅")


def f(path, px): return ImageFont.truetype(path, int(px * S))


def split_emoji(t):
    for e in EMO:
        if t.endswith(e): return t[: -len(e)].rstrip(), e
    return t, None


def emoji_img(e, h):
    fe = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), e, font=fe, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


def wrap(d, text, font, width):
    """Greedy wrap, then the narrowest width with the same line count (balanced lines, no orphan word)."""
    lines = _wrap(d, text, font, width)
    if len(lines) < 2: return lines
    lo, hi = width * 0.4, width
    while hi - lo > 2:
        mid = (lo + hi) / 2
        if len(_wrap(d, text, font, mid)) == len(lines): hi = mid
        else: lo = mid
    return _wrap(d, text, font, hi)


def _wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


def grain(im, amt=0.03, seed=5):
    a = np.asarray(im).astype(np.float32)
    n = np.random.default_rng(seed).normal(0, 255 * amt, a.shape[:2])[..., None]
    a[..., :3] = np.clip(a[..., :3] + n, 0, 255)
    return Image.fromarray(a.astype(np.uint8), im.mode)


def rows_block(d, im, rows, x0, x1, y0, y1, label_px, act_px, sep=True):
    """Lay the protocol rows evenly between y0 and y1 (2x coords already applied by caller)."""
    fl, fa = f(BOLD, label_px), f(BOLD, act_px)
    lab_w = min(max(d.textlength(r[0], font=fl) for r in rows) + 8 * S, 0.40 * (x1 - x0))
    ax = x0 + lab_w + 22 * S; aw = x1 - ax
    lh_l, lh_a = round(label_px * 1.18 * S), round(act_px * 1.18 * S)
    blocks = []
    for lab, act in rows:
        act, emo = split_emoji(act)
        ll = wrap(d, lab, fl, lab_w); al = wrap(d, act, fa, aw - (act_px * 1.3 * S if emo else 0))
        blocks.append((ll, al, emo, max(len(ll) * lh_l, len(al) * lh_a)))
    slot = (y1 - y0) / len(rows)
    for i, (ll, al, emo, h) in enumerate(blocks):
        top = y0 + i * slot + (slot - h) / 2
        for j, l in enumerate(ll):
            d.text((x0, top + j * lh_l + (lh_a - lh_l) / 2), l, font=fl, fill=CUE)
        for j, l in enumerate(al):
            d.text((ax, top + j * lh_a), l, font=fa, fill=WHITE)
        if emo:
            last = al[-1]; ex = ax + d.textlength(last, font=fa) + 12 * S
            e = emoji_img(emo, round(act_px * 1.0 * S))
            im.alpha_composite(e, (int(ex), int(top + (len(al) - 1) * lh_a + act_px * 0.12 * S))) if im.mode == "RGBA" else im.paste(e, (int(ex), int(top + (len(al) - 1) * lh_a + act_px * 0.12 * S)), e)
        if sep and i < len(blocks) - 1:
            yy = y0 + (i + 1) * slot
            d.line((x0, yy, x1, yy), fill=GRID, width=S)
    return blocks


def header(d, x0, x1, y0, y1, title, serial):
    fm = f(MONO, 30)
    bb = d.textbbox((0, 0), title, font=fm); cy = (y0 + y1) / 2
    d.text((x0, cy - (bb[1] + bb[3]) / 2), title, font=fm, fill=BLUE)
    bs = d.textbbox((0, 0), serial, font=fm)
    d.text((x1 - (bs[2] - bs[0]) - bs[0], cy - (bs[1] + bs[3]) / 2), serial, font=fm, fill=GREY)
    d.line((x0, y1, x1, y1), fill=BLUE, width=2 * S)


def card_a(spec, out, row_px=None):
    W, H = 1080 * S, 650 * S
    im = Image.new("RGBA", (W, H), BG); d = ImageDraw.Draw(im)
    for x in range(0, W, 36 * S): d.line((x, 0, x, H), fill=GRID, width=S)
    for y in range(0, H, 36 * S): d.line((0, y, W, y), fill=GRID, width=S)
    im = grain(im); d = ImageDraw.Draw(im)
    title, serial, rows = spec
    header(d, 48 * S, 1032 * S, 48 * S, 116 * S, title, serial)
    d.rectangle((48 * S, 134 * S, 1032 * S, 566 * S), fill=BG)      # quiet panel behind the rows so the grid never cuts text
    rows_block(d, im, rows, 48 * S, 1032 * S, 142 * S, 560 * S, row_px or 35, (row_px + 2) if row_px else 37)
    im.convert("RGB").resize((1080, 650), Image.LANCZOS).save(out)


def card_b(spec, out, bottom_max, row_px=None):
    """Transparent 1080 x 1920 layer; card x 50..1030 from y 130, height fitted to the rows, never below bottom_max."""
    W, H = 1080 * S, 1920 * S
    title, serial, rows = spec
    lp, ap = (row_px or 35), ((row_px + 2) if row_px else 37)
    probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    x0, x1 = 50 * S, 1030 * S; pad = 30 * S
    while True:
        fl, fa = f(BOLD, lp), f(BOLD, ap)
        lab_w = min(max(probe.textlength(r[0], font=fl) for r in rows) + 8 * S, 0.40 * (x1 - x0 - 2 * pad))
        aw = (x1 - x0 - 2 * pad) - lab_w - 22 * S
        need = 0
        for lab, act in rows:
            act, emo = split_emoji(act)
            n = max(len(wrap(probe, lab, fl, lab_w)) * round(lp * 1.18 * S), len(wrap(probe, act, fa, aw - (ap * 1.3 * S if emo else 0))) * round(ap * 1.18 * S))
            need += n + 26 * S
        hdr = 92 * S
        h = hdr + need + pad
        if 130 * S + h <= bottom_max * S or lp <= 26: break
        lp -= 1; ap -= 1
    y0 = 130 * S; y1 = y0 + h
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    panel = Image.new("RGBA", (x1 - x0, int(h)), (0, 0, 0, 0)); pd = ImageDraw.Draw(panel)
    pd.rounded_rectangle((0, 0, panel.width - 1, panel.height - 1), 20 * S, fill=(17, 20, 25, 237), outline="#2A3240", width=S)
    panel = grain(panel, 0.02)
    im.alpha_composite(panel, (x0, y0)); d = ImageDraw.Draw(im)
    header(d, x0 + pad, x1 - pad, y0 + 24 * S, y0 + 76 * S, title, serial)
    rows_block(d, im, rows, x0 + pad, x1 - pad, y0 + hdr, y1 - pad + 13 * S, lp, ap)
    im.resize((1080, 1920), Image.LANCZOS).save(out)
    return int(y1 / S), lp, ap


def pill(lines, out, cy=650, size=58, radius=16, lhm=1.15, pad=22):
    """Static 2-line #248BF2 pill, centred on (540, cy); drawn at 2x."""
    fnt = f(BOLD, size)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    ws = [d0.textlength(l, font=fnt) for l in lines]
    lh = round(size * lhm) * S; pw = int(max(ws) + 68 * S); ph = lh * len(lines) + 2 * pad * S
    assert pw <= 1040 * S, (lines, pw / S)
    im = Image.new("RGBA", (1080 * S, 1920 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0 = (1080 * S - pw) // 2; y0 = cy * S - ph // 2
    d.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), radius * S, fill=BLUE)
    for i, (l, w) in enumerate(zip(lines, ws)):
        bb = d.textbbox((0, 0), l, font=fnt)
        d.text(((1080 * S - w) / 2, y0 + pad * S + i * lh + (lh - (bb[3] - bb[1])) / 2 - bb[1]), l, font=fnt, fill="white")
    im.resize((1080, 1920), Image.LANCZOS).save(out)
    return y0 // S, (y0 + ph) // S

"""6 Instagram Story poll backgrounds, 1080 x 1920, art from Are.na (Luke, 15 Dec).
python3 build_polls.py -> 01..06 PNGs + preview_6up.png in this folder.
Style A: art framed in the upper half (y 300-880) on archival paper (#F2EFE9, 2.5% grain) or matte charcoal (#121212).
The native IG poll sticker goes in y 920-1420, so nothing is drawn there. Cobalt context strip at y 210, x 72."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
F = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 36)
CARDS = [
    ("01_TUE_LUKE_Squat_Placement.png", "Settling a debate for tomorrow's post:", "ju54.jpg", "bleed", (0, 0.16, 1, 1), 300),
    ("02_TUE_ERN_90min_Pocket_Fuel.png", "Honest check on training fuel costs:", "fa177.jpg", "bleed", (0, 0, 1, 0.82), 290),
    ("03_THU_LUKE_530pm_Commute_Run.png", "5:30pm desk-to-run reality check:", "di38.jpg", "paper", None),
    ("04_THU_ERN_25min_Pre_Race_Gun.png", "25 mins before the start gun:", "pa147.jpg", "bleed", None, 290),
    ("05_SAT_LUKE_4_Pints_Morning_10K.png", "December nights out vs mileage:", "ju25.jpg", "charcoal", None),
    ("06_SAT_ERN_Batch5_Flavour_Vote.png", "Locking January Batch 5 tester boxes:", "fa157.jpg", "paper", None),
]
ART = (72, 300, W - 72, 890)          # the frame for the art


def grain(im, amt):
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    a += np.random.default_rng(11).normal(0, 255 * amt, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def strip(im, text):
    d = ImageDraw.Draw(im); bb = d.textbbox((0, 0), text, font=F)
    x0, y0 = 72, 210; w = bb[2] - bb[0] + 44; h = 36 * 1.25 + 28
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 4, fill="#248BF2")
    d.text((x0 + 22 - bb[0], y0 + 14 + (36 * 1.25 - (bb[3] - bb[1])) / 2 - bb[1]), text, font=F, fill="white")


def bleed(fname, label, art, y0):
    """Style B: the art at native width across the top, fading into a dark blurred bleed of itself;
    a 35% dark band where the poll sticker goes (y 820-1380)."""
    art = ImageEnhance.Contrast(art).enhance(1.12)
    s = W / art.width
    main = art.resize((W, round(art.height * s)), Image.LANCZOS)
    cs = max(W / art.width, H / art.height)
    bg = art.resize((round(art.width * cs), round(art.height * cs)), Image.LANCZOS)
    bx, by = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((bx, by, bx + W, by + H)).filter(ImageFilter.GaussianBlur(48))
    bg = ImageEnhance.Brightness(bg).enhance(0.42)
    im = bg.copy()
    m = Image.new("L", main.size, 255); md = ImageDraw.Draw(m)
    fade = 260
    for i in range(fade):
        md.line((0, main.height - fade + i, W, main.height - fade + i), fill=int(255 * (1 - i / fade)))
    im.paste(main, (0, y0), m)
    a = np.asarray(im).astype(np.float32)
    ys = np.arange(H)[:, None]
    band = np.clip(1 - np.abs(ys - 1100) / 420, 0, 1) ** 0.8 * 0.35          # smooth, peaks at the poll's centre
    top = np.clip(1 - ys / 330, 0, 1) * 0.25                                  # a little shade under the IG header
    a = a * (1 - np.maximum(band, top))[..., None]
    im = grain(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), 0.02)
    strip(im, label)
    im.save(os.path.join(HERE, fname), optimize=True)
    return im, (0, y0, W, main.height, s)


def card(fname, label, src, style, crop, y0=0):
    if style == "bleed":
        art = Image.open(os.path.join(HERE, "src", src)).convert("RGB")
        if crop: art = art.crop((int(art.width * crop[0]), int(art.height * crop[1]), int(art.width * crop[2]), int(art.height * crop[3])))
        return bleed(fname, label, art, y0)
    bg = "#F2EFE9" if style == "paper" else "#121212"
    im = Image.new("RGB", (W, H), bg)
    if style == "paper": im = grain(im, 0.025)
    art = Image.open(os.path.join(HERE, "src", src)).convert("RGB")
    if crop:
        art = art.crop((int(art.width * crop[0]), int(art.height * crop[1]), int(art.width * crop[2]), int(art.height * crop[3])))
    art = ImageEnhance.Contrast(art).enhance(1.06)
    bw, bh = ART[2] - ART[0], ART[3] - ART[1]
    s = min(bw / art.width, bh / art.height)
    art = art.resize((round(art.width * s), round(art.height * s)), Image.LANCZOS)
    x = (W - art.width) // 2; y = ART[1] + (bh - art.height) // 2
    if style == "paper":                                     # soft shadow and a hairline, like a mounted print
        sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rectangle((x + 6, y + 10, x + art.width + 6, y + art.height + 10), fill=60)
        sh = sh.filter(ImageFilter.GaussianBlur(14)); im = Image.composite(Image.new("RGB", (W, H), "#8a8478"), im, sh)
    im.paste(art, (x, y))
    ImageDraw.Draw(im).rectangle((x - 1, y - 1, x + art.width, y + art.height), outline="#111111" if style == "paper" else "#2a2a2a", width=2)
    strip(im, label)
    im.save(os.path.join(HERE, fname), optimize=True)
    return im, (x, y, art.width, art.height, s)


if __name__ == "__main__":
    outs = []
    for c in CARDS:
        im, info = card(*c); outs.append(im); print(c[0], "art at", info[:4], "scale %.2f" % info[4])
    pv = Image.new("RGB", (3 * 360 + 40, 2 * 640 + 30), "white")
    for i, im in enumerate(outs):
        pv.paste(im.resize((360, 640), Image.LANCZOS), (10 + (i % 3) * 370, 10 + (i // 3) * 650))
    pv.save(os.path.join(HERE, "preview_6up.png"))

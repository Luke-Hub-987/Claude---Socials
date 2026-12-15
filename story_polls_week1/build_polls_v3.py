"""Story poll backgrounds v3 (Luke, 15 Dec): iconic, nostalgic sport moments (his example: Ronnie Coleman's squat),
old Irish running included. Each image full width at the top at native sharpness, fading into a dark blurred bleed of
itself; 35% darker band where the IG poll sticker goes (y 820-1380); cobalt context strip at y 210; light grain."""
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
F = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 36)
# file, strip, source, top y of the image, crop (l, t, r, b as fractions)
CARDS = [
    ("01_TUE_LUKE_Squat_Placement.png", "Settling a debate for tomorrow's post:", "ronnie.jpg", 300, (0, 0, 1, 1)),
    ("02_TUE_ERN_90min_Pocket_Fuel.png", "Honest check on training fuel costs:", "dcm1980_runners.jpg", 290, (0, 0.02, 1, 0.98)),
    ("03_THU_LUKE_530pm_Commute_Run.png", "5:30pm desk-to-run reality check:", "forrest.jpg", 290, (0, 0, 1, 1)),
    ("04_THU_ERN_25min_Pre_Race_Gun.png", "25 mins before the start gun:", "dcm1980_start.jpg", 290, (0, 0, 1, 1)),
    ("05_SAT_LUKE_4_Pints_Morning_10K.png", "December nights out vs mileage:", "italia90_bench.jpg", 200, (0.12, 0.42, 0.88, 0.96)),
    ("06_SAT_ERN_Batch5_Flavour_Vote.png", "Locking January Batch 5 tester boxes:", "wonka.jpg", 300, (0, 0, 1, 1)),
]


def strip(im, text):
    d = ImageDraw.Draw(im); bb = d.textbbox((0, 0), text, font=F)
    x0, y0 = 72, 210; w = bb[2] - bb[0] + 44; h = 36 * 1.25 + 28
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 4, fill="#248BF2")
    d.text((x0 + 22 - bb[0], y0 + 14 + (36 * 1.25 - (bb[3] - bb[1])) / 2 - bb[1]), text, font=F, fill="white")


def card(fname, label, src, y0, crop, seed):
    art = Image.open(os.path.join(HERE, "src4", src)).convert("RGB")
    art = art.crop((int(art.width * crop[0]), int(art.height * crop[1]), int(art.width * crop[2]), int(art.height * crop[3])))
    art = ImageEnhance.Contrast(art).enhance(1.08)
    main = art.resize((W, round(art.height * W / art.width)), Image.LANCZOS)
    cs = max(W / art.width, H / art.height)
    bg = art.resize((round(art.width * cs), round(art.height * cs)), Image.LANCZOS)
    bx, by = (bg.width - W) // 2, (bg.height - H) // 2
    bg = ImageEnhance.Brightness(bg.crop((bx, by, bx + W, by + H)).filter(ImageFilter.GaussianBlur(50))).enhance(0.40)
    im = bg.copy()
    m = Image.new("L", main.size, 255); md = ImageDraw.Draw(m)
    fade = min(300, main.height // 3)
    for i in range(fade):                                     # soft top and bottom edges into the bleed
        a = int(255 * (i / fade) ** 1.2)
        md.line((0, main.height - 1 - i, W, main.height - 1 - i), fill=a)
    tf = 60
    for i in range(tf): md.line((0, i, W, i), fill=min(255, int(255 * i / tf)))
    im.paste(main, (0, y0), m)
    a = np.asarray(im).astype(np.float32)
    ys = np.arange(H)[:, None]
    band = np.clip(1 - np.abs(ys - 1100) / 420, 0, 1) ** 0.8 * 0.35
    top = np.clip(1 - ys / 330, 0, 1) * 0.25
    a = a * (1 - np.maximum(band, top))[..., None]
    a = a + np.random.default_rng(seed).normal(0, 255 * 0.025, a.shape[:2])[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    strip(im, label)
    return im


if __name__ == "__main__":
    mock = "--mock" in sys.argv
    outs = []
    for i, c in enumerate(CARDS):
        im = card(*c, i)
        if mock: ImageDraw.Draw(im).rounded_rectangle((150, 940, 930, 1400), 28, fill="white")
        else: im.save(os.path.join(HERE, c[0]), optimize=True)
        outs.append(im)
    pv = Image.new("RGB", (3 * 360 + 40, 2 * 640 + 30), "white")
    for i, im in enumerate(outs):
        pv.paste(im.resize((360, 640), Image.LANCZOS), (10 + (i % 3) * 370, 10 + (i // 3) * 650))
    pv.save(sys.argv[2] if mock else os.path.join(HERE, "preview_6up.png"))

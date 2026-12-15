"""Story poll backgrounds v2 (Luke, 15 Dec: 'aesthetic, nostalgic, eye catching imagery that makes people instantly feel something').
Real photos (Pexels, free licence), full-bleed 1080 x 1920 with a warm film grade; cobalt context strip at y 210;
a soft 35% dark band where the native poll sticker goes (y 820-1380). python3 build_polls_v2.py [--mock]"""
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
F = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 36)
# file, strip, pexels id, zoom, focus x, focus y (0 top .. 1 bottom of the spare height)
CARDS = [
    ("01_TUE_LUKE_Squat_Placement.png", "Settling a debate for tomorrow's post:", "1552106", 1.0, 0.5, 0.5),
    ("02_TUE_ERN_90min_Pocket_Fuel.png", "Honest check on training fuel costs:", "17594024", 1.0, 0.5, 0.5),
    ("03_THU_LUKE_530pm_Commute_Run.png", "5:30pm desk-to-run reality check:", "11412889", 1.0, 0.5, 0.5),
    ("04_THU_ERN_25min_Pre_Race_Gun.png", "25 mins before the start gun:", "40254423", 1.0, 0.5, 0.5),
    ("05_SAT_LUKE_4_Pints_Morning_10K.png", "December nights out vs mileage:", "29854918", 1.0, 0.5, 0.5),
    ("06_SAT_ERN_Batch5_Flavour_Vote.png", "Locking January Batch 5 tester boxes:", "8805023", 1.0, 0.5, 0.5),
]


def cover(im, zoom, fx, fy):
    s = max(W / im.width, H / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - W) * fx); y = int((im.height - H) * fy)
    return im.crop((x, y, x + W, y + H))


def film(im, seed):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    a = 0.06 + a * 0.90                                   # lifted blacks, softened whites
    a = a ** np.array([0.96, 1.0, 1.08])                  # warm: a touch more red, less blue in the mids
    lum = a.mean(2, keepdims=True)
    a = lum + (a - lum) * 0.88                            # slightly faded colour
    hi = np.clip((lum - 0.72) / 0.28, 0, 1)               # gentle halation on the brightest parts
    glow = np.asarray(Image.fromarray((np.clip(hi[..., 0], 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(18))).astype(np.float32)[..., None] / 255
    a = a + glow * np.array([0.10, 0.04, 0.0])
    yy, xx = np.mgrid[0:H, 0:W]
    v = ((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.75)) ** 2
    a = a * (1 - np.clip(v, 0, 1)[..., None] * 0.35)      # soft vignette
    band = np.clip(1 - np.abs(yy - 1100) / 420, 0, 1) ** 0.8 * 0.35   # poll zone
    top = np.clip(1 - yy / 330, 0, 1) * 0.22
    a = a * (1 - np.maximum(band, top))[..., None]
    rng = np.random.default_rng(seed)
    a = a + rng.normal(0, 0.035, (H, W))[..., None] * (0.6 + 0.4 * (1 - lum))   # film grain, stronger in shadows
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def strip(im, text):
    d = ImageDraw.Draw(im); bb = d.textbbox((0, 0), text, font=F)
    x0, y0 = 72, 210; w = bb[2] - bb[0] + 44; h = 36 * 1.25 + 28
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 4, fill="#248BF2")
    d.text((x0 + 22 - bb[0], y0 + 14 + (36 * 1.25 - (bb[3] - bb[1])) / 2 - bb[1]), text, font=F, fill="white")


if __name__ == "__main__":
    mock = "--mock" in sys.argv
    outs = []
    for i, (fname, label, pid, z, fx, fy) in enumerate(CARDS):
        im = film(cover(Image.open(os.path.join(HERE, "src2", pid + ".jpg")).convert("RGB"), z, fx, fy), i)
        strip(im, label)
        if not mock: im.save(os.path.join(HERE, fname), optimize=True)
        if mock:                                         # where the IG poll sticker will sit, for checking only
            d = ImageDraw.Draw(im); d.rounded_rectangle((150, 940, 930, 1400), 28, fill=(255, 255, 255))
        outs.append(im)
    pv = Image.new("RGB", (3 * 360 + 40, 2 * 640 + 30), "white")
    for i, im in enumerate(outs):
        pv.paste(im.resize((360, 640), Image.LANCZOS), (10 + (i % 3) * 370, 10 + (i // 3) * 650))
    pv.save(os.path.join(HERE if not mock else os.path.dirname(HERE), "preview_6up.png" if not mock else "/tmp/claude-0/-home-user-Claude---Socials/ac67e58a-adb7-5b9a-9ac8-79631aad4498/scratchpad/mock6.png"))

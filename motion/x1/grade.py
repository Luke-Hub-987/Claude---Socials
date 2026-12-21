"""35mm documentary winter grade for the 1080 x 650 cover slot (Batch 1 spec): +18% contrast, -12% saturation,
deep shadows, rolled highlights, 3% mono grain, 70 px dark vignette into the seam. Optional B&W."""
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter


def cover(im, w=1080, h=650, fx=0.5, fy=0.5, crop=None, zoom=1.0):
    im = im.convert("RGB")
    if crop: im = im.crop(tuple(int(c * s) for c, s in zip(crop, (im.width, im.height, im.width, im.height))))
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))


def grade(im, bw=False, seed=21, sharpen=0):
    if sharpen: im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=sharpen, threshold=2))
    im = ImageEnhance.Contrast(im).enhance(1.18)
    im = ImageEnhance.Color(im).enhance(0.0 if bw else 0.88)
    a = np.asarray(im).astype(np.float32) / 255
    a = np.where(a < 0.5, a * (0.90 + 0.20 * a), a)                       # richer shadows
    a = np.where(a > 0.80, 0.80 + (a - 0.80) * 0.70, a)                   # hold the highlights
    if not bw: a = a * np.array([0.965, 1.0, 1.02]) + np.array([0, 0.004, 0.012])   # cool winter cast
    a *= 255
    a += np.random.default_rng(seed).normal(0, 255 * 0.03, a.shape[:2])[..., None]   # 3% mono grain
    g = np.ones(a.shape[0]); g[-70:] = 1 - 0.5 * np.linspace(0, 1, 70) ** 1.3         # 70 px bottom vignette
    a *= g[:, None, None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

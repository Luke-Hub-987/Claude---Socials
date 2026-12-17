"""35mm editorial film grade for the 1080x650 top zone (P291)."""
import numpy as np
from PIL import Image, ImageEnhance
def cover(im, w, h, fx=0.5, fy=0.5, crop=None):
    im = im.convert("RGB")
    if crop: im = im.crop(tuple(int(c * s) for c, s in zip(crop, (im.width, im.height, im.width, im.height))))
    s = max(w / im.width, h / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy); return im.crop((x, y, x + w, y + h))
def film(im, seed=11):
    im = ImageEnhance.Contrast(im).enhance(1.20)
    im = ImageEnhance.Color(im).enhance(0.85)
    a = np.asarray(im).astype(np.float32) / 255
    a = np.where(a < 0.5, a * (0.92 + 0.16 * a), a)                    # deepen the blacks a touch
    a = np.where(a > 0.78, 0.78 + (a - 0.78) * 0.72, a)                # roll the highlights so lights glow, not clip
    a = a * np.array([0.955, 1.0, 0.985]) + np.array([0.0, 0.008, 0.016])   # cool slate-green
    a = a * 255
    a += np.random.default_rng(seed).normal(0, 255 * 0.03, a.shape[:2])[..., None]   # 3% mono grain
    h = a.shape[0]; g = np.ones(h); g[h - 90:] = 1 - 0.55 * np.linspace(0, 1, 90) ** 1.4
    a *= g[:, None, None]                                              # dark bottom 90 px into the pill
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

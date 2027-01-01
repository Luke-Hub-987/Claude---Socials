#!/usr/bin/env python3
"""Story photos with a gap left for Instagram's question box (1 Jan). usage: stories.py <work dir> <out dir>
Words start at y 260 (clear of the account name); the gap is about y 560 to 900; nobody's face is covered."""
import sys, os
import cv2, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from look import *
work, out = sys.argv[1:3]; os.chdir(work); os.makedirs(out, exist_ok=True)


def sky_up(im, top):
    """carry the sky up by top pixels: plain and soft, so there's no join"""
    f = 120; row = cv2.GaussianBlur(np.median(im[:30], axis=0, keepdims=True).astype(np.float32), (0, 0), W / 5); sky = np.repeat(row, top + f, 0) * np.linspace(.72, 1, top + f)[:, None, None]
    sky += np.random.default_rng(1).normal(0, 2.2, sky.shape[:2])[..., None]; m = np.linspace(0, 1, f)[:, None, None]; b = im.astype(np.float32); b[:f] = b[:f] * m + sky[top:] * (1 - m)
    return np.vstack([sky[:top], b]).clip(0, 255).astype(np.uint8)


def save(im, lines, name):
    """the first line is the biggest thing on the screen; what they get sits under it, smaller"""
    im = Image.fromarray(im); y = 215
    for ls, top in ((lines[:1], 84), (lines[1:], 56)):
        t = next(t for fs in range(top, 40, -1) if (t := Image.fromarray(tiktok(ls, fs))).width <= 1060); im.paste(t, ((W - t.width) // 2, y), t); y += t.height - 24
    im.save(f"{out}/{name}.jpg", quality=95); print(name, im.size, "words end", y)



p = np.array(Image.open("px/n/mt1_4.jpg").convert("RGB")); k = p.shape[1] / 1500; p = p[:, int(362 * k):int(1216 * k)]; p = cv2.resize(p, (W, round(p.shape[0] * W / p.shape[1])), interpolation=cv2.INTER_LANCZOS4)
e = sky_up(p, H - p.shape[0]); mk = np.zeros((H, W), np.uint8); cv2.line(mk, (880, 728), (W, 808), 255, 22); e = cv2.inpaint(e, mk, 9, cv2.INPAINT_TELEA)      # the loose end of a wire
save(e, ["Scared of the wall at 32K?", "It can start in the first 10K", "We'll send you your 10K time"], "story-ern-wall")
q = np.array(Image.open("ph/luke57.png").convert("RGB").resize((W, H))).astype(np.float32); g = np.clip(1 - np.arange(H) / 900, 0, 1)[:, None, None]
q = sky_up((q * (1 - .22 * g)).clip(0, 255).astype(np.uint8), 460)[:H]
save(q, ["Scared of the wall at 32K?", "It can start in the first 10K", "I'll send you your 10K time"], "story-luke-wall")
t = np.array(Image.open("px/n/000aab2d.jpg").convert("RGB")); t = t[:, int(.12 * 2560):int(.81 * 2560)]; t = cv2.resize(t, (W, round(t.shape[0] * W / t.shape[1])), interpolation=cv2.INTER_AREA)
save(sky_up(t, H - t.shape[0]), ["Dreading coming last in the runs?", "It could be your lunch", "We'll tell you what to swap"], "story-ern-last-in-the-runs")

# the week of 2 January
def crop(f, x0, x1, top=0, plain=False):
    a = np.array(Image.open(f"px/n/{f}.jpg").convert("RGB")); a = a[int(top * a.shape[0]):, int(x0 * a.shape[1]):int(x1 * a.shape[1])]; a = cv2.resize(a, (W, round(a.shape[0] * W / a.shape[1])), interpolation=cv2.INTER_CUBIC); e = sky_up(a, H - a.shape[0])
    if plain: n = H - a.shape[0]; m = np.clip((n + 200 - np.arange(H)) / 200, 0, 1)[:, None, None]; e = (e * (1 - m) + np.array([38, 44, 58]) * m).astype(np.uint8)      # a crowd has no sky to carry up
    return e
def luke(f, up):
    q = np.array(Image.open(f"ph/{f}.png").convert("RGB").resize((W, H))).astype(np.float32); return sky_up((q * (1 - .22 * g)).clip(0, 255).astype(np.uint8), up)[:H]
save(crop("0025712e", .1, .95), ["Dead legs at 30K last time?", "Your first gel could've been too late", "We'll send you your gel times"], "story-sun-3-ern-gels")
save(luke("luke77", 480), ["Scared you'll have to walk?", "You can walk on purpose and still run 4:30", "I'll send you your times"], "story-sat-2-luke-walk")
save(crop("dg1_2", 0, .95, plain=True), ["Passed by everyone at 35K?", "They could've started slower than you", "We'll send you your first 10K pace"], "story-mon-4-ern-passed")
save(luke("luke36", 300), ["Scared to pick a marathon time?", "Your last half will tell you", "I'll send you one to aim for"], "story-tue-5-luke-half")
save(crop("00253a36", 0, .84), ["Dead after 20 minutes of training?", "It could be the dinner at 6", "We'll tell you what to have instead"], "story-wed-6-ern-team")
save(luke("luke26", 290), ["Missed your time by 2 minutes?", "That's 3 seconds a K", "I'll send you your paces"], "story-thu-7-luke-2-minutes")
w = crop("mt1_4", .52, 1.0); mk = np.zeros((H, W), np.uint8); cv2.line(mk, (440, 505), (W, 748), 255, 26); w = cv2.inpaint(w, mk, 9, cv2.INPAINT_TELEA)
save(w, ["Dropped by the pacer at 30K?", "You don't have to start with them", "We'll send you your own 4 times"], "story-fri-8-ern-pacer")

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


def save(im, lines, name, fs=66):
    im = Image.fromarray(im); t = Image.fromarray(tiktok(lines, fs)); im.paste(t, ((W - t.width) // 2, 245), t); im.save(f"{out}/{name}.jpg", quality=95); print(name, im.size, "words end", 245 + t.height)


p = np.array(Image.open("px/n/mt1_4.jpg").convert("RGB")); k = p.shape[1] / 1500; p = p[:, int(362 * k):int(1216 * k)]; p = cv2.resize(p, (W, round(p.shape[0] * W / p.shape[1])), interpolation=cv2.INTER_LANCZOS4)
e = sky_up(p, H - p.shape[0]); mk = np.zeros((H, W), np.uint8); cv2.line(mk, (880, 728), (W, 808), 255, 22); e = cv2.inpaint(e, mk, 9, cv2.INPAINT_TELEA)      # the loose end of a wire
save(e, ["Running a marathon this year?", "We'll send you what your watch", "should say at every 10K"], "story-ern-what-race", 60)
q = np.array(Image.open("ph/luke57.png").convert("RGB").resize((W, H))).astype(np.float32); g = np.clip(1 - np.arange(H) / 900, 0, 1)[:, None, None]
q = sky_up((q * (1 - .22 * g)).clip(0, 255).astype(np.uint8), 460)[:H]
save(q, ["Doing a marathon this year?", "I'll send you what your watch", "should say at every 10K"], "story-luke-marathon", 60)
t = np.array(Image.open("px/n/00253a36.jpg").convert("RGB")); t = t[:, int(.005 * 2560):int(.685 * 2560)]; t = cv2.resize(t, (W, round(t.shape[0] * W / t.shape[1])), interpolation=cv2.INTER_AREA)
save(sky_up(t, H - t.shape[0]), ["Back training with your team?", "We'll send you what to eat", "and when to eat it"], "story-ern-team-sport", 60)

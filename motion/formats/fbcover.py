#!/usr/bin/env python3
"""Facebook page cover, 1640x924 (1 Jan). usage: fbcover.py <work dir> <out.jpg>
On a phone the top 230 px sit under the clock and buttons and the profile photo covers the middle from about y 550, so there is one line, at y 352 to 545. On a computer it's cropped to about y 160 to 765, so they stay in there too."""
import sys, os
import cv2, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from look import *
out = os.path.abspath(sys.argv[2]); os.chdir(sys.argv[1]); CW, CH = 1640, 924
p = np.array(Image.open("px/n/mt1_4.jpg").convert("RGB")); mk = np.zeros(p.shape[:2], np.uint8); cv2.line(mk, (1135, 0), (1600, 160), 255, 16); p = cv2.inpaint(p, mk, 7, cv2.INPAINT_TELEA)
p = cv2.resize(p, (CW, round(p.shape[0] * CW / p.shape[1])), interpolation=cv2.INTER_CUBIC); up = 235; f = 90; b = p.astype(np.float32)
row = cv2.GaussianBlur(np.median(b[:30], axis=0, keepdims=True), (0, 0), CW / 6); sky = np.repeat(row, up + f, 0); m = np.linspace(0, 1, f)[:, None, None]; b[:f] = b[:f] * m + sky[up:] * (1 - m); im = np.vstack([sky[:up], b])[:CH].clip(0, 255).astype(np.uint8)
im = Image.fromarray(im); y = 352
for ls, fs in ((["Free plan for your marathon"], 104),):
    t = Image.fromarray(tiktok(ls, fs)); im.paste(t, ((CW - t.width) // 2, y), t); y += t.height - 28
im.save(out, quality=95); print("words end", y)

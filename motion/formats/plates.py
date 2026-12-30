#!/usr/bin/env python3
"""Round dishes for the hook, cut with a hand-placed ellipse (isnet eats white rims). usage: plates.py <work dir>
Points are in a 1000-wide view of each photo. Writes ct/dinner.png, ct/pasta.png and, when px/h/cereal.jpg is there, ct/cereal.png."""
import sys, os
import cv2, numpy as np
os.chdir(sys.argv[1]); os.makedirs("ct", exist_ok=True)
D = {"dinner": ("px/n/rc3_0.jpg", (506, 288, 517, 510, 0), None),
     "pasta": ("px/n/rc4_0.jpg", (490, 356, 584, 412, 0), [(453, 76), (470, 69), (489, 74), (494, 92), (418, 232), (388, 222)]),
     "cereal": ("px/h/cereal.jpg", (469.6, 574.5, 817.5, 915.5, 99.87), [(934, 28), (968, 21), (985, 40), (980, 66), (752, 334), (690, 350), (668, 322), (916, 38)])}
for n, (f, (cx, cy, a, b, an), extra) in D.items():
    im = cv2.imread(f)
    if im is None: print("no photo for", n); continue
    h, w = im.shape[:2]; k = w / 1000; q = np.zeros((h * 2, w * 2), np.uint8); cv2.ellipse(q, ((cx * 2 * k, cy * 2 * k), (a * 1.985 * k, b * 1.985 * k), an), 255, -1)
    if extra: cv2.fillPoly(q, [(np.array(extra) * 2 * k).astype(np.int32)], 255, cv2.LINE_AA)
    m = cv2.resize(q, (w, h), interpolation=cv2.INTER_AREA); m = cv2.GaussianBlur(m, (0, 0), 1); ys, xs = np.where(m > 10); r = np.dstack([im, m])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; cv2.imwrite(f"ct/{n}.png", r); print(n, r.shape[1], r.shape[0])

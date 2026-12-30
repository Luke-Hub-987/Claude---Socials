#!/usr/bin/env python3
"""Small cut-outs for the hook (P318), like Oren's and Miranda's. usage: cutout.py <work dir> <photo> <x0,y0,x1,y1 as fractions> <out.png> [round]
isnet finds the edge at full size of the crop; only the biggest piece is kept; 'round' fits a clean ellipse for plates and bowls, 'solid' fills holes. Look at each one: ragged ones don't go in."""
import sys, os
import cv2, numpy as np, onnxruntime as ort
work, src, box, out = sys.argv[1:5]; os.chdir(work); im = cv2.imread(src); h, w = im.shape[:2]; a, b, c, d = [float(v) for v in box.split(",")]; im = im[int(b * h):int(d * h), int(a * w):int(c * w)]; h, w = im.shape[:2]
o = ort.SessionOptions(); o.intra_op_num_threads = 2; S = ort.InferenceSession("m/isnet.onnx", o); x = (cv2.resize(im, (1024, 1024), interpolation=cv2.INTER_AREA)[..., ::-1].astype(np.float32) / 255 - .5).transpose(2, 0, 1)[None]
m = S.run(None, {S.get_inputs()[0].name: x})[0][0, 0]; m = (m - m.min()) / (m.max() - m.min() + 1e-6); m = cv2.resize(m, (w, h), interpolation=cv2.INTER_CUBIC).clip(0, 1)
n, L, st, _ = cv2.connectedComponentsWithStats((m > .5).astype(np.uint8)); k = 1 + st[1:, 4].argmax(); keep = cv2.dilate((L == k).astype(np.uint8), np.ones((9, 9))); m = m * keep
if "solid" in sys.argv:                                       # fill holes (butter on toast)
    q = np.zeros((h, w), np.uint8); cv2.drawContours(q, cv2.findContours((m > .5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], -1, 1, -1); m = np.maximum(m, cv2.erode(q, np.ones((5, 5))))
if "round" in sys.argv:
    c = max(cv2.findContours((m > .5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea); e = cv2.fitEllipse(cv2.convexHull(c)); q = np.zeros((h * 2, w * 2), np.uint8); cv2.ellipse(q, ((e[0][0] * 2, e[0][1] * 2), (e[1][0] * 1.985, e[1][1] * 1.985), e[2]), 255, -1); m = cv2.resize(q, (w, h), interpolation=cv2.INTER_AREA) / 255.
al = np.clip((m - .12) / .76, 0, 1); ys, xs = np.where(al > .05); r = np.dstack([im, (al * 255).astype(np.uint8)])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; cv2.imwrite(out, r); print(out, r.shape[1], r.shape[0])

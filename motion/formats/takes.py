#!/usr/bin/env python3
"""The talking videos (P314, P317, P318). usage: takes.py <cereal|coffee>-cut or <bread|pasta>-small <work dir> <out.mp4> [--stills t,t,...]

cut:   him big in front of a full-screen photo, cutting to full-screen photos and hand-drawn plans. Never the bare car roof (P321)
small: him in the bottom left over full-screen photos (Oren's green screen)
work dir: t2_<name>/{cut_v.mp4,cut.wav,keep.json,pha.mkv,fgr.mkv} from tighten.py, px/n (press and food photos, PHOTO-LICENCES.md), mt/ and tool/ (live tool screens), mz_*.mp4 (his own running clips), fonts/.
No captions (P291). No stock photos, ever (P318). Every scene is timed to t2_<name>/words.json. Run check_final.py on the result (P309)."""
import sys, os, subprocess, json
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from look import *
name, work, out = sys.argv[1:4]; LOOK = {f"{n}-{m}": n for n in ("cereal", "bread", "coffee", "pasta", "pacer") for m in ("cut", "small")}; stills = [float(x) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 else None
os.chdir(work); cv2.setNumThreads(2)
FPS = 30; T = f"t2_{LOOK[name]}/"          # t2_ = the pauses taken out with tighten.py (P317)
class Clip:
    """his own video as a background, read forward only"""
    def __init__(s, c, a, up=0, z=1.45, cx=.38, cy=.72): s.c, s.a, s.up, s.p, s.last, s.k = c, a, up, None, None, -1; s.w, s.h = int(W / z) // 2 * 2, int(H / z) // 2 * 2; s.x, s.y = int((W - s.w) * cx), int((H - s.h) * cy)      # zoomed in on him, so there is no empty sky
    def at(s, u):
        if not s.p: s.p = subprocess.Popen(["ffmpeg", "-v", "quiet", "-ss", str(s.a), "-i", f"mz_{s.c}.mp4", "-vf", f"crop={s.w}:{s.h}:{s.x}:{s.y},scale={W}:{H}:flags=lanczos,eq=brightness=-0.05:contrast=1.04:saturation=0.82", "-r", "30", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)
        while s.k < int(u * FPS + .01):
            b = s.p.stdout.read(W * H * 3); s.k += 1
            if len(b) == W * H * 3: s.last = mood(np.frombuffer(b, np.uint8).reshape(H, W, 3), True)      # his runs have white skies (P322)
        return np.vstack([s.last[s.up:], s.last[H - s.up:][::-1]]) if s.up else s.last


class E:
    """one element: picture, on and off times, place, how it arrives, in front of Luke or behind"""
    def __init__(s, im, t0, t1, x, y, how="pop", front=False, bob=0): s.im, s.t0, s.t1, s.x, s.y, s.how, s.front, s.bob = im, t0, t1, x, y, how, front, bob
    def draw(s, fr, t):
        if not s.t0 <= t < s.t1: return
        u, v = t - s.t0, s.t1 - t; x, y, k, a = s.x, s.y, 1.0, 1.0
        if s.t0 > 0:
            if s.how == "pop": k = back(u / .3)
            elif s.how == "up": y += (1 - ease(u / .35)) * 420
            elif s.how == "drop": y -= (1 - ease(u / .35)) * (s.y + 400)
            elif s.how == "fall": y += -500 + u * 560; x += 26 * np.sin(u * 4 + s.x)
        if s.bob: y += s.bob * np.sin(t * 2.1 + s.x)
        put(fr, s.im, x, y, k, a)


TAG = box(["Link in our bio"], 50, pad=(30, 16)); END = 99; EL = []; BG = []; MODE = name.split("-")[1]


X = "px/h/"; bowl = lambda n, w: sticker(f"cut/{n}.png", w, 0, 0)
def HOOK(*items, t0=.2, gap=.3, end=3.2):
    """small cut-outs that pop in one at a time round him while he says the hook (P318): file in ct/, width, x, y, tilt"""
    return [E(prop(f"ct/{n}.png", w, a), t0 + gap * i, end, x, y, "pop", bob=5) for i, (n, w, x, y, a) in enumerate(items)]


class Me:
    """him in front of the photo, so the car roof never shows (P321)"""
    def __init__(s, bg): s.bg = bg


if MODE == "cut":                                             # him big in front of a photo, cutting to full-screen photos
    P = lambda p, *a: cover("px/n/" + p + ".jpg", W, H, *a); Q = lambda p, *a: cover(X + p + ".jpg", W, H, *a); w_ = LOOK[name]; DARK = lambda p, k=.5: (cv2.GaussianBlur(p, (0, 0), 9).astype(np.float32) * k).astype(np.uint8)
    B_ = lambda t, a, b, y=250, x=540: E(box(t, 62), a, b, x, y, front=True)
    def BAND(im, y0, y1, k=.55):
        """darker behind the title, soft top and bottom"""
        y = np.arange(H); m = np.clip((y - y0) / 160, 0, 1) * np.clip((y1 - y) / 160, 0, 1); return (im * (1 - k * m)[:, None, None]).astype(np.uint8)
    if w_ == "cereal":
        PL = [("1:00", "Rice or pasta", 0), ("6:00", "Big bowl of cereal", 1), ("9:00", "Dinner", 0)]; NT = P("0023d1df", .52, .5); PCH = P("00252e3f", .47, .5)
        BG = [(0, Me(PCH)), (3.2, Me(NT)), (5.07, P("rc3_0", .5, .5)), (5.93, P("hu1_2", .26, .5)), (7.3, P("00257639", .36, .5)), (9.77, P("00258d1a", .56, .5)), (11.6, Me(Q("cereal", .45, .8, 1.25))), (12.43, Q("cereal", .45, .5)), (13.8, Q("cereal", .5, .55, 1.6)), (14.8, Me(P("0024c213", .23, .3))),
              (16.67, P("00253a36", .44, .5)), (18.3, day(NT, "Training at 7:30", PL, 2)), (20.27, P("0024c214", .65, .5)), (22.27, P("rc3_0", .55, .5, 1.25)), (23.97, Me(P("00256c82", .5, .5))), (27.2, P("rc4_0", .52, .55)), (28.17, day(NT, "Training at 7:30", PL, 7)), (29.57, P("00255e3e", .22, .5)), (31.6, Me(DARK(PCH, .62)))]
        EL += [E(heading("BEFORE GAA AT 7:30", ["Cereal,", "not dinner"], 156), 0, 3.2, 540, 555, front=True), *HOOK(("cereal", 440, 110, 1060, -6), ("dinner", 440, 980, 1050, 5), ("hurler", 275, 175, 190, 0), ("kick", 280, 945, 160, 0)), B_(["Over 40g of carbs"], 14.97, 16.67, 800)]
        ask, sh, top, TW, yy = 31.65, "mt/tr", 34.6, 560, 430
    elif w_ == "coffee":
        BG = [(0, Me(BAND(P("co3_4", .5, .4), 260, 780, .45))), (3.37, Me(P("000cdfc3", .565, 0, 1.28))), (5.3, P("001f40ae", .48, .5)), (7.17, P("0012c5b3", .6, .5)), (9.17, Me(P("00256010", .5, .3, 1.1))), (11.8, P("dg1_8", .2, .32, 1.7)), (13.53, Me(P("0025712e", .54, .5))), (17.0, P("co3_3", .5, .5)), (19.8, P("bg3_0", .5, .5)), (21.73, Me(P("bg3_0", .35, .2, 1.3))),
              (24.03, Clip("1470", 1.9)), (25.37, Me(P("co3_3", .5, .3, 1.15))), (28.5, Me(P("co3_4", .5, .4))), (31.63, Clip("1474", 6.6)), (33.17, P("0020c1d4", .5, .05, 1.27)), (35.5, Me(DARK(P("001f40ae", .5, .5), .9))), (40.2, Me(DARK(P("0020c1d4", .5, .5), .6)))]
        EL += [E(heading("STOP RUNNING 18K", ["on a black", "coffee"], 156), 0, 3.3, 540, 555, front=True), *HOOK(("kneel", 430, 190, 1010, 0), ("sat", 620, 720, 170, 0)), B_(["An hour before"], 21.83, 23.93), B_(["Big glass of orange juice"], 28.6, 31.5), B_(["First gel at 20 minutes"], 31.83, 33.17)]
        ask, sh, top, TW, yy = 35.8, "tool/t", 37.8, 860, 470
    else:                                                       # the 3:45 pacer, times off t2_pacer/words.json
        PC = cover("ph/pacer345.jpg", W, H, .48, .5); SK = P("0025712e", .54, .5)
        def hp(n):
            def f(d):
                d.text((W / 2, 420), "The 3:45 hand plan", font=HF(124), fill=PEN, anchor="mm"); wob(d, [(130, 500), (950, 495)])
                for i, (a, b) in enumerate((("10K sign", "54:00"), ("20K sign", "1:46"), ("30K sign", "2:39"), ("40K sign", "3:32"))): d.text((520, 690 + 210 * i), a, font=HF(104), fill=PEN, anchor="rm"); d.text((590, 690 + 210 * i), b if n > i else "?", font=HF(150), fill=POP if n > i else PEN, anchor="lm")
            return chalk(P("001ec1d2", .5, .5), f)
        BG = [(0, Me(BAND(cover("ph/pacer345.jpg", W, H, .47, 0, 1.0), 560, 1000))), (4.23, P("001ec1d2", .5, .6, 1.1)), (5.8, P("0012c5b3", .6, .5)), (8.25, Me(P("000cdfc3", .565, 0, 1.28))), (11.1, Me(P("0020c1d4", .5, .85, 1.2))), (13.03, Me(P("001f40ae", .48, .5))), (14.2, Me(DARK(P("001f40ae", .5, .5), .9))), (20.05, hp(0)), (21.33, hp(1)), (22.87, hp(2)), (24.33, hp(3)), (25.85, hp(4)),
              (28.4, Me(above(P("001f40ae", .48, .3, 1.0), 300))), (31.0, P("0024492b", .62, .5)), (32.75, Me(SK)), (34.75, cover("ph/pacer345.jpg", W, H, .44, .2, 1.35)), (38.3, Me(P("001ec1d2", .5, .6, 1.1))), (40.95, P("001c1b3a", .5, .5)), (43.15, P("dm2_7", .1, .5)), (44.3, P("dg1_8", .32, .5))]
        EL += [E(heading("WANT A 3:45 MARATHON?", ["Don't run with", "the pacer"], 118), 0, 4.23, 540, 800, front=True), *HOOK(("kneel", 400, 880, 390, 0), t0=.9, end=4.23), B_(["First 10K: 5:20", "on your watch"], 28.55, 31.0, 130), B_(["10K to 40K: 5:13", "on your watch"], 33.0, 34.75, 130)]
        ask, sh, top, TW, yy = 15.5, "tool/t", 17.2, 860, 470; END = 20.05
    for i in range(9): EL.append(E(phone(f"{sh}{i}.png", TW), ask if i == 0 else top + .22 * i, top + .22 * (i + 1) if i < 8 else END, 540, yy, "up" if i == 0 else "cut", True))
    EL.append(E(TAG, ask + 1, END, 540, yy + 350, "pop", True))
elif MODE == "small":                                           # him in the bottom left, photos and drawings above him
    def P(p, cx=.5, cy=.5, z=1.0, d="px/n/", ph=1640, top=0):
        im = cover(d + p + ".jpg", W, ph, cx, cy, z)
        if top: im = above(im, top)
        return ground(im, ph)
    Q = lambda p, *a: P(p, *a, d=X); w_ = LOOK[name]; HIDE = []
    if w_ == "bread":
        MUD = P("000aab2d", .54, .5)
        def third(d):
            d.text((W / 2, 230), "Hard running in a game", font=HF(104), fill=PEN, anchor="mm"); d.text((W / 2, 320), "6 soccer players", font=HF(70), fill=DIM, anchor="mm")
            for x, h, t, c in ((190, 360, "carbs cut", DIM), (520, 480, "2 days of carbs", POP)):
                y = 930; wob(d, [(x, y), (x, y - h), (x + 250, y - h), (x + 250, y)], 8, c); [wob(d, [(x + 14, y - 10 - k), (x + 236, y - 46 - k)], 4, c) for k in range(0, h - 50, 34)]; d.text((x + 125, y - h - 46), t, font=HF(62), fill=c, anchor="mm")
            wob(d, [(130, 932), (840, 932)], 7); [d.text((800, 600 + 74 * i), t, font=HF(78), fill=POP, anchor="lm") for i, t in enumerate(("a third", "more"))]
        def wk(n):
            def f(d):
                d.text((W / 2, 215), "Eat the bread", font=HF(116), fill=PEN, anchor="mm"); wob(d, [(260, 288), (830, 284)])
                for i, (a, b) in enumerate([("Mon", ""), ("Tue", "Train"), ("Wed", ""), ("Thu", "Train"), ("Fri", ""), ("Sat", ""), ("Sun", "Match")]):
                    y = 366 + i * 88; d.text((200, y), a, font=HF(80), fill=PEN if i != 4 else DIM, anchor="lm"); d.text((620, y), b, font=HF(80), fill=POP, anchor="lm") if n > i else None
                    if i < n and i != 4: wob(d, [(440, y + 4), (466, y + 30), (520, y - 32)], 9)
            return chalk(MUD, f)
        BG = [(0, shade(P("00255e3e", 0, .85, 1.22), .35)), (3.37, P("00256c82", .5, .45)), (4.2, P("bd1_0", .5, .5)), (5.07, P("rp2_0", .52, .5)), (5.83, P("0024b152", .6, .5)), (7.5, P("00252e3f", .47, .85, 1.6)), (8.7, P("00257639", .37, .5)), (10.03, P("00258d1a", .52, .5)), (11.75, Clip("1474", 6.6)), (13.37, P("0025712e", .54, .5)), (14.7, P("0023d1df", .52, .5)),
              (16.83, P("00251bc6", .54, 0, 1.75)), (19.47, P("rc4_0", .52, .55)), (21.1, chalk(MUD, third)), (23.7, P("bd2_0", .5, .5, 1.15)), (24.43, P("rp2_0", .52, .5, 1.12)), (25.43, P("0023f70c", .52, .5)), (27.07, wk(0)), (27.6, wk(2)), (28.1, wk(4)), (29.13, wk(7)), (31.4, P("00253a36", .44, .5)), (33.07, P("bd5_0", .55, .5)), (35.73, (cv2.GaussianBlur(P("00252e3f", .5, .5), (0, 0), 14) * .55).astype(np.uint8))]
        EL.append(E(heading("IF YOU PLAY GAA IN JANUARY", ["Don't cut", "the bread"], 156), 0, 3.37, 540, 400)); EL += HOOK(("sliced", 450, 180, 850, -5), ("toast", 270, 915, 1290, 8), end=3.37); ask, sh, top = 35.87, "mt/tr", 38.5; SC = [(f"{sh}{i}.png", ask if i == 0 else top + .22 * i) for i in range(9)]
    else:
        MT = P("0023d1df", .52, .5); PL = [("10:30", "Pasta or bagels", 1), ("Warm-up", "Banana", 0), ("Half-time", "Banana", 0)]; SPAG = P("spag_0", .42, .6)
        BG = [(0, shade(P("00257639", .33, .5, top=590), .6)), (3.27, P("spag_0", .46, .75, 1.35)), (4.97, P("000aab2d", .54, .5)), (6.5, P("be7_0", .83, .5)), (8.1, P("00256c82", .5, .45)), (9.97, P("0024b152", .6, .5)), (11.37, SPAG), (12.67, P("00257639", .37, .5)), (14.17, P("00254e57", .53, .5)), (15.73, P("spag_0", .46, .75, 1.35)), (17.47, P("bg3_0", .5, .5)), (20.1, P("0023f70c", .52, .5)),
              (22.93, day(MT, "Match at 2:00", PL, 3, 500, 420)), (24.9, wedges(MT, 0)), (27.6, wedges(MT, 1)), (29.17, P("0024c213", .23, .5)), (32.0, P("be7_0", .3, .5)), (33.83, (cv2.GaussianBlur(P("00252e3f", .5, .5), (0, 0), 14) * .55).astype(np.uint8))]
        EL += [E(heading("IF YOUR MATCH IS AT 2PM", ["Pasta at 12", "is too late"], 156), 0, 3.27, 540, 420), *HOOK(("pasta", 600, 800, 1340, 0), end=3.27), E(box(["10:30", "Big bowl of pasta"], 62), 3.57, 4.97, 540, 330), E(box(["10:30", "Big bowl of pasta"], 62), 15.87, 17.47, 540, 330), E(box(["Or 2 bagels with jam"], 62), 17.47, 18.83, 540, 330, "cut"), E(box(["And a glass of juice"], 62), 18.83, 20.1, 540, 330, "cut"),
               E(box(["Near the warm-up", "Banana, or a few jellies"], 62), 20.3, 22.93, 540, 880), E(box(["Half-time", "Banana, jellies or a gel"], 62), 29.27, 32, 540, 880)]
        ask = 34.03; SC = [(f"mt/s{i}.png", t) for i, t in enumerate((ask, 36.9, 37.6))] + [(f"mt/md{i}.png", 39 + .2 * i) for i in range(9)]
    for i, (p, t) in enumerate(SC): EL.append(E(phone(p, 640), t, SC[i + 1][1] if i + 1 < len(SC) else 99, 540, 480, "up" if i == 0 else "cut"))
    EL.append(E(TAG, ask + 1, 99, 740, 850, "pop"))

CUTS = np.cumsum([b - a for a, b in json.load(open(T + "keep.json"))]); DY = 110


def frame(n, car, pha=None, fgr=None):
    t = n / FPS
    if BG:
        i = max(k for k, b in enumerate(BG) if b[0] <= t + 1e-3); s, p = BG[i]; u = t - s; me = isinstance(p, Me); p = p.bg if me else p; bg = None if p is None else p.at(u) if isinstance(p, Clip) else push(p, 1 + (.03 if MODE in ("cut", "small") else .014) * u) if p.shape[0] == H else p
    fr = bg.astype(np.float32).copy()
    if MODE == "cut" and me:                                      # him big, bottom of the frame, head just over the middle
        z = 1.5 * (1.0 if int(np.searchsorted(CUTS, t + 1e-3)) % 2 == 0 else 1.05); M = np.float32([[z, 0, 540 - 360 * z], [0, z, 1920 - 1200 * z]]); k = np.clip((np.arange(H) - 900) / 800, 0, 1)[:, None, None]; fr = fr * (1 - .45 * k)
        a = np.clip((cv2.warpAffine(pha, M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32) / 255 - .04) / .92, 0, 1)[..., None]; f = (np.clip(cv2.warpAffine(fgr, M, (W, H), flags=cv2.INTER_CUBIC).astype(np.float32) / 255, 0, 1) ** .88).clip(0, 1) * 255; fr = fr * (1 - a) + f * a
    for e in EL:
        if not e.front: e.draw(fr, t)
    if MODE == "small":                                          # bottom left, over a dark foot
        k = np.clip((np.arange(H) - 1080) / 700, 0, 1)[:, None, None]; fr = fr * (1 - .62 * k)
        sc = 1.2; M = np.float32([[sc, 0, -128], [0, sc, 620]]); a = np.clip((cv2.warpAffine(pha, M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32) / 255 - .04) / .92, 0, 1); f = (np.clip(cv2.warpAffine(fgr, M, (W, H), flags=cv2.INTER_CUBIC).astype(np.float32) / 255, 0, 1) ** .86 * 1.02).clip(0, 1) * 255
        a *= np.clip((735 - np.arange(W)) / 26, 0, 1)[None, :]; fr = fr * (1 - a[..., None]) + f * a[..., None]
    for e in EL:
        if e.front: e.draw(fr, t)
    return fr.clip(0, 255).astype(np.uint8)


def reader(p):
    g = p.endswith("pha.mkv"); pr = subprocess.Popen(["ffmpeg", "-v", "quiet", "-i", p, "-f", "rawvideo", "-pix_fmt", "gray" if g else "rgb24", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8); ch = 1 if g else 3
    while True:
        b = pr.stdout.read(720 * 1280 * ch)
        if len(b) < 720 * 1280 * ch: return
        a = np.frombuffer(b, np.uint8); yield a.reshape(1280, 720) if g else a.reshape(1280, 720, 3)


R_ = [reader(T + "cut_v.mp4")] + [reader(T + "pha.mkv"), reader(T + "fgr.mkv")]
if stills:
    want = {round(t * FPS): t for t in stills}
    for n, fs in enumerate(zip(*R_)):
        if n in want: Image.fromarray(frame(n, *fs)).resize((360, 640), Image.LANCZOS).save(f"{out}_{want[n]:05.2f}.png")
        if n > max(want): break
else:
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", T + "cut.wav", "-map", "0:v", "-map", "1:a", "-af", "volume=-1dB,aresample=192000,alimiter=limit=0.8:attack=4:release=60:level=0:latency=1,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "fast",
        "-crf", "18", "-maxrate", "14M", "-bufsize", "28M", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for n, fs in enumerate(zip(*R_)): enc.stdin.write(frame(n, *fs).tobytes())
    enc.stdin.close(); enc.wait(); print("done", n + 1)

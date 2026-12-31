#!/usr/bin/env python3
"""One-shots (P310, P324): test an idea before filming it. Either Luke out running (his own moving clip) or a player in the middle of the game, never someone standing around.
Big words, never on a face: the title above the head from the first frame; at 1.8 s the answer, on his jacket in the running clips, under the title in the match ones. TikTok's own text style.
usage: oneshots.py <work dir> <out dir> [n ...] [--still]. Silent track: add a sound in the app when posting.
Needs raw/<n>.mov (Luke's iPhone clips, HDR), px/n/<id>.jpg, m/isnet.onnx."""
import sys, os, subprocess
import cv2, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from look import *
work, out = sys.argv[1:3]; still = "--still" in sys.argv; pick = [int(a) for a in sys.argv[3:] if a.isdigit()]; os.chdir(work); cv2.setNumThreads(1); FPS = 30; TY = 190
# n: name, title, answer, shot. Shot = ("run", clip, start, seconds, speed) or ("play", photo, x, zoom, space above)
O = {
 1: ("cereal", ["Cereal, not dinner,", "before GAA at 7:30"], ["1:00 rice or pasta", "6:00 big bowl of cereal", "9:00 dinner"], ("play", "00253a36", .43, 1.0, 800)),
 2: ("bread", ["Don't cut bread in January", "if you play GAA"], ["Bread, spuds or rice", "the day before training", "and the day of it"], ("play", "000aab2d", .5, 1.0, 800, "rain")),
 3: ("pacer-345", ["Want a 3:45 marathon?", "Don't run with the 3:45 pacer"], ["10K 54:00, 20K 1:46", "30K 2:39, 40K 3:32"], ("run", "1469", 1.2, 7.5, 1)),
 4: ("cramp", ["Salt won't fix your", "70-minute calf cramp"], ["Now: stretch it, toes back", "After the warm-up: 30g of carbs", "Half-time: 30g of carbs"], ("play", "00254e57", .55, 1.0, 780)),
 5: ("coffee", ["Stop running 18K", "on a black coffee"], ["An hour before:", "coffee, a bagel and honey", "No time? Big orange juice"], ("run", "1473", 9.2, 7.2, 1)),
 6: ("pasta", ["Pasta at 12 is too late", "for a 2pm match"], ["10:30 pasta, or 2 bagels and jam", "After the warm-up: a banana", "Half-time: another one"], ("play", "hu1_2", .3, 1.0, 850, "crowd")),
 7: ("wall", ["Where the 32K marathon", "wall actually starts"], ["20 minutes in", "That's your first gel", "Then one every 30 minutes"], ("run", "1474", 7.1, 7.4, 1)),
 8: ("430", ["Want a 4:30 marathon?", "Walk every drink station"], ["10K 1:05, 20K 2:08", "30K 3:11, 40K 4:14", "and that's with the walks"], ("run", "1468", 0.4, 5.7, 1)),
 9: ("wait10", ["Want to quit your marathon", "at 30K? Wait 10 minutes"], ["Now: a gel and some water", "Then: just the next lamppost", "10 minutes: now you can decide"], ("run", "1476", 11.2, 6.7, 1)),
 10: ("gels", ["One gel an hour is too few", "for a marathon"], ["Average runner: under 1 an hour", "Aim for: 2 an hour", "Start on your long runs"], ("run", "1475", 7.45, 3.0, .5)),
}

# The offer on screen for the last 3 seconds, under the numbers (31 Dec): in the talking videos it comes after most people have gone
ASK = {3: ["Going for a different time?", "Comment your race and goal"]}


def fit(lines, top):
    """as big as fits"""
    for fs in range(top, 40, -1):
        t = tiktok(lines, fs)
        if t.shape[1] <= 1050: return Image.fromarray(t)


G0 = np.clip(1 - np.arange(H) / (H * .6), 0, 1)[:, None, None]; EDGE = np.hypot((np.arange(W)[None] / W - .5) / .75, (np.arange(H)[:, None] / H - .5) / .75)[..., None]
LIGHT = ((1 - .42 * G0) * (1 - .3 * np.clip(EDGE - .4, 0, 1))).astype(np.float32)      # the whole sky down evenly, so no patches between the branches


def run(c, a, d, sp):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(d), "-i", f"raw/{c}.mov", "-vf", f"setpts=PTS/{sp},fps={FPS},scale={W}:{H}:flags=lanczos,zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=brightness=-0.05:contrast=1.07:saturation=0.86", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while len(b := p.stdout.read(W * H * 3)) == W * H * 3:
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3); yield (f * LIGHT).astype(np.uint8)


def play(ph, cx, z, top, kind="", d=7.5):
    """the player comes at you and the crowd drops back: he's cut out and pushed in faster than the photo behind him"""
    import onnxruntime as ort
    K = 2; hp = K * (H - top); big = cover(f"px/n/{ph}.jpg", K * W, hp, cx, .5, z).astype(np.float32); T = K * top; fe = int(hp * .1)
    far = cv2.GaussianBlur(cv2.resize(big[int(hp * .02):int(hp * .3)][::-1], (K * W, T + fe)), (0, 0), 46) * np.linspace(.5, .92, T + fe)[:, None, None]      # the crowd carried on up, out of focus
    if kind != "crowd": far = np.repeat(cv2.GaussianBlur(np.median(big[:int(hp * .03)], axis=0, keepdims=True), (0, 0), K * W / 4), T + fe, 0) * np.linspace(.6, 1, T + fe)[:, None, None]      # night sky or rain: plain, or the players show up as ghosts
    m = np.clip(np.arange(fe) / fe, 0, 1)[:, None, None]; m = m * m * (3 - 2 * m); big[:fe] = big[:fe] * m + far[T:] * (1 - m); full = np.vstack([far[:T], big]).clip(0, 255).astype(np.uint8)
    x = (cv2.resize(full, (1024, 1024), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 - .5).transpose(2, 0, 1)[None]; o = ort.SessionOptions(); o.intra_op_num_threads = 2; S = ort.InferenceSession("m/isnet.onnx", o)
    m = S.run(None, {S.get_inputs()[0].name: x})[0][0, 0]; m = np.clip(((m - m.min()) / (m.max() - m.min() + 1e-6) - .15) / .7, 0, 1); m = cv2.GaussianBlur(cv2.resize(m, (K * W, K * H), interpolation=cv2.INTER_CUBIC), (0, 0), 2)
    if kind == "rain":
        rs = np.random.default_rng(3); L = []
        for cnt, ln, th, bl in ((900, 26, 2, 1.2), (260, 60, 4, 2.6)):
            q = np.zeros((H, W), np.uint8)
            for x0, y0 in zip(rs.integers(0, W, cnt), rs.integers(0, H, cnt)): cv2.line(q, (int(x0), int(y0)), (int(x0) - ln // 5, int(y0) + ln), int(rs.integers(90, 230)), th)
            L.append(cv2.GaussianBlur(q, (0, 0), bl).astype(np.float32)[..., None] / 255)
    n = int(d * FPS); c = (K * W * .5, K * H * .72)
    for i in range(n):
        t = i / n; e = t * (2 - t) * .6 + t * .4; sway = 5 * np.sin(i / 17), 4 * np.sin(i / 11)
        def w(im, s):
            M = np.float32([[s / K, 0, W / 2 - c[0] * s / K + sway[0]], [0, s / K, H * .72 - c[1] * s / K + sway[1]]]); return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        b = w(full, 1.02 + .03 * e).astype(np.float32); s = 1.02 + .11 * e; a = w(m, s)[..., None]; f = b * (1 - a) + w(full, s) * a
        if kind == "rain": q = np.roll(L[0], i * 46, 0) * .4 + np.roll(L[1], i * 80, 0) * .35; f = f + (235 - f) * np.clip(q, 0, 1)
        yield f.astype(np.uint8)


for n, (name, title, lines, shot) in O.items():
    if pick and n not in pick: continue
    t = fit(title, 82); b = fit(lines, 68); A = Image.new("RGBA", (W, H)); A.alpha_composite(t, ((W - t.width) // 2, TY)); B = A.copy(); y2 = (1192 if n in ASK else 1215) if shot[0] == "run" else TY + t.height + 2; B.alpha_composite(b, ((W - b.width) // 2, y2)); print(n, name, "words end at", y2 + b.height)
    C = B.copy()
    if n in ASK: a = fit(ASK[n], 55); C.alpha_composite(a, ((W - a.width) // 2, y2 + b.height - 8)); print("  offer ends at", y2 + b.height - 8 + a.height)
    A, B, C = [np.array(q).astype(np.float32) for q in (A, B, C)]; words = lambda i: A if i < 54 else B if i < 135 else C; ov = lambda f, q: (f * (1 - q[..., 3:] / 255) + q[..., :3] * q[..., 3:] / 255).astype(np.uint8)
    G = run(*shot[1:]) if shot[0] == "run" else play(*shot[1:])
    if still:
        fr = [ov(f, words(i)) for i, f in enumerate(G) if i in (10, 70, 120, 165)]; cv2.imwrite(f"{out}/s_{n:02d}.png", cv2.resize(np.hstack(fr), None, fx=.33, fy=.33, interpolation=cv2.INTER_AREA)[..., ::-1]); continue
    e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-shortest", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-maxrate", "14M", "-bufsize", "28M",
                          "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", f"{out}/oneshot-{n:02d}-{name}.mp4"], stdin=subprocess.PIPE)
    for i, f in enumerate(G): e.stdin.write(ov(f, words(i)).tobytes())
    e.stdin.close(); assert e.wait() == 0

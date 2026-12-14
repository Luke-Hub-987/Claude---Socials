"""Batch of 9 (Luke, 14 Dec): tight word-level cuts, Diagrams-of-Thought top zone, static #248BF2 pill, captions.
python3 build9.py <vid> <work>     (work holds raw/, txm/, dg/, ph/; config in videos9.json)

Cuts: speech = frames whose energy is >= noise floor + 11 dB AND within 0.15 s of a Whisper word;
every gap >= 0.18 s goes down to 70 ms (35 ms pad each side); 30 ms lead-in, 100 ms tail;
cut points on the 30 fps frame grid so picture and sound stay locked; 15 ms crossfades with no drift.
Layout: top zone 1080 x 650, pill centred on the y 650 seam, Luke 1080 x 1270 from y 650,
1.00x / 1.035x punch-in alternating on the structural beats; captions 2-4 words at y ~1440."""
import json, os, re, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, TOP = 1080, 1920, 30, 650
SR = 48000
F_PILL = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
F_CAP = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
BEATS = re.compile(r"^(because you see|here is|here's|so here's|so here is|so instead|first|second|secondly|third|thirdly|and third|and thirdly|fourth)\b", re.I)


def max_gap(cfg, segs, work):
    """Longest non-speech stretch left in the cut, judged with each clip's own floor + 11 dB threshold."""
    out = []
    for si, part in enumerate(cfg["parts"]):
        pass
    masks = []
    for part in cfg["parts"]:
        x = load_wav(os.path.join(work, "raw", part["src"]), work); hop = SR // 100; n = len(x) // hop
        db = 20 * np.log10(np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-12)
        near = np.zeros(n, bool)
        for a, b, _ in words_of(part["tx"], work): near[max(0, int((a - .15) * 100)): int((b + .15) * 100) + 1] = True
        fl = np.percentile(db[~near] if (~near).sum() > 50 else db, 30); masks.append(db >= fl + 11)
    for si, a, b in segs: out += list(masks[si][int(round(a * 100)): int(round(b * 100))])
    out = np.array(out); i0 = int(np.argmax(out)); i1 = len(out) - int(np.argmax(out[::-1]))
    best = cur = 0
    for i in range(i0, i1):
        cur = cur + 1 if not out[i] else 0; best = max(best, cur)
    return best / 100


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-3000:])
    return r.stdout


def load_wav(src, work):
    p = os.path.join(work, "wav48", os.path.basename(src) + ".wav")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p):
        run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", p])
    with wave.open(p) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768


def words_of(txid, work):
    return [(float(a), float(b), w) for s in json.load(open(os.path.join(work, "txm", txid + ".json"))) for a, b, w in s["w"]]


def speech_runs(x, words, t0, t1):
    """Runs of speech inside [t0, t1]: energy >= floor + 11 dB, near a Whisper word."""
    hop = SR // 100                                     # 10 ms frames
    n = len(x) // hop
    rms = np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    near = np.zeros(n, bool)
    for a, b, _ in words:
        near[max(0, int((a - 0.15) * 100)): min(n, int((b + 0.15) * 100) + 1)] = True
    floor = np.percentile(db[~near] if (~near).sum() > 50 else db, 30)
    thr = floor + 11
    m = (db >= thr) & near
    lo, hi = int(t0 * 100), min(n, int(t1 * 100))
    m[:lo] = False; m[hi:] = False
    runs, i = [], lo
    while i < hi:
        if m[i]:
            j = i
            while j < hi and m[j]: j += 1
            runs.append([i / 100, j / 100]); i = j
        else: i += 1
    merged = []                                        # holes under 0.18 s stay (they are inside speech)
    for a, b in runs:
        if merged and a - merged[-1][1] < 0.18: merged[-1][1] = b
        else: merged.append([a, b])
    merged = [r for r in merged if r[1] - r[0] >= 0.06]   # drop clicks
    return merged, floor, thr


def plan(cfg, work):
    """Segments (src_index, a, b) on the frame grid, in output order."""
    segs, info = [], []
    for si, part in enumerate(cfg["parts"]):
        src = os.path.join(work, "raw", part["src"])
        x = load_wav(src, work)
        ws = [w for w in words_of(part["tx"], work) if part["from"] - 0.05 <= w[0] < part["to"]]
        ws = [w for w in ws if not any(abs(w[0] - d) < 0.12 for d in part.get("drop_at", []))]
        runs, floor, thr = speech_runs(x, ws, part["from"], part["to"])
        for r in part.get("drop_ranges", []):           # retakes and false starts
            runs = [q for q in runs if q[1] <= r[0] or q[0] >= r[1]]
        info.append(dict(src=part["src"], floor=round(float(floor), 1), thr=round(float(thr), 1), runs=len(runs)))
        for k, (a, b) in enumerate(runs):
            pa = 0.03 if (si == 0 and k == 0) else 0.035
            pb = 0.10 if (si == len(cfg["parts"]) - 1 and k == len(runs) - 1) else 0.035
            a = np.floor((a - pa) * FPS) / FPS; b = np.ceil((b + pb) * FPS) / FPS
            if segs and segs[-1][0] == si and a <= segs[-1][2]: segs[-1][2] = max(segs[-1][2], b)
            else: segs.append([si, max(0.0, a), b])
    return segs, info


def build_audio(cfg, segs, work, out_wav):
    xs = [load_wav(os.path.join(work, "raw", p["src"]), work) for p in cfg["parts"]]
    xf = int(0.015 * SR); h = xf // 2
    out = np.zeros(int(sum(b - a for _, a, b in segs) * SR) + SR, np.float32)
    pos = 0
    for k, (si, a, b) in enumerate(segs):
        s0, s1 = int(round(a * SR)) - h, int(round(b * SR)) + h
        x = xs[si]; piece = np.zeros(s1 - s0, np.float32)
        lo, hi = max(0, s0), min(len(x), s1)
        piece[lo - s0: hi - s0] = x[lo:hi]
        ramp = np.linspace(0, 1, xf, dtype=np.float32)
        if k: piece[:xf] *= ramp
        if k < len(segs) - 1: piece[-xf:] *= ramp[::-1]
        st = pos - h
        if st < 0: piece = piece[-st:]; st = 0
        out[st: st + len(piece)] += piece
        pos += int(round((b - a) * SR))
    out = out[:pos]
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    return pos / SR


def out_time_map(segs):
    acc, m = 0.0, []
    for si, a, b in segs:
        m.append((si, a, b, acc)); acc += b - a
    def f(si, t):
        for s, a, b, o in m:
            if s == si and a - 1e-6 <= t <= b + 1e-6: return o + t - a
        return None
    return f


def fix_text(t, fixes):
    for a, b in fixes: t = re.sub(a, b, t)
    return t


def _norm(w):
    return re.sub(r"[^a-z0-9%]", "", w.lower())


def phrase_fix(words, rules):
    """rules: [[spoken phrase, caption text]]; the shortest run of words whose letters match the phrase becomes one word."""
    for src, dst in rules:
        pat = _norm(src)
        out, i = [], 0
        while i < len(words):
            hit = None
            acc = ""
            for j in range(i, min(i + 8, len(words))):
                acc += _norm(words[j][2])
                if acc == pat: hit = j; break
                if not pat.startswith(acc): break
            if hit is not None and pat:
                tail = re.search(r"[.,?!:;]$", words[hit][2].strip())
                out.append([words[i][0], words[hit][1], " " + dst + (tail.group(0) if tail and not re.search(r"[.,?!:;]$", dst) else "")])
                i = hit + 1
            else:
                out.append(words[i]); i += 1
        words = out
    return words


def caption_chunks(cfg, segs, work):
    f = out_time_map(segs)
    words = []
    for si, part in enumerate(cfg["parts"]):
        for a, b, w in words_of(part["tx"], work):
            if not (part["from"] - 0.05 <= a < part["to"]): continue
            if any(r[0] <= a < r[1] for r in part.get("drop_ranges", [])): continue
            if any(abs(a - d) < 0.12 for d in part.get("drop_at", [])): continue
            oa, ob = f(si, a), f(si, b)
            if oa is None:
                oa = f(si, min((s[1] for s in segs if s[0] == si and s[1] >= a), default=a))
            if oa is None: continue
            if ob is None: ob = oa + 0.25
            words.append([oa, ob, w])
    words = phrase_fix(words, cfg.get("phrases", []))
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        end_punct = re.search(r"[.,?!:;]$", w[2].strip())
        nxt_gap = words[i + 1][0] - w[1] if i + 1 < len(words) else 9
        if i + 1 < len(words) and words[i + 1][2][:1] == "-": continue      # keep throw-in, warm-up together
        clen = len("".join(x[2] for x in cur).strip())
        if len(cur) >= 4 or clen >= 24 or (len(cur) >= 2 and (end_punct or nxt_gap > 0.25)) or (end_punct and w[2].strip().endswith((".", "?", "!"))):
            chunks.append(cur); cur = []
    if cur:
        if chunks and len(cur) == 1: chunks[-1] += cur
        else: chunks.append(cur)
    caps = []
    for c in chunks:
        txt = "".join(w[2] if w[2][:1] in " -" else " " + w[2] for w in c).strip()
        txt = re.sub(r"[.,;:]$", "", txt)
        caps.append([c[0][0], c[-1][1], fix_text(txt, cfg.get("fix", []))])
    for i in range(len(caps) - 1):                   # hold each caption until the next one
        caps[i][1] = caps[i + 1][0]
    return caps


def beats(cfg, segs, work):
    f = out_time_map(segs); ts = []
    for si, part in enumerate(cfg["parts"]):
        for s in json.load(open(os.path.join(work, "txm", part["tx"] + ".json"))):
            if part["from"] - 0.05 <= s["s"] < part["to"] and BEATS.match(s["t"].strip()):
                o = f(si, s["w"][0][0]) if s["w"] else None
                if o is None:
                    o = f(si, min((x[1] for x in segs if x[0] == si and x[1] >= s["s"]), default=s["s"]))
                if o is not None and (not ts or o - ts[-1] > 2): ts.append(round(o, 3))
    return ts


def grade(im):
    im = ImageEnhance.Contrast(im.convert("RGB")).enhance(1.18)
    im = ImageEnhance.Color(im).enhance(0.80)
    a = np.asarray(im).astype(np.float32)
    a = np.clip((a - 10) * 255 / 245, 0, 255)               # slight crushed blacks
    a += np.random.default_rng(7).normal(0, 255 * 0.025, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def paper_grain(im):
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    a += np.random.default_rng(3).normal(0, 255 * 0.03, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def cover(path, w, h, focus=(0.5, 0.5)):
    im = Image.open(path).convert("RGB")
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - w) * focus[0]); y = int((im.height - h) * focus[1])
    return im.crop((x, y, x + w, y + h))


def stamp_on(im, text, xy, size=40):
    d = ImageDraw.Draw(im); f = ImageFont.truetype("/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf", size) \
        if os.path.exists("/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf") else ImageFont.truetype(F_CAP, size)
    bb = d.textbbox((0, 0), text, font=f); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x, y = xy; d.rectangle((x, y, x + tw + 32, y + th + 26), fill="#111111")
    d.text((x + 16 - bb[0], y + 13 - bb[1]), text, font=f, fill="white")


def top_zone(cfg, work):
    z = Image.new("RGB", (W, TOP), "#F2EFE9")
    def dg(name, w):
        im = Image.open(os.path.join(work, "dg", name + ".png")).convert("RGB")
        return paper_grain(im.resize((w, TOP), Image.LANCZOS))
    lay = cfg["top"]
    if lay["kind"] == "full":
        z.paste(dg(lay["dg"], W), (0, 0))
    else:
        halves = []
        for side in (lay["left"], lay["right"]):
            if side.startswith("dg:"): halves.append(dg(side[3:], 538))
            else:
                ph = grade(cover(os.path.join(work, "ph", side), 538, TOP, tuple(lay.get("focus", (0.5, 0.5)))))
                if lay.get("stamp"): stamp_on(ph, lay["stamp"], (28, 28))
                halves.append(ph)
        z.paste(halves[0], (0, 0)); z.paste(halves[1], (542, 0))
        ImageDraw.Draw(z).rectangle((538, 0, 541, TOP), fill="#111111")
    return z


def pill(lines, out):
    f = ImageFont.truetype(F_PILL, 58)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    ws = [d0.textlength(l, font=f) for l in lines]
    lh = round(58 * 1.15); tw = max(ws); pw = int(min(tw + 68, 1000)); ph = lh * 2 + 44
    assert tw + 68 <= 1000, (lines, tw)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0 = (W - pw) // 2; y0 = TOP - ph // 2
    d.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), 16, fill="#248BF2")
    for i, (l, w) in enumerate(zip(lines, ws)):
        bb = d.textbbox((0, 0), l, font=f)
        d.text(((W - w) / 2, y0 + 22 + i * lh + (lh - (bb[3] - bb[1])) / 2 - bb[1]), l, font=f, fill="white")
    im.save(out)
    return y0, y0 + ph


def caption_png(text, out):
    S = 2; f = ImageFont.truetype(F_CAP, 62 * S)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    bb = d0.textbbox((0, 0), text, font=f, stroke_width=6 * S)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    if tw > 990 * S:                                 # never wider than the frame: shrink
        f = ImageFont.truetype(F_CAP, int(62 * S * 990 * S / tw)); bb = d0.textbbox((0, 0), text, font=f, stroke_width=6 * S)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
    im = Image.new("RGBA", (tw + 8 * S, th + 8 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((4 * S - bb[0], 4 * S - bb[1]), text, font=f, fill="white", stroke_width=6 * S, stroke_fill="black")
    im = im.resize((im.width // S, im.height // S), Image.LANCZOS); im.save(out)
    return (W - im.width) // 2, 1440 - im.height // 2


def main():
    vid, work = sys.argv[1], sys.argv[2]
    cfg = json.load(open(os.path.join(HERE, "videos9.json")))[vid]
    tmp = os.path.join(work, "tmp_" + vid); os.makedirs(tmp, exist_ok=True)
    out_dir = os.path.join(work, "out"); os.makedirs(out_dir, exist_ok=True)
    segs, info = plan(cfg, work)
    dur = build_audio(cfg, segs, work, f"{tmp}/a_raw.wav")
    caps = caption_chunks(cfg, segs, work)
    bts = []
    for c in caps:
        if BEATS.match(c[2]) and (not bts or c[0] - bts[-1] > 2): bts.append(round(c[0], 3))
    json.dump(dict(segs=segs, caps=caps, beats=bts, info=info), open(f"{tmp}/plan.json", "w"), indent=0)
    if os.environ.get("PLAN_ONLY"): print(round(dur, 2), info); return

    hdr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); hdr.paste(top_zone(cfg, work), (0, 0))
    py0, py1 = pill(cfg["ost"], f"{tmp}/pill.png")
    hdr.alpha_composite(Image.open(f"{tmp}/pill.png")); hdr.save(f"{tmp}/header.png")
    pos = []
    for i, (s, e, t) in enumerate(caps):
        pos.append(caption_png(t, f"{tmp}/c{i:03d}.png"))

    # punch-in: 1.035x from beat 1 to beat 2, 1.00x from beat 2 to 3, ...
    zon = [(bts[i], bts[i + 1] if i + 1 < len(bts) else dur + 1) for i in range(0, len(bts), 2)]
    zexpr = "+".join(f"between(t,{a:.3f},{b - 0.001:.3f})" for a, b in zon) or "0"
    Z = f"(1+0.035*gt({zexpr},0))"
    oy, fy = cfg.get("oy", 640), cfg.get("face_y", 1005)
    inputs, fc, vl = [], [], []
    for si, part in enumerate(cfg["parts"]):
        inputs += ["-i", os.path.join(work, "raw", part["src"])]
        eps = 0.25 / FPS
        sel = "+".join(f"between(t,{a - eps:.5f},{b - eps:.5f})" for s, a, b in segs if s == si)
        flip = ",hflip" if cfg.get("hflip", True) else ""
        fc.append(f"[{si}:v]select='{sel}',setpts=N/({FPS}*TB),fps={FPS},scale=1080:1920:flags=lanczos{flip},setsar=1[v{si}]")
        vl.append(f"[v{si}]")
    n = len(cfg["parts"])
    # concat in segment order (parts are contiguous blocks in output order)
    fc.append(f"{''.join(vl)}concat=n={n}:v=1:a=0[vc]" if n > 1 else "[v0]null[vc]")
    fc.append(f"[vc]scale=w='trunc(1080*{Z}/2)*2':h='trunc(1920*{Z}/2)*2':eval=frame:flags=lanczos,"
              f"crop=1080:{H - TOP}:x='(iw-1080)/2':y='{fy}*iw/1080-{fy - oy}',"
              f"unsharp=3:3:0.25:3:3:0.0[lk]")
    k = n
    inputs += ["-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={dur:.3f}"]; bg = k; k += 1
    inputs += ["-loop", "1", "-framerate", str(FPS), "-i", f"{tmp}/header.png"]; hk = k; k += 1
    fc.append(f"[{bg}:v][lk]overlay=0:{TOP}:shortest=1[b0]")
    fc.append(f"[b0][{hk}:v]overlay=0:0:shortest=1[b1]")
    last = "b1"
    if cfg.get("captions", True):
        for i, (s0, e0, t) in enumerate(caps):
            inputs += ["-loop", "1", "-framerate", str(FPS), "-i", f"{tmp}/c{i:03d}.png"]
            fc.append(f"[{last}][{k}:v]overlay={pos[i][0]}:{pos[i][1]}:shortest=1:enable='gte(t,{s0:.3f})*lt(t,{e0:.3f})'[o{i}]")
            last = f"o{i}"; k += 1
    fc.append(f"[{last}]format=yuv420p,trim=duration={dur:.3f}[vout]")
    inputs += ["-i", f"{tmp}/a_raw.wav"]; ak = k
    # two-pass loudnorm
    st = run(["ffmpeg", "-hide_banner", "-i", f"{tmp}/a_raw.wav", "-af",
              "highpass=f=85,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-14:TP=-1:LRA=9:print_format=json",
              "-f", "null", "-"]) if False else subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", f"{tmp}/a_raw.wav", "-af",
         "highpass=f=85,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-14:TP=-1:LRA=9:print_format=json",
         "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(st[st.rindex("{"): st.rindex("}") + 1])
    af = (f"highpass=f=85,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,"
          f"loudnorm=I=-14:TP=-1:LRA=9:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
    fc.append(f"[{ak}:a]{af}[aout]")
    open(f"{tmp}/fc.txt", "w").write(";\n".join(fc))
    mp4 = os.path.join(out_dir, cfg["out"])
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex_script", f"{tmp}/fc.txt", "-map", "[vout]", "-map", "[aout]",
         "-fps_mode", "cfr", "-r", str(FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-maxrate", "5M", "-bufsize", "10M",
         "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{dur:.3f}", mp4])
    print(json.dumps(dict(out=mp4, dur=round(dur, 2), max_gap=max_gap(cfg, segs, work), segs=len(segs), caps=len(caps), beats=bts, pill=(py0, py1), info=info)))


if __name__ == "__main__":
    main()

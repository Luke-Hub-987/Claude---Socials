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


def clean_words(txid, work):
    """Words from the windowed small.en re-listen (it leaves out fluffs and restarts); falls back to medium.en."""
    p = os.path.join(work, f"rs_{txid}.json")
    if os.path.exists(p):
        return [(float(a), float(b), " " + w) for a, b, w in json.load(open(p))["words"]]
    return words_of(txid, work)


def auto_drops(part, work):
    p = os.path.join(work, f"rs_{part['tx']}.json")
    if not os.path.exists(p) or part.get("no_auto"): return []
    d = json.load(open(p))
    out = [[a, b] for a, b, *_ in d["drops"] if b - a > 0.1 and [round(a, 1), round(b, 1)] not in [[round(x, 1), round(y, 1)] for x, y in part.get("keep_auto", [])]]
    if not part.get("no_fillers"):
        for a, b, w in d["words"]:
            if re.sub(r"[^a-z]", "", w.lower()) in ("um", "uh", "erm", "er", "ah", "hmm", "mm") and b - a > 0.08:
                out.append([a - 0.02, b + 0.02])
    return out


def out_words(cfg, segs, work):
    """Kept words in output time (for the image triggers)."""
    f = out_time_map(segs); res = []
    for si, part in enumerate(cfg["parts"]):
        drops = part.get("drop_ranges", []) + auto_drops(part, work)
        for a, b, w in words_of(part["tx"], work):
            if not (part["from"] - 0.05 <= a < part["to"]) or any(r[0] <= a < r[1] for r in drops): continue
            oa = f(si, a)
            if oa is None: oa = f(si, min((x[1] for x in segs if x[0] == si and x[1] >= a), default=a))
            if oa is not None: res.append((oa, w.strip()))
    return res


def speech_runs(x, words, t0, t1, gap_min=0.18, stretch_rule=True):
    """Runs of speech inside [t0, t1]: energy >= floor + 11 dB, near a Whisper word."""
    hop = SR // 100                                     # 10 ms frames
    n = len(x) // hop
    rms = np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    near = np.zeros(n, bool)
    for a, b, *_ in words:
        if stretch_rule and b - a > 0.9: a = b - 0.45                    # a stretched word hides a stall or a restart before it; the word itself is at the end
        near[max(0, int((a - 0.12) * 100)): min(n, int((b + 0.12) * 100) + 1)] = True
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
        if merged and a - merged[-1][1] < gap_min: merged[-1][1] = b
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
        runs, floor, thr = speech_runs(x, ws, part["from"], part["to"], cfg.get("gap_min", 0.18), cfg.get("stretch_rule", True))
        for r in part.get("drop_ranges", []) + auto_drops(part, work):      # retakes, false starts, fillers
            nr = []
            for q in runs:                               # cut the range out of a run, keep what is either side
                if q[1] <= r[0] or q[0] >= r[1]: nr.append(q); continue
                if q[0] < r[0] and r[0] - q[0] >= 0.06: nr.append([q[0], r[0]])
                if q[1] > r[1] and q[1] - r[1] >= 0.06: nr.append([r[1], q[1]])
            runs = nr
        info.append(dict(src=part["src"], floor=round(float(floor), 1), thr=round(float(thr), 1), runs=len(runs)))
        for k, (a, b) in enumerate(runs):
            pd = cfg.get("pad", 0.035)
            pa = cfg.get("lead", 0.03) if (si == 0 and k == 0) else pd
            pb = cfg.get("tail", 0.10) if (si == len(cfg["parts"]) - 1 and k == len(runs) - 1) else pd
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


STOP = {"a", "an", "the", "of", "to", "on", "in", "your", "my", "and", "from", "for", "with", "at", "by", "our", "night", "up"}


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
        if len(cur) >= cfg.get("cap_words", 4) or clen >= cfg.get("cap_chars", 24) or (len(cur) >= 2 and (end_punct or nxt_gap > 0.25)) or (end_punct and w[2].strip().endswith((".", "?", "!"))):
            chunks.append(cur); cur = []
    if cur:
        if chunks and len(cur) == 1: chunks[-1] += cur
        else: chunks.append(cur)
    if cfg.get("cap_min2"):                          # rebuild: clauses, no 1-word clause, balanced 2-4 word captions
        nwords = lambda ch: len("".join(w[2] if w[2][:1] in " -" else " " + w[2] for w in ch).split())
        clauses, cur = [], []
        for i, w in enumerate(words):
            cur.append(w)
            gap = words[i + 1][0] - w[1] if i + 1 < len(words) else 9
            if i + 1 < len(words) and words[i + 1][2][:1] == "-": continue
            if re.search(r"[.,?!:;]$", w[2].strip()) or gap > 0.25: clauses.append(cur); cur = []
        if cur: clauses.append(cur)
        i = 0
        while i < len(clauses):
            if len(clauses) > 1 and nwords(clauses[i]) == 1:
                ends = re.search(r"[.?!]$", clauses[i][-1][2].strip())
                j = i - 1 if (i and (ends or i + 1 >= len(clauses))) else i + 1
                lo, hi = min(i, j), max(i, j); clauses[lo:hi + 1] = [clauses[lo] + clauses[hi]]; i = lo
            else: i += 1
        chunks = []
        mw = cfg.get("cap_words", 4); mc = cfg.get("cap_chars", 22)
        for cl in clauses:                           # best split of the clause: 2-4 words, short lines, no dangling 'the'
            L = len(cl); best = [0.0] + [1e9] * L; back = [0] * (L + 1)
            for j in range(1, L + 1):
                for i in range(max(0, j - mw), j):
                    piece = cl[i:j]; n = nwords(piece); ch = len("".join(w[2] for w in piece).strip())
                    if n > mw or (n < 2 and L > 1): continue
                    cost = best[i] + 1 + max(0, ch - mc) * 0.5 + (3 if _norm(piece[-1][2]) in STOP and j < L else 0) + (0.3 if n == 2 else 0)
                    if cost < best[j]: best[j], back[j] = cost, i
            if best[L] >= 1e9: chunks.append(cl); continue
            cuts, j = [], L
            while j: cuts.append((back[j], j)); j = back[j]
            chunks += [cl[i:j] for i, j in reversed(cuts)]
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
    if lay["kind"] == "png":                               # a finished, already graded 1080 x 650 panel
        return Image.open(os.path.join(work, "dg", lay["png"])).convert("RGB").resize((W, TOP), Image.LANCZOS)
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


def pill(lines, out, size=58, radius=16, ss=2):
    """Static 2-line pill, drawn at ss x and scaled down for clean anti-aliased text and corners."""
    f = ImageFont.truetype(F_PILL, size * ss)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    ws = [d0.textlength(l, font=f) for l in lines]
    lh = round(size * 1.15) * ss; tw = max(ws); pw = int(min(tw + 68 * ss, 1000 * ss)); ph = lh * 2 + 44 * ss
    assert tw + 68 * ss <= 1000 * ss, (lines, tw)
    im = Image.new("RGBA", (W * ss, H * ss), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0 = (W * ss - pw) // 2; y0 = TOP * ss - ph // 2
    d.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), radius * ss, fill="#248BF2")
    for i, (l, w) in enumerate(zip(lines, ws)):
        bb = d.textbbox((0, 0), l, font=f)
        d.text(((W * ss - w) / 2, y0 + 22 * ss + i * lh + (lh - (bb[3] - bb[1])) / 2 - bb[1]), l, font=f, fill="white")
    im.resize((W, H), Image.LANCZOS).save(out)
    return y0 // ss, (y0 + ph) // ss


def caption_png(text, out, size=62, cy=1440, shadow=False):
    S = 2; f = ImageFont.truetype(F_CAP, size * S)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    bb = d0.textbbox((0, 0), text, font=f, stroke_width=6 * S)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    if tw > 990 * S:                                 # never wider than the frame: shrink
        f = ImageFont.truetype(F_CAP, int(size * S * 990 * S / tw)); bb = d0.textbbox((0, 0), text, font=f, stroke_width=6 * S)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
    m = 20 * S if shadow else 4 * S
    im = Image.new("RGBA", (tw + 2 * m, th + 2 * m), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if shadow:                                       # soft drop shadow, 4 px down, 10 px blur
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((m - bb[0], m + 4 * S - bb[1]), text, font=f, fill=(0, 0, 0, 150), stroke_width=6 * S, stroke_fill=(0, 0, 0, 150))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5 * S))); d = ImageDraw.Draw(im)
    d.text((m - bb[0], m - bb[1]), text, font=f, fill="white", stroke_width=6 * S, stroke_fill="#111111")
    im = im.resize((im.width // S, im.height // S), Image.LANCZOS); im.save(out)
    return (W - im.width) // 2, cy - im.height // 2


LIBS = {"pa": "pained-expressions", "fa": "false-planets", "ju": "justesses", "di": "diagrams-of-thought"}


def lib_entry(key, work):
    ch = LIBS[key[:2]]; d = os.path.join(work, "lib", ch)
    items = [e for e in json.load(open(os.path.join(d, "index.json"))) if os.path.exists(os.path.join(d, f"{e['id']}.jpg"))]
    return ch, items[int(key[2:])]


def still(key, work, out, focus=(0.5, 0.5)):
    if key.startswith("old:") or key.startswith("pxn:"):          # real sport photos (Luke, 14 Dec)
        if key.startswith("old:"):
            p = open(os.path.join(work, "allimgs.txt")).read().split("\n")[int(key[4:])]
            p = p if os.path.isabs(p) else os.path.join(os.path.dirname(work), p)
        else:
            p = os.path.join(work, "pxn", key[4:] + ".jpg")
        grade(cover(p, 2160, 1300, focus)).save(out)
        return
    ch, e = lib_entry(key, work)
    p = os.path.join(work, "libL", f"{e['id']}.jpg"); os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p):
        import urllib.request
        for u in (e["large"], e["orig"]):
            try:
                open(p, "wb").write(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "EngineRoomVideoBot/1.0"}), timeout=40).read()); break
            except Exception: continue
    cover(p, 2160, 1300, focus).save(out)


def shot_times(cfg, words, dur):
    """cfg['shots'] = [[trigger phrase, image key, (focus)], ...]; each image starts when its phrase is said."""
    toks = [re.sub(r"[^a-z0-9]", "", w.lower()) for _, w in words]
    res, pos = [], 0
    for i, sh in enumerate(cfg["shots"]):
        trig, key = sh[0], sh[1]
        t = 0.0
        if i:
            pat = [re.sub(r"[^a-z0-9]", "", x.lower()) for x in trig.split()]
            hit = None
            for j in range(pos, len(toks) - len(pat) + 1):
                if toks[j:j + len(pat)] == pat: hit = j; break
            if hit is None:
                print("WARN trigger not found:", trig, file=sys.stderr); continue
            t = max(0.0, words[hit][0] - 0.08); pos = hit + 1
        res.append(dict(start=round(t, 3), key=key, focus=sh[2] if len(sh) > 2 else (0.5, 0.5), trig=trig))
    for _ in range(2):
        for i in range(len(res)):
            res[i]["end"] = res[i + 1]["start"] if i + 1 < len(res) else dur
        res = [r for r in res if r["end"] - r["start"] > 0.3]
    res[0]["start"] = 0.0
    return res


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
    if os.environ.get("PLAN_ONLY"):
        sh = [] if cfg["top"].get("static") else shot_times(cfg, out_words(cfg, segs, work), dur)
        print(round(dur, 2), len(sh), "shots", [round(x["end"] - x["start"], 1) for x in sh]); return

    hdr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    py0, py1 = pill(cfg["ost"], f"{tmp}/pill.png", cfg.get("pill_size", 58), cfg.get("pill_radius", 16))
    hdr.alpha_composite(Image.open(f"{tmp}/pill.png")); hdr.save(f"{tmp}/header.png")
    static = cfg["top"].get("static")
    if static:                                          # one drawn panel for the whole video
        shots = [dict(start=0, end=dur)]
        top_zone(cfg, work).save(f"{tmp}/s00.png")
    else:
        shots = shot_times(cfg, out_words(cfg, segs, work), dur)
        for i, sh in enumerate(shots):
            still(sh["key"], work, f"{tmp}/s{i:02d}.png", sh.get("focus", (0.5, 0.5)))
    json.dump(shots, open(f"{tmp}/shots.json", "w"), indent=0)
    pos = []
    if cfg.get("captions", False):
        for i, c in enumerate(caps):
            pos.append(caption_png(c[2], f"{tmp}/c{i:03d}.png", cfg.get("cap_size", 62), cfg.get("cap_y", 1440), cfg.get("cap_shadow", False)))

    # punch-in: 1.035x from beat 1 to beat 2, 1.00x from beat 2 to 3, ...
    zon = [(bts[i], bts[i + 1] if i + 1 < len(bts) else dur + 1) for i in range(0, len(bts), 2)]
    if cfg.get("punch_phrases"):                        # punch in on the named phrases, hold to the end of that sentence
        ow = out_words(cfg, segs, work); nw = [_norm(w) for _, w in ow]; zon = []
        for ph in cfg["punch_phrases"]:
            pw = [_norm(x) for x in ph.split()]
            for i in range(len(ow) - len(pw) + 1):
                if nw[i:i + len(pw)] == pw:
                    t0 = ow[i][0]; t1 = dur + 1
                    for j in range(i + 1, len(ow) - 1):
                        if ow[j][0] - t0 > 1.5 and re.search(r"[.?!]$", ow[j][1]): t1 = ow[j + 1][0] - 0.05; break
                    zon.append((max(0, t0 - 0.05), t1)); break
        zon.sort()
    zexpr = "+".join(f"between(t,{a:.3f},{b - 0.001:.3f})" for a, b in zon) or "0"
    hy = cfg["head_y"]                                  # hair top at 1080 x 1920, before any zoom
    gap = cfg.get("head_gap", 20)
    pb = 739                                            # pill bottom (pill is drawn later; same size for every 2-line OST)
    z0 = max(cfg.get("base_zoom", 1.04), (H - TOP + pb + gap - TOP) / (1920 - hy) + 0.004)   # enough height to lift the head
    Z = f"({z0:.4f}*(1+{cfg.get('punch', 1.035) - 1:.3f}*gt({zexpr},0)))"
    inputs, fc, vl = [], [], []
    for si, part in enumerate(cfg["parts"]):
        inputs += ["-i", os.path.join(work, "raw", part["src"])]
        eps = 0.25 / FPS
        sel = "+".join(f"between(t,{a - eps:.5f},{b - eps:.5f})" for s, a, b in segs if s == si)
        flip = ",hflip" if cfg.get("hflip", True) else ""
        fc.append(f"[{si}:v]select='{sel}',setpts=N/({FPS}*TB),fps={FPS},scale=1080:1920:flags=lanczos{flip},setsar=1[v{si}]")
        vl.append(f"[v{si}]")
    n = len(cfg["parts"])
    fc.append(f"{''.join(vl)}concat=n={n}:v=1:a=0[vc]" if n > 1 else "[v0]null[vc]")
    # head top sits `gap` px under the pill (pill bottom = py1), whatever the zoom
    fc.append(f"[vc]scale=w='trunc(1080*{Z}/2)*2':h='trunc(1920*{Z}/2)*2':eval=frame:flags=lanczos,"
              f"crop=1080:{H - TOP}:x='(iw-1080)/2':y='min({hy}*iw/1080-{py1 + gap - TOP},ih-{H - TOP})',"
              f"unsharp=3:3:{cfg.get('unsharp', 0.25)}:3:3:0.0[lk]")
    k = n
    tl = []
    for i, sh in enumerate(shots):                       # the top zone: one image per beat, slow push-in
        d = sh["end"] - sh["start"]
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{d:.3f}", "-i", f"{tmp}/s{i:02d}.png"]
        pz = 0 if static else 0.07
        fc.append(f"[{k}:v]scale=w='trunc(1080*(1+{pz}*t/{d:.3f})/2)*2':h='trunc(650*(1+{pz}*t/{d:.3f})/2)*2':eval=frame:flags=lanczos,"
                  f"crop=1080:650,setsar=1,fps={FPS},format=yuv420p[t{i}]")
        tl.append(f"[t{i}]"); k += 1
    fc.append(f"{''.join(tl)}concat=n={len(tl)}:v=1:a=0[top]")
    inputs += ["-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={dur:.3f}"]; bg = k; k += 1
    inputs += ["-loop", "1", "-framerate", str(FPS), "-i", f"{tmp}/header.png"]; hk = k; k += 1
    fc.append(f"[{bg}:v][lk]overlay=0:{TOP}:shortest=1[b0]")
    fc.append(f"[b0][top]overlay=0:0:eof_action=repeat[b0t]")
    fc.append(f"[b0t][{hk}:v]overlay=0:0:shortest=1[b1]")
    last = "b1"
    if cfg.get("captions", False):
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
    if cfg.get("final_spec"):                           # Luke's 18 Dec master spec: crf 17, high@4.2, 2 s GOP, stereo 48k
        venc = ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.2", "-crf", "17", "-maxrate", "14M", "-bufsize", "28M",
                "-g", str(2 * FPS), "-keyint_min", str(FPS), "-sc_threshold", "0"]
        aenc = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-use_editlist", "0"]
    else:
        venc = ["-c:v", "libx264", "-preset", "slow", "-crf", "20", "-maxrate", "5M", "-bufsize", "10M"]
        aenc = ["-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart"]
    run(["ffmpeg", "-v", "error", "-y", "-sws_flags", "lanczos", *inputs, "-filter_complex_script", f"{tmp}/fc.txt", "-map", "[vout]", "-map", "[aout]",
         "-fps_mode", "cfr", "-r", str(FPS), *venc,
         "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
         *aenc, "-t", f"{dur:.3f}", mp4])
    print(json.dumps(dict(out=mp4, dur=round(dur, 2), punch=[(round(a, 2), round(b, 2)) for a, b in zon], max_gap=max_gap(cfg, segs, work), segs=len(segs), caps=len(caps), beats=bts, pill=(py0, py1), info=info)))


if __name__ == "__main__":
    main()

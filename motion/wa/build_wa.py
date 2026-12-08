#!/usr/bin/env python3
"""Working Athlete car reels (P278 render rules, 8 Dec).

No top band, no stat cards, no cutaways: Luke's take, cut tight, a blue
sentence-case OST pill for the first 4 s, clean burned-in captions, subtle
punch-ins on the turns, -14 LUFS, no music.

usage: build_wa.py <reel id> <work dir>
  <work dir> holds raw/<src>.mov, the transcript json and <id>.keep.json
  (keep segments from cuts.py, source seconds).
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REELS = json.load(open(os.path.join(HERE, "reels_wa.json")))
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
W, H = 1080, 1920
SAFE_X0, SAFE_X1 = 90, 940          # right 140 px clear of IG action icons
CX = (SAFE_X0 + SAFE_X1) // 2


def rounded(text_lines, font, fg, bg, pad_x, pad_y, radius, gap=8):
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    sizes = [d.textbbox((0, 0), t, font=font) for t in text_lines]
    lh = max(b[3] - b[1] for b in sizes)
    asc = -min(b[1] for b in sizes)
    tw = max(b[2] - b[0] for b in sizes)
    th = lh * len(text_lines) + gap * (len(text_lines) - 1)
    img = Image.new("RGBA", (tw + 2 * pad_x, th + 2 * pad_y), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius, fill=bg)
    for i, (t, b) in enumerate(zip(text_lines, sizes)):
        x = (img.width - (b[2] - b[0])) // 2 - b[0]
        dr.text((x, pad_y + i * (lh + gap) - min(bb[1] for bb in sizes)), t, font=font, fill=fg)
    return img


def place(img, cy):
    """Full-frame transparent PNG with img centred on (CX, cy)."""
    f = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    x = CX - img.width // 2
    assert x >= SAFE_X0 - 10 and x + img.width <= SAFE_X1 + 10, ("outside safe zone", img.width)
    f.paste(img, (x, cy - img.height // 2), img)
    return f


def captions(cfg, words, keep):
    """Words (source time) -> caption chunks (output time), 3 to 6 words."""
    def to_out(t):
        acc = 0.0
        for a, b in keep:
            if t < a:
                return acc
            if t <= b:
                return acc + (t - a)
            acc += b - a
        return acc

    def kept(s, e):
        return any(a - 0.05 <= s and e <= b + 0.15 for a, b in keep) or any(a <= (s + e) / 2 <= b for a, b in keep)

    ws = [list(w) for w in words if kept(w[0], w[1])]
    # glue tokens like ".9", "'clock", "-acting" onto the word before
    toks = []
    for w in ws:
        if toks and w[2].startswith((".", "'", "-")) and not w[2].startswith("..."):
            toks[-1] = [toks[-1][0], w[1], toks[-1][2] + w[2]]
        else:
            toks.append(w)
    low = cfg.get("lower", [])
    FUNC = {"a", "an", "the", "of", "at", "to", "in", "on", "and", "so", "but", "or", "your", "my", "like",
            "which", "are", "is", "be", "with", "for", "out", "what", "that", "if", "it", "you", "by", "not", "just"}
    # phrases: split at punctuation or a cut longer than 0.6 s
    phrases, cur = [], []
    for i, w in enumerate(toks):
        cur.append(w)
        nxt = toks[i + 1] if i + 1 < len(toks) else None
        if nxt is None or w[2].strip()[-1:] in ".,?!" or nxt[0] - w[1] > 0.6:
            phrases.append(cur); cur = []
    def clen(q):
        return len(" ".join(w[2].strip() for w in q))

    def bad_end(w):
        t = w[2].strip().lower().strip(",.")
        return t in FUNC or t[:1].isdigit() or t in [x.lower() for x in cfg.get("noend", [])]

    chunks = []
    for p in phrases:
        n = len(p)
        if n <= 6 and clen(p) <= 30:
            chunks.append(p); continue
        k = -(-n // 5)
        while -(-n // k) > 1 and any(clen(p[round(n * m / k):round(n * (m + 1) / k)]) > 30 for m in range(k)):
            k += 1
        cuts = [round(n * m / k) for m in range(1, k)]
        fixed = []
        for c in cuts:
            best = c
            for d in (0, 1, -1, 2, -2):
                cc = c + d
                lo = fixed[-1] if fixed else 0
                if lo + 2 <= cc <= n - 2 and not bad_end(p[cc - 1]):
                    best = cc; break
            fixed.append(best)
        b = [0] + fixed + [n]
        chunks += [p[b[m]:b[m + 1]] for m in range(len(b) - 1) if b[m + 1] > b[m]]
    out, start_of_sentence = [], True
    for i, c in enumerate(chunks):
        words_ = []
        for w in c:
            t = w[2].strip()
            if t.strip(",.?!") in low and not (start_of_sentence and not words_):
                t = t.lower()
            words_.append(t)
        text = " ".join(words_)
        for a, b in cfg["fix"]:
            text = text.replace(a, b)
        end_punct = text[-1:] in ".?!"
        text = text.rstrip(",.")
        if start_of_sentence:
            text = text[0].upper() + text[1:]
        start_of_sentence = end_punct
        s = to_out(c[0][0])
        e = to_out(c[-1][1]) + 0.25
        if i + 1 < len(chunks):
            e = min(e + 0.4, to_out(chunks[i + 1][0][0]))
        out.append((round(s, 2), round(e, 2), text))
    return out


def main():
    rid, work = sys.argv[1], sys.argv[2]
    cfg = REELS[rid]
    src = os.path.join(work, "raw", cfg["src"])
    keep = json.load(open(os.path.join(work, f"{rid}.keep.json")))
    words = [tuple(w) for seg in json.load(open(os.path.join(work, cfg["tx"]))) for w in seg["w"]]
    out_dir = os.path.join(work, "out"); os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(work, f"tmp{rid}"); os.makedirs(tmp, exist_ok=True)

    # OST pill
    pill = rounded(cfg["ost"], ImageFont.truetype(BOLD, 60), "white", cfg.get("pill", "#0095F6"), 34, 20, 20, gap=10)
    place(pill, cfg["pill_y"]).save(f"{tmp}/pill.png")
    # captions
    caps = captions(cfg, words, keep)
    cf = ImageFont.truetype(BOLD, 52)
    for i, (s, e, t) in enumerate(caps):
        img = rounded([t], cf, "white", (0, 0, 0, 150), 22, 12, 14)
        if img.width > SAFE_X1 - SAFE_X0:
            ws_ = t.split(); h = (len(ws_) + 1) // 2
            img = rounded([" ".join(ws_[:h]), " ".join(ws_[h:])], cf, "white", (0, 0, 0, 150), 22, 12, 14, gap=6)
        place(img, cfg["cap_y"]).save(f"{tmp}/c{i:03d}.png")
    json.dump(caps, open(f"{tmp}/captions.json", "w"), indent=0)

    # video graph
    punch = cfg.get("punch", [])        # source times inside the segments to punch in
    fc, vl, al = [], [], []
    for i, (a, b) in enumerate(keep):
        v = f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos"
        if any(a <= p <= b for p in punch):
            z = cfg.get("punch_zoom", 1.05)
            sw, sh = int(W * z) // 2 * 2, int(H * z) // 2 * 2
            fx, fy = cfg.get("face", [540, 1170])
            v += f",scale={sw}:{sh}:flags=lanczos,crop={W}:{H}:{int(fx * z - fx)}:{int(fy * z - fy)}"
        fc.append(v + f"[v{i}]")
        d = b - a
        fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d - 0.015:.3f}:d=0.015[a{i}]")
        vl.append(f"[v{i}][a{i}]")
    n = len(keep)
    grade = cfg.get("grade", "")
    fc.append("".join(vl) + f"concat=n={n}:v=1:a=1[vc][ac]")
    fc.append(f"[vc]{grade + ',' if grade else ''}unsharp=5:5:0.4,format=yuv420p[vb]")
    inputs = ["-i", src, "-loop", "1", "-t", "4.0", "-i", f"{tmp}/pill.png"]
    fc.append("[1:v]format=rgba,fade=t=out:st=3.75:d=0.25:alpha=1[pl]")
    fc.append("[vb][pl]overlay=0:0:eof_action=pass[v0o]")
    last = "v0o"
    for i, (s, e, t) in enumerate(caps):
        inputs += ["-i", f"{tmp}/c{i:03d}.png"]
        fc.append(f"[{last}][{i + 2}:v]overlay=0:0:enable='between(t,{s},{e})'[o{i}]")
        last = f"o{i}"
    fc.append(f"[ac]highpass=f=80,afftdn=nf=-30,loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
    mp4 = os.path.join(out_dir, f"{rid}-{cfg['slug']}.mp4")
    open(f"{tmp}/graph.txt", "w").write(";\n".join(fc))
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex_script", f"{tmp}/graph.txt",
           "-map", f"[{last}]", "-map", "[aout]", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", mp4]
    subprocess.run(cmd, check=True)
    # cover: 0.5 s with the pill
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(cfg.get("cover_t", 0.5)), "-i", mp4, "-frames:v", "1",
                    os.path.join(out_dir, f"{rid}-{cfg['slug']}-cover.png")], check=True)
    print(mp4, f"{sum(b - a for a, b in keep):.1f}s", len(caps), "captions")


if __name__ == "__main__":
    main()

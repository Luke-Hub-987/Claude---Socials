#!/usr/bin/env python3
"""Working Athlete car reels (P278 render rules, 8 Dec).

v2 (Luke, 8 Dec, P280): the raw selfie video is un-mirrored first (hflip);
3-zone stack (v3): top visual card y 245-550 (clear of the 3:4 grid crop), persistent blue OST pill y 568-695,
Luke's face, captions on the chest just under the chin; no stat lectures;
subtle punch-ins on the turns; -14 LUFS, no music.

usage: build_wa.py <reel id> <work dir>
  <work dir> holds raw/<src>.mov, the transcript json and <id>.keep.json
  (keep segments from cuts.py, source seconds).
"""
import json, os, subprocess, sys
import cards_wa, find
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REELS = json.load(open(os.path.join(HERE, "reels_wa.json")))
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
W, H = 1080, 1920
SAFE_X0, SAFE_X1 = 90, 940          # right 140 px clear of IG action icons
CX = 540                            # card, pill and captions share the card's centre (x 140-940)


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


def panel_mask(w, h, path, r=26):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=232)
    m.save(path)


def panel_chain(w, h, dur, mask_in):
    """Dark navy panel with slow drifting light and fine moving grain (P284)."""
    return (f"color=c=0x0b1220:s={w}x{h}:r=30:d={dur:.2f},format=rgb24,"
            f"geq=r='14+10*sin(2*PI*(X/{w}+T/7))':g='22+12*sin(2*PI*(X/{w}*1.3-T/9)+Y/{h})':b='40+22*sin(2*PI*((X+Y)/{w}+T/6))',"
            f"noise=alls=7:allf=t,format=rgba[pc];{mask_in}scale={w}:{h},format=gray[pm];[pc][pm]alphamerge")


def place(img, cy):
    """Full-frame transparent PNG with img centred on (CX, cy)."""
    f = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    x = CX - img.width // 2
    assert x >= SAFE_X0 - 10 and x + img.width <= SAFE_X1 + 10, ("outside safe zone", img.width)
    f.paste(img, (x, cy - img.height // 2), img)
    return f


def to_out(t, keep):
    acc = 0.0
    for a, b in keep:
        if t < a:
            return acc
        if t <= b:
            return acc + (t - a)
        acc += b - a
    return acc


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
        return any(a - 0.05 <= s and e <= b + 0.15 for a, b in keep) or any(a <= (s + e) / 2 <= b for a, b in keep) or any(min(e, b) - max(s, a) > 0.3 * (e - s) for a, b in keep) or (s < keep[0][0] < e)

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


def fix_words(words, fixes):
    """Replace a run of transcript words (matched loosely) with corrected words, keeping the timing span."""
    import re as _re
    norm = lambda t: _re.sub(r"[^a-z0-9']", "", t.lower())
    words = list(words)
    for old, new in fixes:
        o = [norm(x) for x in old.split()]
        for i in range(len(words) - len(o) + 1):
            if [norm(w[2]) for w in words[i:i + len(o)]] == o:
                s0, e0 = words[i][0], words[i + len(o) - 1][1]
                nw = new.split(); step = (e0 - s0) / len(nw)
                words[i:i + len(o)] = [(s0 + k * step, s0 + (k + 1) * step, " " + w) for k, w in enumerate(nw)]
                break
        else:
            print("wordfix not found:", old)
    return words


def main():
    rid, work = sys.argv[1], sys.argv[2]
    cfg = REELS[rid]
    src = os.path.join(work, "raw", cfg["src"])
    keep = json.load(open(os.path.join(work, f"{rid}.keep.json")))
    words = [tuple(w) for seg in json.load(open(os.path.join(work, cfg["tx"]))) for w in seg["w"]]
    for wd, t0 in cfg.get("dropw", []):  # v5: words the new in-point cuts through ("Then", "So", "happens")
        n0 = len(words)
        words = [w for w in words if not (w[2].strip().strip(",.").lower() == wd.lower() and abs(w[0] - t0) < 0.12)]
        assert len(words) == n0 - 1, ("dropw", wd, t0)
    out_dir = os.path.join(work, "out"); os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(work, f"tmp{rid}"); os.makedirs(tmp, exist_ok=True)

    if "card" in cfg:
        cards_wa.set_geom(**cfg["card"])
    if "sub" in cfg:                    # v4 (9 Dec): blue main pill + charcoal sub-pill 8 px below, y 540-695
        top, bottom = cfg.get("pill_box", [540, 695])
        if cfg.get("pill_v5"):          # v5 (9 Dec): main font +25% (46), pill 780-840 wide; sub font +18% (34)
            fs_ = cfg.get("pill_font", 46)
            mf = ImageFont.truetype(BOLD, fs_)
            tw = max(ImageDraw.Draw(Image.new("RGBA", (9, 9))).textlength(t, font=mf) for t in cfg["ost"])
            padx = max(28, int((cfg.get("pill_w", 800) - tw) // 2))
            main = rounded(cfg["ost"], mf, "white", "#0095F6", padx, 10, 18, gap=4)
            sub = rounded([cfg["sub"]], ImageFont.truetype(BOLD, cfg.get("sub_font", 34)), "white", (17, 24, 39, 235), 22, 8, 14)
            assert main.width <= 840 and main.height + 8 + sub.height <= bottom - top, (main.size, sub.size)
        else:
          for fs_ in range(48, 30, -1):
            main = rounded(cfg["ost"], ImageFont.truetype(BOLD, fs_), "white", "#0095F6", 28, 10, 18, gap=4)
            sub = rounded([cfg["sub"]], ImageFont.truetype(BOLD, round(fs_ * 0.78)), "white", (17, 24, 39, 235), 22, 8, 14)
            if main.width <= 800 and sub.width <= 800 and main.height + 8 + sub.height <= bottom - top:
                break
        f = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        f.paste(main, (CX - main.width // 2, top), main)
        f.paste(sub, (CX - sub.width // 2, top + main.height + 8), sub)
        f.save(f"{tmp}/pill.png")
        print("pills", fs_, main.size, sub.size, "bottom", top + main.height + 8 + sub.height)
    else:
        for fs_ in range(52, 36, -2):       # shrink until the pill fits 800 x 127
            pill = rounded(cfg["ost"], ImageFont.truetype(BOLD, fs_), "white", cfg.get("pill", "#0095F6"), 30, 13, 18, gap=6)
            if pill.width <= 800 and pill.height <= 127:
                break
        assert pill.height <= 127, pill.height
        place(pill, 631).save(f"{tmp}/pill.png")
    words = fix_words(words, cfg.get("wordfix", []))
    # captions: chest zone, just under the chin
    caps = captions(cfg, words, keep)
    cf = ImageFont.truetype(BOLD, 48)
    for i, (s, e, t) in enumerate(caps):
        cbg, crad = ((0, 0, 0, 184), 10) if cfg.get("pill_v5") else ((0, 0, 0, 165), 14)   # v5: rgba(0,0,0,.72), 10 px radius
        img = rounded([t], cf, "white", cbg, 22, 12, crad)
        if img.width > 800:
            ws_ = t.split(); h = (len(ws_) + 1) // 2
            img = rounded([" ".join(ws_[:h]), " ".join(ws_[h:])], cf, "white", cbg, 22, 12, crad, gap=6)
        place(img, cfg["cap_y"]).save(f"{tmp}/c{i:03d}.png")
    json.dump(caps, open(f"{tmp}/captions.json", "w"), indent=0)
    # top cards, synced to spoken anchors
    cards_wa.build(cfg["cards"], os.path.join(work, "img"), f"{tmp}/cards")
    total = sum(b - a for a, b in keep)
    starts = []
    for anchor, name in cfg["beats"]:
        t0 = 0.0 if anchor in (0, "0", "") else to_out(find.find(os.path.join(work, cfg["tx"]), anchor), keep)
        starts.append((round(max(0.0, t0 - 0.1), 2), name))
    beats = [(s0, starts[k + 1][0] if k + 1 < len(starts) else total + 1, n) for k, (s0, n) in enumerate(starts)]
    json.dump(beats, open(f"{tmp}/beats.json", "w"), indent=0)

    # video graph: trim, scale, un-mirror, punch-ins
    punch = cfg.get("punch", [])        # source times inside the segments to punch in
    fx, fy = cfg.get("face", [540, 1100])   # face centre after the flip
    fc, vl = [], []
    for i, (a, b) in enumerate(keep):
        v = f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos,hflip"
        if any(a <= p <= b for p in punch):
            z = cfg.get("punch_zoom", 1.05)
            sw, sh = int(W * z) // 2 * 2, int(H * z) // 2 * 2
            v += f",scale={sw}:{sh}:flags=lanczos,crop={W}:{H}:{int(fx * z - fx)}:{int(fy * z - fy)}"
        fc.append(v + f"[v{i}]")
        d = b - a
        fin = cfg.get("in_fade", 0.012) if i == 0 else 0.012
        fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d={fin},afade=t=out:st={d - 0.015:.3f}:d=0.015[a{i}]")
        vl.append(f"[v{i}][a{i}]")
    n = len(keep)
    fc.append("".join(vl) + f"concat=n={n}:v=1:a=1[vc][ac]")
    dy = cfg.get("dy", 0) // 2 * 2     # even (yuv420 crops round odd rows down, which left 1918-px frames); move the take up or down so the hair sits just under the pill (blurred fill)
    if dy < 0:                          # move up: drop the top rows, mirror the bottom rows into the gap
        k = -dy
        fc.append(f"[vc]split[va][vb0];[va]crop={W}:{H - k}:0:{k}[vtop];[vb0]crop={W}:{k}:0:{H - k},vflip[vref];[vtop][vref]vstack[vd]")
    elif dy > 0:                        # move down: mirror the top rows into the gap
        fc.append(f"[vc]split[va][vb0];[va]crop={W}:{dy}:0:0,vflip[vref];[vb0]crop={W}:{H - dy}:0:0[vbot];[vref][vbot]vstack[vd]")
    else:
        fc.append("[vc]null[vd]")
    grade = cfg.get("grade", "")
    fc.append(f"[vd]{grade + ',' if grade else ''}unsharp=5:5:0.4,format=yuv420p[vb]")
    inputs = ["-i", src, "-loop", "1", "-i", f"{tmp}/pill.png"]
    last, k = "vb", 2
    g = cfg.get("card", {"cw": 800, "ch": 305, "cy0": 245})
    cw, ch, cy0 = g["cw"], g["ch"], g["cy0"]
    cx0 = (W - cw) // 2
    if cfg.get("motion"):               # P284: textured panel behind, card floats, zooms in, snaps back every 5 s
        px, py, pw, ph = cx0 - 40, cy0 - 26, cw + 80, ch + 36
        panel_mask(pw, ph, f"{tmp}/panel_mask.png")
        inputs += ["-loop", "1", "-i", f"{tmp}/panel_mask.png"]
        fc.append(panel_chain(pw, ph, total + 1, f"[{k}:v]") + "[pn]")
        pf = cfg.get("panel_from_beat", 0)   # v5.1: no textured panel behind frame one's photo card
        pen = f":enable='gte(t,{beats[pf][0]})'" if pf else ""
        fc.append(f"[{last}][pn]overlay={px}:{py}:shortest=1{pen}[pbg]")
        last, k = "pbg", k + 1
        bx, by, bw, bh = cx0 - 30, cy0 - 30, cw + 60, ch + 70
        ccy = cy0 + ch // 2 + 5
    for j_, (s0, e0, name) in enumerate(beats):
        if cfg.get("motion"):
            inputs += ["-loop", "1", "-framerate", "30", "-t", f"{min(e0, total + 1):.2f}", "-i", f"{tmp}/cards/{name}.png"]
            z = f"(1+0.035*mod(t-{s0},5)/5)"
            fc.append(f"[{k}:v]crop={bw}:{bh}:{bx}:{by},format=rgba,"
                      f"scale=w='2*trunc({bw}*{z}/2)':h='2*trunc({bh}*{z}/2)':eval=frame,"
                      f"rotate=a='0.006*sin(2*PI*t/3.3)':c=none:ow=rotw(0.02):oh=roth(0.02)[cm{j_}]")
            fc.append(f"[{last}][cm{j_}]overlay=x='(W-w)/2+4*sin(2*PI*t/3.1)':y='{ccy}-h/2+5*sin(2*PI*t/2.3)':eval=frame:eof_action=pass:"
                      f"enable='gte(t,{s0})*lt(t,{e0})'[b{j_}]")
        else:
            inputs += ["-i", f"{tmp}/cards/{name}.png"]
            fc.append(f"[{last}][{k}:v]overlay=0:0:enable='gte(t,{s0})*lt(t,{e0})'[b{j_}]")
        last = f"b{j_}"; k += 1
    fc.append(f"[{last}][1:v]overlay=0:0:shortest=1[pill]")   # pill above the card shadow
    last = "pill"
    for i, (s0, e0, t) in enumerate(caps):
        inputs += ["-i", f"{tmp}/c{i:03d}.png"]
        fc.append(f"[{last}][{k}:v]overlay=0:0:enable='gte(t,{s0})*lt(t,{e0})'[o{i}]")
        last = f"o{i}"; k += 1
    fc.append(f"[ac]highpass=f=80,afftdn=nf=-30,loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
    mp4 = os.path.join(out_dir, cfg.get("out_name", f"{rid}-{cfg['slug']}.mp4"))
    open(f"{tmp}/graph.txt", "w").write(";\n".join(fc))
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex_script", f"{tmp}/graph.txt",
           "-map", f"[{last}]", "-map", "[aout]", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", mp4]
    subprocess.run(cmd, check=True)
    cover = os.path.join(out_dir, cfg.get("cover_name", f"{rid}-{cfg['slug']}-cover.png"))
    if "cover_src_t" in cfg:            # v4: a clean cover from the raw frame: face + first card + pills, no captions
        vf = f"scale={W}:{H}:flags=lanczos,hflip"
        if dy > 0:
            vf += f",split[a][b];[a]crop={W}:{dy}:0:0,vflip[r];[b]crop={W}:{H - dy}:0:0[c];[r][c]vstack"
        elif dy < 0:
            vf += f",split[a][b];[a]crop={W}:{H + dy}:0:{-dy}[t];[b]crop={W}:{-dy}:0:{H + dy},vflip[r];[t][r]vstack"
        ins = ["-ss", str(cfg["cover_src_t"]), "-i", src, "-i", f"{tmp}/cards/{beats[0][2]}.png", "-i", f"{tmp}/pill.png"]
        gr = f"[0:v]{vf}[v];"
        if cfg.get("motion") and not cfg.get("panel_from_beat"):
            ins += ["-i", f"{tmp}/panel_mask.png"]
            gr += panel_chain(pw, ph, 0.2, "[3:v]") + f"[pn];[v][pn]overlay={px}:{py}[v2];[v2][1:v]overlay[x];[x][2:v]overlay"
        else:
            gr += "[v][1:v]overlay[x];[x][2:v]overlay"
        subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", gr, "-frames:v", "1", cover], check=True)
    else:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(cfg.get("cover_t", 0.5)), "-i", mp4, "-frames:v", "1", cover], check=True)
    print(mp4, f"{sum(b - a for a, b in keep):.1f}s", len(caps), "captions")


if __name__ == "__main__":
    main()

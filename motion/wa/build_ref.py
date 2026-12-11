#!/usr/bin/env python3
"""154K/189K reference layout (Luke, 11 Dec): a static header from 0:00 to the end.

usage: build_ref.py <reel id> <work dir>

Header: two photos side by side (500 x 390, y 195-585) or one (780 x 410, y 190-600),
then one blue #248BF2 box, 2 lines of white Inter SemiBold, y 610-795. No cards, no
sub-pills, no motion. Speaker below (hflipped selfie take, shifted so the head sits
just under the box). Jump-cuts only (cuts.py, pauses > 0.35 s). Small captions over
the shoulder: 37 px white bold, 2.5 px black outline, no box, x 500-1015, y 1230-1395.
One ffmpeg pass from the 4K source: lanczos, light unsharp, bt709 tags, CRF 16.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_wa import captions, fix_words

W, H = 1080, 1920
SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
REELS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reels_ref.json")))


def cover(path, w, h, focus=(0.5, 0.5)):
    im = Image.open(path).convert("RGB")
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - w) * focus[0]); y = int((im.height - h) * focus[1])
    return im.crop((x, y, x + w, y + h))


def rounded_paste(base, im, xy, r):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], r, fill=255)
    base.paste(im, xy, m)


def header(cfg, img_dir, out):
    f = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ph = cfg["photos"]
    if len(ph) == 2:                                   # 2-photo split: 500 x 390 each, 6 px gap
        gap = 6; x0 = (W - (1000 + gap)) // 2
        for i, p in enumerate(ph):
            rounded_paste(f, cover(os.path.join(img_dir, p["path"]), 500, 390, p.get("focus", (0.5, 0.5))), (x0 + i * (500 + gap), 195), 14)
    else:                                              # single photo: 780 x 410
        p = ph[0]
        rounded_paste(f, cover(os.path.join(img_dir, p["path"]), 780, 410, p.get("focus", (0.5, 0.5))), ((W - 780) // 2, 190), 16)
    font = ImageFont.truetype(SEMI, cfg.get("font", 58))
    d = ImageDraw.Draw(f)
    bb = [d.textbbox((0, 0), t, font=font) for t in cfg["title"]]
    tw = max(b[2] - b[0] for b in bb); lh = 70
    bw = min(880, tw + 72); bh = 795 - 610
    bx = (W - bw) // 2
    assert tw + 72 <= 880, ("title too wide", tw)
    d.rounded_rectangle([bx, 610, bx + bw, 610 + bh], 20, fill="#248BF2")
    y = 610 + (bh - 2 * lh) // 2
    for t, b in zip(cfg["title"], bb):
        d.text((W // 2, y + lh // 2), t, font=font, fill="white", anchor="mm")
        y += lh
    f.save(out)


def caption_png(text, out, cfg):
    """37 px white bold, 2.5 px black outline (drawn at 2x, so 74 px / 5 px), no box; right-aligned at x 1015."""
    s = 2; font = ImageFont.truetype(BOLD, 37 * s); stroke = 5
    maxw = (cfg.get("cap_w", 470)) * s
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    lines, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) > maxw and cur:
            lines.append(cur); cur = w_
        else:
            cur = t
    lines.append(cur)
    lh = 46 * s
    big = Image.new("RGBA", (W * s, H * s), (0, 0, 0, 0))
    bd = ImageDraw.Draw(big)
    cy = cfg.get("cap_cy", 1312) * s
    y0 = cy - lh * len(lines) // 2
    right = 1015 * s; left = 500 * s
    for i, l in enumerate(lines):
        tw = d.textlength(l, font=font)
        x = max(left, right - tw) if cfg.get("cap_align", "right") == "right" else left + (right - left - tw) / 2
        bd.text((x, y0 + i * lh), l, font=font, fill="white", stroke_width=stroke, stroke_fill="black")
    small = big.resize((W, H), Image.LANCZOS)
    bx = small.getbbox(); small.crop(bx).save(out)       # cropped: overlaid at its own x, y
    return len(lines), bx[0], bx[1]


def main():
    rid, work = sys.argv[1], sys.argv[2]
    cfg = REELS[rid]
    src = os.path.join(work, "raw", cfg["src"])
    keep = json.load(open(os.path.join(work, f"{cfg['tx_id']}.keep.json")))
    fps_src = eval(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                                   "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip())
    keep = [[round(a * fps_src) / fps_src, round(b * fps_src) / fps_src] for a, b in keep]   # frame grid: A/V stay in sync
    words = [tuple(w) for seg in json.load(open(os.path.join(work, "txm", f"{cfg['tx_id']}.json"))) for w in seg["w"]]
    for wd, t0 in cfg.get("dropw", []):
        words = [w for w in words if not (w[2].strip().strip(",.").lower() == wd.lower() and abs(w[0] - t0) < 0.12)]
    words = fix_words(words, cfg.get("wordfix", []))
    tmp = os.path.join(work, f"tmp{rid}"); os.makedirs(tmp, exist_ok=True)
    out_dir = os.path.join(work, "out"); os.makedirs(out_dir, exist_ok=True)
    header(cfg, os.path.join(work, "img"), f"{tmp}/header.png")
    caps = captions(cfg, words, keep)
    split = []                                         # a caption that wraps past 3 lines splits in two, time shared by words
    for s_, e_, t_ in caps:
        if caption_png(t_, f"{tmp}/probe.png", cfg)[0] > 3:
            w_ = t_.split(); h_ = len(w_) // 2; m_ = s_ + (e_ - s_) * h_ / len(w_)
            split += [(s_, m_, " ".join(w_[:h_])), (m_, e_, " ".join(w_[h_:]))]
        else: split.append((s_, e_, t_))
    caps = split
    nlines, pos = [], []
    for i, (s, e, t) in enumerate(caps):
        n_, x_, y_ = caption_png(t, f"{tmp}/c{i:03d}.png", cfg)
        nlines.append(n_); pos.append((x_, y_))
    json.dump(caps, open(f"{tmp}/captions.json", "w"), indent=0)
    assert max(nlines) <= 3, nlines
    if not cfg.get("captions", True): caps = []      # Luke 11 Dec: no burned-in captions (P287)

    dy = cfg.get("dy", 0) // 2 * 2
    # video: one select over the kept ranges (no per-segment branches, so no buffered 4K frames);
    # audio: per-segment atrim with 12/15 ms fades at every join, then concat
    eps = 0.25 / fps_src
    sel = "+".join(f"between(t,{a - eps:.5f},{b - eps:.5f})" for a, b in keep)
    fc = [f"[0:v]select='{sel}',setpts=N/({fps_src}*TB),scale={W}:{H}:flags=lanczos,hflip[vc]"]
    al = []
    for i, (a, b) in enumerate(keep):
        d_ = b - a
        fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d_ - 0.015:.3f}:d=0.015[a{i}]")
        al.append(f"[a{i}]")
    fc.append("".join(al) + f"concat=n={len(keep)}:v=0:a=1[ac]")
    if dy > 0:      # move the take down; the gap at the top is a mirror of the top rows (car ceiling)
        fc.append(f"[vc]split[va][vb0];[va]crop={W}:{dy}:0:0,vflip[vr];[vb0]crop={W}:{H - dy}:0:0[vbot];[vr][vbot]vstack[vd]")
    else:
        fc.append("[vc]null[vd]")
    fc.append("[vd]fps=30,unsharp=3:3:0.25:3:3:0.0,format=yuv420p[vb]")
    inputs = ["-i", src, "-loop", "1", "-i", f"{tmp}/header.png"]
    fc.append("[vb][1:v]overlay=0:0:shortest=1[h0]")
    last, k = "h0", 2
    for i, (s0, e0, t) in enumerate(caps):
        inputs += ["-i", f"{tmp}/c{i:03d}.png"]
        fc.append(f"[{last}][{k}:v]overlay={pos[i][0]}:{pos[i][1]}:enable='gte(t,{s0})*lt(t,{e0})'[o{i}]")
        last = f"o{i}"; k += 1
    fc.append(f"[{last}]format=yuv420p[vout]")
    fc.append("[ac]highpass=f=80,afftdn=nf=-30,loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
    open(f"{tmp}/graph.txt", "w").write(";\n".join(fc))
    mp4 = os.path.join(out_dir, cfg["out_name"])
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex_script", f"{tmp}/graph.txt",
           "-map", "[vout]", "-map", "[aout]", "-fps_mode", "cfr", "-r", "30",
           "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-maxrate", "18M", "-bufsize", "36M", "-pix_fmt", "yuv420p",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", mp4]
    subprocess.run(cmd, check=True)
    print(mp4, f"{sum(b - a for a, b in keep):.1f}s", len(caps), "captions, max lines", max(nlines))


if __name__ == "__main__":
    main()

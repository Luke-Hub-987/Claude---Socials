"""Batch 2 (clips #11-#17, Luke 23 Dec): the format of the highest-saving hits, cut from the raw .MOV in one FFmpeg pass.
python3 build_x2.py <NN> <work> [--preview]
work: raw/<file>.mov, txm/<id6>.json, insets/inset_<NN>.png (graded photo, 680 x 380 or 460 x 380), cards/ (written here).

Stage 1 (0:00 to t_card): full-bleed Luke, a floating inset photo (y 155..535) and the blue OST pill (y 555..700);
#17 (prop shoot) has no photo, only the pill at y 260.
Stage 2 (t_card to the end): the ERN fuel-clock card (x 24..1056, y 145..735) that fills in step by step as Luke says
each step (states in clips.json: [trigger phrase | @card | @end-N, left step, rows filled, timeline progress]).
No captions (P291). Cuts: 60 ms before word 1, 120 ms after the last, pauses >= 0.20 s to 80 ms."""
import html, json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "b9")); sys.path.insert(0, os.path.join(HERE, "..", "x1"))
import build9 as b9
from cards import pill

W, H, FPS = 1080, 1920, 30


def norm(w): return re.sub(r"[^a-z0-9%]", "", w.lower())


def find_phrase(words, phrase, after=0.0):
    p = [norm(x) for x in phrase.split()]; ws = [norm(w[2]) for w in words]
    for i in range(len(ws) - len(p) + 1):
        if words[i][0] >= after and ws[i:i + len(p)] == p: return words[i][0]
    raise SystemExit(f"phrase not found: {phrase}")


def inset_layer(nn, clip, work, out):
    """Stage 1 layer: rounded inset photo with a soft shadow + the pill, on a transparent 1080 x 1920."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if not clip.get("prop"):
        ph = Image.open(os.path.join(work, "insets", f"inset_{nn}.png")).convert("RGBA")
        x0, y0 = (W - ph.width) // 2, 155
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 10, x0 + ph.width, y0 + 10 + ph.height), 10, fill=(0, 0, 0, 150))
        lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
        m = Image.new("L", (ph.width * 4, ph.height * 4), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, ph.width * 4 - 1, ph.height * 4 - 1), 24, fill=255)
        ph.putalpha(m.resize(ph.size, Image.LANCZOS)); lay.alpha_composite(ph, (x0, y0))
        cy = 555 + 72          # pill y 555..700
    else:
        cy = 260
    py = pill(clip["ost"], out + ".pill.png", cy=cy, size=56, radius=18, lhm=1.08, pad=12)
    lay.alpha_composite(Image.open(out + ".pill.png")); lay.save(out)
    return py


def main():
    nn, work = sys.argv[1], sys.argv[2]; preview = "--preview" in sys.argv
    clip = json.load(open(os.path.join(HERE, "clips.json")))[nn]
    raw = clip["raw"]; tx = raw[:6]
    src_dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                    os.path.join(work, "raw", raw)], capture_output=True, text=True).stdout)
    cfg = dict(parts=[dict(src=raw, tx=tx, **{"from": 0}, to=src_dur)], gap_min=0.20, pad=0.04, lead=0.06, tail=0.12, stretch_rule=False)
    tmp = os.path.join(work, "tmp", nn); os.makedirs(tmp, exist_ok=True)
    segs, info = b9.plan(cfg, work)
    x = b9.load_wav(os.path.join(work, "raw", raw), work); hop = b9.SR // 100; n = len(x) // hop
    db = 20 * np.log10(np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-12)
    while True:                                          # 0:00 = 60 ms before word 1 (a first segment that is only a click is dropped)
        i0 = int(segs[0][1] * 100); pk = db[i0: i0 + 150].max(); i = i0
        while db[i] < pk - 24: i += 1
        j = i - 1
        while j > i0 and db[j] >= info[0]["floor"] + 16 and i - j < 25: j -= 1
        onset = (j + 1) / 100
        st0 = max(segs[0][1], round((onset - 0.06) * FPS) / FPS)
        if st0 < segs[0][2] - 0.1 or len(segs) == 1: segs[0][1] = st0; break
        segs.pop(0)
    dur = b9.build_audio(cfg, segs, work, f"{tmp}/a_raw.wav")
    json.dump(segs, open(f"{tmp}/segs.json", "w"))
    f = b9.out_time_map(segs)
    words = b9.words_of(tx, work)
    def out_t(t):
        o = f(0, t)
        if o is None: o = f(0, min((s[1] for s in segs if s[1] >= t), default=segs[-1][2] - 0.01))
        return o
    # stage 2 starts at a sentence start between 6.0 and 9.0 s (right before step 1), else 7.5 s
    if "t_card" in clip: tc = clip["t_card"]
    else:
        starts = [out_t(words[k][0]) for k in range(1, len(words)) if re.search(r"[.?!,]$", words[k - 1][2].strip())]
        cand = [s for s in starts if s is not None and 6.0 <= s <= 9.0]
        tc = round(cand[0] - 0.1, 3) if cand else 7.5
    # card states
    states, times = [], []
    for trig, step, filled, prog in clip["states"]:
        if trig == "@card": t = tc
        elif trig.startswith("@end-"): t = dur - float(trig[5:])
        else: t = max(tc + 0.4, out_t(find_phrase(words, trig)) - 0.1)
        times.append(round(t, 3))
        e = html.escape
        states.append(dict(name=f"c{nn}_{len(states)}", timeline=[e(v) for v in clip["timeline"]], prog=prog, title=e(clip["title"]),
                           step=dict(zip(["kicker", "title", "gold", "sub"], [e(v) for v in clip["steps"][step]])),
                           rows=[[e(a), e(b)] for a, b in clip["rows"]], filled=filled, pills=[[e(a), e(b)] for a, b in clip["pills"]]))
    cdir = os.path.join(work, "cards"); os.makedirs(cdir, exist_ok=True)
    json.dump(states, open(f"{tmp}/states.json", "w"))
    b9.run(["node", os.path.join(HERE, "shoot_cards.js"), f"{tmp}/states.json", cdir])
    layers = []
    for s in states:                                     # 2x shot -> Lanczos down, placed on a 1080 x 1920 layer
        im = Image.open(os.path.join(cdir, s["name"] + ".png")).convert("RGBA")
        if clip.get("prop"): im = im.resize((892, 510), Image.LANCZOS); pos = ((W - 892) // 2, 130)
        else: im = im.resize((1032, 590), Image.LANCZOS); pos = (24, 145)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); lay.alpha_composite(im, pos)
        p = f"{tmp}/{s['name']}.png"; lay.save(p); layers.append(p)
    py = inset_layer(nn, clip, work, f"{tmp}/stage1.png")

    # Luke full bleed: zoom just enough that the top of his head (or hat) sits at y 745, below the card
    head = clip["head"] * 1.5
    z = max(1.0, (H - 745) / (H - head)) if head > 745 and clip.get("lift", True) else 1.0
    crop_y = max(0.0, min(head * z - 745, H * (z - 1)))
    # the audio stream can start after the video in the .MOV (0.07 to 0.89 s in batch 2): the cut list is in audio time,
    # so pick the picture at audio time + that offset, or the lips run behind the sound
    st = {l.split(",")[0]: float(l.split(",")[1]) for l in subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,start_time",
          "-of", "csv=p=0", os.path.join(work, "raw", raw)], capture_output=True, text=True).stdout.split() if "," in l}
    av_off = st.get("audio", 0.0) - st.get("video", 0.0)
    eps = 0.25 / FPS
    sel = "+".join(f"between(t,{a + av_off - eps:.5f},{b + av_off - eps:.5f})" for _, a, b in segs)
    inputs = ["-i", os.path.join(work, "raw", raw)]
    fc = [f"[0:v]fps={FPS},select='{sel}',setpts=N/({FPS}*TB),fps={FPS},scale=1080:1920:flags=lanczos,hflip,"
          f"scale=w='trunc(1080*{z:.4f}/2)*2':h='trunc(1920*{z:.4f}/2)*2':flags=lanczos,crop=1080:1920:x='(iw-1080)/2':y={crop_y:.1f},"
          f"unsharp=3:3:0.25:3:3:0.0,setsar=1,tpad=stop_mode=clone:stop_duration=0.5[v0]"]
    def still(p):
        k = inputs.count("-i"); inputs.extend(["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", p]); return k
    k1 = still(f"{tmp}/stage1.png")
    fc.append(f"[{k1}:v]format=rgba,fade=t=out:st={tc:.3f}:d=0.25:alpha=1[s1]")
    fc.append(f"[v0][s1]overlay=0:0:shortest=1[b0]")
    last = "b0"
    for i, (p, t) in enumerate(zip(layers, times)):
        k = still(p)
        fc.append(f"[{k}:v]format=rgba,fade=t=in:st={t:.3f}:d={0.25 if i == 0 else 0.18}:alpha=1[c{i}]")
        fc.append(f"[{last}][c{i}]overlay=0:0:shortest=1[b{i + 1}]"); last = f"b{i + 1}"
    fc.append(f"[{last}]format=yuv420p,trim=duration={dur:.3f}[vout]")
    ak = inputs.count("-i"); inputs += ["-i", f"{tmp}/a_raw.wav"]
    af0 = "highpass=f=85,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2"
    st = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{tmp}/a_raw.wav", "-af", af0 + ",loudnorm=I=-14:TP=-1:LRA=9:print_format=json",
                         "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(st[st.rindex("{"): st.rindex("}") + 1])
    afull = (f"{af0},loudnorm=I=-14:TP=-1:LRA=9:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
             f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
    fc.append(f"[{ak}:a]{afull}[aout]")
    open(f"{tmp}/fc.txt", "w").write(";\n".join(fc))
    out_dir = os.path.join(work, "out"); os.makedirs(out_dir, exist_ok=True)
    if preview:
        mp4 = f"{tmp}/preview.mp4"; venc = ["-c:v", "libx264", "-preset", "ultrafast", "-crf", "23"]
    else:
        mp4 = os.path.join(out_dir, clip["out"])
        venc = ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.2", "-crf", "17", "-maxrate", "14M", "-bufsize", "28M"]
    b9.run(["ffmpeg", "-v", "error", "-y", "-sws_flags", "lanczos", *inputs, "-filter_complex_script", f"{tmp}/fc.txt",
            "-map", "[vout]", "-map", "[aout]", "-fps_mode", "cfr", "-r", str(FPS), *venc, "-t", f"{dur:.3f}",
            "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-use_editlist", "0", mp4])
    if not preview:                                       # trim loudness to exactly -14 LUFS (audio only; video copied)
        e = subprocess.run(["ffmpeg", "-hide_banner", "-i", mp4, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]); pk_ = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])
        gain = min(-14.0 - I, -1.2 - pk_)
        b9.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-i", f"{tmp}/a_raw.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-af", afull + f",volume={gain:.2f}dB,alimiter=limit=0.89:level=false", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                "-ac", "2", "-movflags", "+faststart", "-use_editlist", "0", f"{tmp}/fix.mp4"])
        os.replace(f"{tmp}/fix.mp4", mp4)
    else:
        for t in (1.0, 25.0):
            b9.run(["ffmpeg", "-v", "error", "-y", "-ss", str(min(t, dur - 0.1)), "-i", mp4, "-frames:v", "1", f"{tmp}/f{int(t):02d}.png"])
    print(json.dumps(dict(clip=nn, av_off=round(av_off, 3), dur=round(dur, 2), onset=onset, start=round(segs[0][1], 3), t_card=tc, states=times,
                          zoom=round(z, 3), crop_y=round(crop_y), eyes_y=round(json.load(open(os.path.join(work, "heads.json")))[nn]["eye_med"] * 1.5 * z - crop_y),
                          pill=py, max_gap=b9.max_gap(cfg, segs, work))))


if __name__ == "__main__":
    main()

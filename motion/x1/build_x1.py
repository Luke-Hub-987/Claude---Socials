"""Batch 1 (clips #01-#10, Luke 21 Dec): cut straight from the raw .MOV in one FFmpeg pass. No captions (P291).
python3 build_x1.py <NN> <work> [--preview]
work holds raw/<file>.mov, txm/<id6>.json (Whisper medium.en words), covers/cover_<NN>.png, heads.json.

Cuts (build9.plan): 60 ms before word 1, 120 ms after the last word, every pause >= 0.20 s down to 80 ms,
cut points on the 30 fps grid, 15 ms crossfades. Audio: 85 Hz high-pass, gentle compression, two-pass -14 LUFS / -1 dBTP.
Mode A: graded cover photo (0 to t_card) then the ENGINE ROOM card (0.2 s crossfade) in the 1080 x 650 top zone,
static pill on the y 650 seam, Luke 1080 x 1270 below with his hair just under the pill (P289).
Mode B: full-frame Luke; static pill at y 250 until t_card, then it crossfades into the floating card above his head."""
import json, os, re, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "b9"))
import build9 as b9
from cards import card_a, card_b, pill

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, TOP = 1080, 1920, 30, 650


def t_card_of(words, lo=9.5, hi=12.0):
    """Start of the first sentence that begins in [lo, hi] s of output time (where the fix starts)."""
    starts = [words[0][0]] + [words[i][0] for i in range(1, len(words)) if re.search(r"[.?!]$", words[i - 1][1])]
    inside = [s for s in starts if lo <= s <= hi]
    if inside: return round(inside[0], 3), "sentence"
    near = [s for s in starts if 8.0 <= s <= 14.0]
    if near: return round(min(near, key=lambda s: abs(s - 10.5)), 3), "nearest sentence"
    return 10.5, "fallback"


def main():
    nn, work = sys.argv[1], sys.argv[2]; preview = "--preview" in sys.argv
    clip = json.load(open(os.path.join(HERE, "clips.json")))[nn]
    heads = json.load(open(os.path.join(work, "heads.json")))[nn]
    raw = clip["raw"]; tx = raw[:6]
    dur_src = heads["dur"]
    cfg = dict(parts=[dict(src=raw, tx=tx, **{"from": 0}, to=dur_src)], gap_min=0.20, pad=0.04, lead=0.06, tail=0.12, stretch_rule=False)
    tmp = os.path.join(work, "tmp", nn); os.makedirs(tmp, exist_ok=True)
    segs, info = b9.plan(cfg, work)
    # frame 0:00 = 60 ms before word 1: the voiced onset (peak - 24 dB), walked back over its opening consonant
    x = b9.load_wav(os.path.join(work, "raw", raw), work); hop = b9.SR // 100; n = len(x) // hop
    db = 20 * np.log10(np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-12)
    i0 = int(segs[0][1] * 100); pk = db[i0: i0 + 150].max(); i = i0
    while db[i] < pk - 24: i += 1
    j = i - 1
    while j > i0 and db[j] >= info[0]["floor"] + 16 and i - j < 25: j -= 1
    onset = (j + 1) / 100
    segs[0][1] = max(segs[0][1], round((onset - 0.06) * FPS) / FPS)
    dur = b9.build_audio(cfg, segs, work, f"{tmp}/a_raw.wav")
    ow = b9.out_words(cfg, segs, work)
    tc, how = (clip["t_card"], "set") if "t_card" in clip else t_card_of(ow)
    json.dump(dict(segs=segs, t_card=tc, how=how, dur=dur), open(f"{tmp}/plan.json", "w"))

    inputs = ["-i", os.path.join(work, "raw", raw)]
    eps = 0.25 / FPS
    st = {l.split(",")[0]: float(l.split(",")[1]) for l in subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,start_time",
          "-of", "csv=p=0", os.path.join(work, "raw", raw)], capture_output=True, text=True).stdout.split() if "," in l}
    av_off = st.get("audio", 0.0) - st.get("video", 0.0)      # audio can start after the video in the .MOV: keep the lips on the words (P295)
    sel = "+".join(f"between(t,{a + av_off - eps:.5f},{b + av_off - eps:.5f})" for _, a, b in segs)
    fc = [f"[0:v]fps={FPS},select='{sel}',setpts=N/({FPS}*TB),fps={FPS},scale=1080:1920:flags=lanczos,hflip,setsar=1,tpad=stop_mode=clone:stop_duration=0.5[v0]"]
    def still(path):
        i = inputs.count("-i"); inputs.extend(["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", path]); return i

    if clip["mode"] == "A":
        py0, py1 = pill(clip["ost"], f"{tmp}/pill.png", cy=TOP, size=clip.get("pill_px", 58))
        card_a(clip["card"], f"{tmp}/card.png", clip.get("row_px"))
        hair = (heads["eye_med"] - 215) * 1.5                      # hair top at 1080 x 1920 before zoom (face-detected eyes)
        gap = clip.get("head_gap", 12)
        z0 = max(1.04, ((H - TOP) - (py1 + gap - TOP)) / (1920 - hair) + 0.004)   # just enough height to fill below the pill
        y = f"min({hair:.1f}*iw/1080-{py1 + gap - TOP},ih-{H - TOP})"
        fc.append(f"[v0]scale=w='trunc(1080*{z0:.4f}/2)*2':h='trunc(1920*{z0:.4f}/2)*2':flags=lanczos,"
                  f"crop=1080:{H - TOP}:x='(iw-1080)/2':y='{y}',unsharp=3:3:0.25:3:3:0.0[lk]")
        bg = inputs.count("-i"); inputs += ["-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={dur:.3f}"]
        ci = still(os.path.join(work, "covers", f"cover_{nn}.png"))
        ki = still(f"{tmp}/card.png")
        pi = still(f"{tmp}/pill.png")
        fc += [f"[{bg}:v][lk]overlay=0:{TOP}:shortest=1[b0]",
               f"[{ci}:v]format=rgba,setsar=1[cv]",
               f"[{ki}:v]format=rgba,fade=t=in:st={tc:.3f}:d=0.2:alpha=1,setsar=1[cd]",
               f"[b0][cv]overlay=0:0:shortest=1[b1]",
               f"[b1][cd]overlay=0:0:shortest=1[b2]",
               f"[b2][{pi}:v]overlay=0:0:shortest=1[b3]"]
        geo = dict(z0=round(z0, 4), eyes_y=round((heads["eye_med"] * 1.5 - hair) * z0 + py1 + gap), pill=(py0, py1))
    else:
        head_top = heads["hair_p5"] * 1.5                          # highest the head gets (conservative)
        py0, py1 = pill(clip["ost"], f"{tmp}/pill.png", cy=250, size=clip.get("pill_px", 58))
        cb, lp, ap = card_b(clip["card"], f"{tmp}/card.png", max(490, head_top - 24), clip.get("row_px"))
        fc.append(f"[v0]unsharp=3:3:0.25:3:3:0.0[lk]")
        pi = still(f"{tmp}/pill.png"); ki = still(f"{tmp}/card.png")
        fc += [f"[{pi}:v]format=rgba,fade=t=out:st={tc:.3f}:d=0.2:alpha=1,setsar=1[pl]",
               f"[{ki}:v]format=rgba,fade=t=in:st={tc:.3f}:d=0.2:alpha=1,setsar=1[cd]",
               f"[lk][pl]overlay=0:0:shortest=1[b1]",
               f"[b1][cd]overlay=0:0:shortest=1[b3]"]
        geo = dict(head_top=round(head_top), card_bottom=cb, row_px=(lp, ap), pill=(py0, py1))
    fc.append(f"[b3]format=yuv420p,trim=duration={dur:.3f}[vout]")

    ak = inputs.count("-i"); inputs += ["-i", f"{tmp}/a_raw.wav"]
    af0 = "highpass=f=85,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2"
    st = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{tmp}/a_raw.wav", "-af", af0 + ",loudnorm=I=-14:TP=-1:LRA=9:print_format=json",
                         "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(st[st.rindex("{"): st.rindex("}") + 1])
    fc.append(f"[{ak}:a]{af0},loudnorm=I=-14:TP=-1:LRA=9:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
              f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000[aout]")
    open(f"{tmp}/fc.txt", "w").write(";\n".join(fc))

    out_dir = os.path.join(work, "out"); os.makedirs(out_dir, exist_ok=True)
    if preview:
        mp4 = f"{tmp}/preview.mp4"
        venc = ["-c:v", "libx264", "-preset", "ultrafast", "-crf", "23", "-t", f"{min(dur, 16.5):.3f}"]
    else:
        mp4 = os.path.join(out_dir, clip["out"])
        venc = ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.2", "-crf", "17",
                "-maxrate", "14M", "-bufsize", "28M", "-t", f"{dur:.3f}"]
    b9.run(["ffmpeg", "-v", "error", "-y", "-sws_flags", "lanczos", *inputs, "-filter_complex_script", f"{tmp}/fc.txt",
            "-map", "[vout]", "-map", "[aout]", "-fps_mode", "cfr", "-r", str(FPS), *venc,
            "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-use_editlist", "0", mp4])
    if not preview:                                   # trim loudness to exactly -14 LUFS (audio only, from the raw wav; video copied)
        def lufs(p):
            e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
            return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])
        I, pk = lufs(mp4); gain = min(-14.0 - I, -1.2 - pk)
        af = fc[-1].split("]", 1)[1].replace("[aout]", "") + f",volume={gain:.2f}dB,alimiter=limit=0.89:level=false"
        b9.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-i", f"{tmp}/a_raw.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", af,
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-use_editlist", "0", f"{tmp}/fix.mp4"])
        os.replace(f"{tmp}/fix.mp4", mp4)
    if preview:
        for t in (1.0, 16.0):
            b9.run(["ffmpeg", "-v", "error", "-y", "-ss", str(min(t, dur - 0.1)), "-i", mp4, "-frames:v", "1", f"{tmp}/f{int(t):02d}.png"])
    print(json.dumps(dict(clip=nn, out=mp4, dur=round(dur, 2), onset=onset, start=round(segs[0][1], 3), t_card=tc, how=how, segs=len(segs),
                          max_gap=b9.max_gap(cfg, segs, work), **geo)))


if __name__ == "__main__":
    main()

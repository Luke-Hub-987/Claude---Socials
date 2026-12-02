"""Dead Legs EP2 clips, 9:16 (1080x1920): white title band (band.html), Jamie (left of the Riverside grid) on top,
Luke below, Anton captions on the seam, gaps over 0.6 s cut. python3 build_clips.py <workdir> [clip ids]
<workdir> holds master.mp4 (Riverside grid export, 1920x1080) and words.json (faster-whisper word times)."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, '..', '..', 'fonts-ttf')
W = sys.argv[1]; ONLY = sys.argv[2:]
CLIPS = [  # id, start, end (recording seconds), title lines, red word
    ('c1-one-more-lap', 275.2, 318.3, 'BACKYARD ULTRA: / YOU CAN\'T WIN UNTIL / EVERYONE QUITS', 'QUITS'),
    ('c2-worst-marathon', 585.2, 649.6, 'MY WORST MARATHON: / SIGNED UP TO / LOSE 3KG', 'WORST'),
    ('c3-lunge', 1699.8, 1760.5, 'LUNGE 100KG FRESH, / WOBBLE WITH 20KG / IN A HYROX', 'WOBBLE'),
    ('c4-hurts-more', 887.0, 959.0, 'HYROX OR A / MARATHON: WHICH / HURTS MORE?', 'HURTS'),
    ('c5-no-spotter', 1572.2, 1657.5, 'NO SPOTTER? / 3 SETS OF 5, / THEN ADD 2.5KG', 'SPOTTER'),
    ('c6-strong-field', 1888.9, 1933.6, 'YOU GUESSED MY / ART O\'NEILL FINISH: / 6TH TO 15TH', 'GUESSED'),
]
words = [w for s in json.load(open(os.path.join(W, 'words.json'))) for w in s['words']]
def run(cmd): subprocess.run(cmd, check=True)
def ts(x): return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
FIX = [('Hyrocks', 'Hyrox'), ('high rocks', 'Hyrox'), ('Higher Ox', 'Hyrox'), ('higrox', 'Hyrox'), ('Hyrox', 'Hyrox'),
       ('Glenmellore', 'Glenmalure'), ('Connamara', 'Connemara'), ('Attics', 'ATHX'), ('attics', 'ATHX'), ('AtEx', 'ATHX')]
for cid, s, e, title, red in CLIPS:
    if ONLY and cid not in ONLY: continue
    ws = [w for w in words if w['s'] >= s - 0.05 and w['e'] <= e + 0.05]
    # keep segments: cut any gap between words longer than 0.6 s down to 0.25 s
    keep = []; a = max(s, ws[0]['s'] - 0.15)
    for p, q in zip(ws, ws[1:]):
        if q['s'] - p['e'] > 0.6:
            keep.append((a, p['e'] + 0.12)); a = q['s'] - 0.13
    keep.append((a, min(e, ws[-1]['e'] + 0.25)))
    def remap(t):
        acc = 0
        for x, y in keep:
            if t < x: return acc
            if t <= y: return acc + t - x
            acc += y - x
        return acc
    total = sum(y - x for x, y in keep)
    # captions: 3 words a line, uppercase
    chunks = [ws[i:i + 3] for i in range(0, len(ws), 3)]
    ev = []
    for k, c in enumerate(chunks):
        t0 = remap(c[0]['s']); t1 = remap(c[-1]['e']) + 0.05
        if k + 1 < len(chunks): t1 = min(t1, remap(chunks[k + 1][0]['s']) - 0.01)
        txt = ''.join(x['w'] for x in c).strip()
        for f, r in FIX: txt = re.sub(re.escape(f), r, txt, flags=re.I)
        txt = txt.upper().rstrip('.,')
        if t1 > t0: ev.append(f"Dialogue: 0,{ts(t0)},{ts(t1)},Cap,,0,0,0,,{txt}")
    d = os.path.join(W, 'clips', cid); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'caps.ass'), 'w').write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Anton,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,7,2,5,50,50,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(x.replace(',Cap,,0,0,0,,', ',Cap,,0,0,0,,{\\pos(540,1125)}') for x in ev) + "\n")
    band = os.path.join(d, 'band.png')
    url = 'file://' + os.path.join(HERE, 'band.html') + '?t=' + title.replace(' / ', '|').replace(' ', '%20').replace("'", '%27') + '&r=' + red
    run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:330}}}});
await p.goto({json.dumps(url)});await p.waitForFunction('document.title==="ready"');await p.screenshot({{path:{json.dumps(band)}}});await b.close();}})()"""])
    n = len(keep)
    fc = [f"[0:v]split={n}" + ''.join(f'[v{i}]' for i in range(n)) + f";[0:a]asplit={n}" + ''.join(f'[a{i}]' for i in range(n))]
    for i, (x, y) in enumerate(keep):
        fc.append(f"[v{i}]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS[w{i}];[a{i}]atrim={x:.3f}:{y:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={max(0,y-x-0.03):.3f}:d=0.03[b{i}]")
    fc.append(''.join(f'[w{i}][b{i}]' for i in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca]")
    fc.append("[cv]split[l][r];[l]crop=960:706:0:30,scale=1080:795[top];[r]crop=960:706:960:40,scale=1080:795[bot]")
    fc.append(f"color=c=white:s=1080x1920:r=24:d={total:.2f}[bg];[bg][1:v]overlay=0:0[b1];[b1][top]overlay=0:330[b2];[b2][bot]overlay=0:1125,subtitles={os.path.join(d,'caps.ass')}:fontsdir={FONTS}[vout]")
    fc.append("[ca]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    open(os.path.join(d, 'fc.txt'), 'w').write(';\n'.join(fc))
    out = os.path.join(W, 'clips', f'{cid}.mp4')
    run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(W, 'master.mp4'), '-loop', '1', '-i', band, '-filter_complex_script', os.path.join(d, 'fc.txt'),
         '-map', '[vout]', '-map', '[aout]', '-t', f'{total:.2f}', '-c:v', 'libx264', '-preset', 'fast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '24',
         '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
    print(cid, f'{total:.1f}s', len(keep), 'segments')

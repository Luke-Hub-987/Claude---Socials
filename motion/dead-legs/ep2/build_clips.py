"""Dead Legs EP2 clips, 9:16 (1080x1920): white title band (band.html), Jamie (left of the Riverside grid) on top,
Luke below, Anton captions on the seam, gaps over 0.6 s cut. python3 build_clips.py <workdir> [clip ids]
<workdir> holds master.mp4 (Riverside grid export, 1920x1080) and words.json (faster-whisper word times)."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, '..', '..', 'fonts-ttf')
W = sys.argv[1]; ONLY = sys.argv[2:]
CLIPS = [  # id, start, end (recording seconds), title lines, red word
    ('c1-one-more-lap', 275.1, 317.6, 'BACKYARD ULTRA: / YOU CAN\'T WIN UNTIL / EVERYONE QUITS', 'QUITS'),
    ('c2-worst-marathon', 585.2, 652.0, 'MY WORST MARATHON: / SIGNED UP TO / LOSE 3KG', 'WORST'),
    ('c3-lunge', 1699.5, 1760.3, 'LUNGE 100KG FRESH, / WOBBLE WITH 20KG / IN A HYROX', 'WOBBLE'),
    ('c4-hurts-more', 886.4, 953.8, 'HYROX OR A / MARATHON: WHICH / HURTS MORE?', 'HURTS'),
    ('c5-no-spotter', 1579.5, 1636.1, 'NO SPOTTER? / 3 SETS OF 5, / THEN ADD 2.5KG', 'SPOTTER'),
    ('c6-strong-field', 1889.6, 1929.0, 'YOU GUESSED MY / ART O\'NEILL FINISH: / 6TH TO 15TH', 'GUESSED'),
]
words = [w for s in json.load(open(os.path.join(W, 'words.json'))) for w in s['words']]
def run(cmd): subprocess.run(cmd, check=True)
def ts(x): return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
FIX = [('Hyrocks', 'Hyrox'), ('high rocks', 'Hyrox'), ('Higher Ox', 'Hyrox'), ('higrox', 'Hyrox'), ('Hyrox', 'Hyrox'),
       ('Glenmellore', 'Glenmalure'), ('Connamara', 'Connemara'), ('Attics', 'ATHX'), ('attics', 'ATHX'), ('AtEx', 'ATHX'),
       ('higher rock', 'Hyrox'), ('higher ox', 'Hyrox'), ('higher-ups', 'Hyrox'), ('higher -ups', 'Hyrox')]
# caption corrections: whisper's words -> what was said (checked against Riverside's transcript and the audio context)
CAPFIX = {
 'c1-one-more-lap': [("he's complete the last loop himself", 'he has to complete the last loop himself'),
                     ("he's just complete one more loop", 'he just has to complete one more loop'),
                     ("competition i'll let you go now", 'competition will let you go. Now'),
                     ("you're not getting don't know you go out", "you're not getting... you know, you go out"),
                     ('who shows up in the day like like when and it could be', 'who shows up on the day, it could be'),
                     ('your competition is really dictates', 'your competition really dictates')],
 'c2-worst-marathon': [('conmar', 'Connemara'), ('to run a few pounds', 'threw on a few pounds'),
                       ('signing up for america', 'signing up for a marathon'),
                       ("and do you find it actually last year on the dive not a whole set well she's not sure and",
                        'Did you actually lose any? Not a whole lot. Well, actually not sure, and'),
                       ('tore the cruise ship', 'tore the cruciate'), ("so then he wasn't even right", "so the knee wasn't even right"),
                       ('right before we came before doing the exams in the masses', 'right before doing the exams in the masters'),
                       ('i was all bad like', 'I was always going to go bad, like'),
                       ("with a package yeah he's like an open for the best", 'with a pack of jellies and hoping for the best'),
                       ("the train wasn't done", "the training wasn't done"), ('a tank air run', 'a 10K run')],
 'c3-lunge': [("the ways you're moving in higher rock", "the weights you're moving in Hyrox"), ('but like to know', 'but like, you know,'),
              ('i mean out of ten people are going', 'nine out of ten people that are going'), ('running the ak', 'running the 8K'),
              ('bit of moon in the sleds', 'bit of moving in the sleds'), ('more stir like strength', 'more strength'),
              ('could be having a little lunch say do a single head lunge of 100 kilos', 'could do a lunge of 100 kilos'),
              ('what a 20 kg lunch like do i mean', 'with a 20 kg lunge, do you know what I mean')],
 'c4-hurts-more': [('or in a grid like assimilation', 'or a simulation'),
                   ('how fucked would it be after it versus same way to the half marathon converter', 'how fucked would you be after it versus the half marathon?'),
                   ("you're be more", "you'd be more"), ('taking such a bait', 'taking such a beating'), ('higher up squats', 'high-rep squats'),
                   ('your ankles working stiff', "your ankles weren't stiff"), ('just a duration', 'just the duration')],
 'c5-no-spotter': [('two way anyway', 'weight anyway'), ('what ill do whatever and over the next few weeks', "what I'll do over the next few weeks"),
                   ('2 5', '2.5'), ('when i want to the gym', 'when I go to the gym'), ('ill do five three sets', "I'll do three sets")],
 'c6-strong-field': [('i should give you a night though', "I'd say she'll give you a nine though"),
                     ("where did it where did you get he's a he's a termination from like", 'where did he get his determination from?'),
                     ('said six', 'said sixth'), ('more installs more', 'more instils more')],
}
CLIP_PHOTOS = {  # id -> (photo, label, recording second, seconds on screen); the photo takes Jamie's half
 'c2-worst-marathon': [('skyroad', 'CONNEMARA', 586.0, 3.5)],
 'c3-lunge': [('lunges', 'HYROX SANDBAG LUNGES', 1705.0, 3.5)],
 'c4-hurts-more': [('hyroxrow', 'HYROX', 887.6, 3.2), ('dublin', 'THE MARATHON', 943.0, 3.2)],
 'c6-strong-field': [('glenmalure', 'THE FINISH IN GLENMALURE', 1890.0, 3.5)],
}
PHOTO_CREDIT = {'skyroad': 'Photo Superbass CC BY-SA 4.0', 'lunges': 'Photo HybridFitty CC BY 4.0', 'hyroxrow': 'Photo HybridFitty CC BY 4.0',
                'dublin': 'Photo William Murphy CC BY-SA 2.0', 'glendalough': 'Photo Superbass CC BY-SA 4.0', 'glenmalure': 'Photo Shever CC BY 2.0'}
def _n(x): return re.sub(r"[^a-z0-9']", '', x.lower()).replace("'", '')
def fix_words(ws, fixes):
    """apply phrase corrections; a replaced span keeps its start and end time, its new words share it evenly"""
    toks = [_n(w['w']) for w in ws]
    for old, new in fixes:
        o = [_n(x) for x in old.split()]; o = [x for x in o if x]
        hit = next((i for i in range(len(toks) - len(o) + 1) if toks[i:i + len(o)] == o), None)
        if hit is None: print('  caption fix not found:', old); continue
        t0, t1 = ws[hit]['s'], ws[hit + len(o) - 1]['e']; nw = new.split()
        step = (t1 - t0) / len(nw)
        repl = [{'w': ' ' + x, 's': t0 + k * step, 'e': t0 + (k + 1) * step} for k, x in enumerate(nw)]
        ws[hit:hit + len(o)] = repl; toks[hit:hit + len(o)] = [_n(x) for x in nw]
    return ws
for cid, s, e, title, red in CLIPS:
    if ONLY and cid not in ONLY: continue
    ws = [dict(w) for w in words if w['s'] >= s - 0.05 and w['e'] <= e + 0.05]
    cw = fix_words(ws, CAPFIX.get(cid, []))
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
    chunks = [cw[i:i + 3] for i in range(0, len(cw), 3)]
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
Style: Cap,Anton,108,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,7,2,5,50,50,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(x.replace(',Cap,,0,0,0,,', ',Cap,,0,0,0,,{\\pos(480,700)}') for x in ev) + "\n")
    band = os.path.join(d, 'band.png')
    url = 'file://' + os.path.join(HERE, 'band.html') + '?t=' + title.replace(' / ', '|').replace(' ', '%20').replace("'", '%27') + '&r=' + red
    run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:340}}}});
await p.goto({json.dumps(url)});await p.waitForFunction('document.title==="ready"');await p.screenshot({{path:{json.dumps(band)}}});await b.close();}})()"""])
    n = len(keep)
    fc = [f"[0:v]split={n}" + ''.join(f'[v{i}]' for i in range(n)) + f";[0:a]asplit={n}" + ''.join(f'[a{i}]' for i in range(n))]
    for i, (x, y) in enumerate(keep):
        fc.append(f"[v{i}]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS[w{i}];[a{i}]atrim={x:.3f}:{y:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={max(0,y-x-0.03):.3f}:d=0.03[b{i}]")
    fc.append(''.join(f'[w{i}][b{i}]' for i in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca]")
    fc.append("[cv]split[l][r];[l]crop=960:702:0:30,scale=1080:790[top];[r]crop=960:702:960:40,scale=1080:790[bot]")
    ph = CLIP_PHOTOS.get(cid, []); pin = []; pf = []; lastv = "top"
    for k, (key, label, at, dur) in enumerate(ph):
        t0 = remap(at); pin += ["-loop", "1", "-t", f"{total:.2f}", "-i", os.path.join(HERE, "photos", key + ".jpg")]
        cr = PHOTO_CREDIT.get(key, "")
        pf.append(f"[{2+k}:v]scale=1080:790:force_original_aspect_ratio=increase,crop=1080:790,"
                  f"drawtext=fontfile={FONTS}/Anton-Regular.ttf:text='{label}':fontsize=64:fontcolor=black:box=1:boxcolor=white:boxborderw=18:x=50:y=230,"
                  f"drawtext=fontfile={FONTS}/Anton-Regular.ttf:text='{cr}':fontsize=24:fontcolor=white@0.85:x=w-tw-30:y=h-50,format=yuva420p[p{k}];"
                  f"[{lastv}][p{k}]overlay=0:0:enable='between(t,{t0:.2f},{t0+dur:.2f})'[tv{k}]")
        lastv = f"tv{k}"
    if pf: fc.append(";".join(pf))
    fc.append(f"color=c=white:s=1080x1920:r=24:d={total:.2f}[bg];[bg][{lastv}]overlay=0:0[b1];[b1][1:v]overlay=0:790[b2];[b2][bot]overlay=0:1130,subtitles={os.path.join(d,'caps.ass')}:fontsdir={FONTS}[vout]")
    fc.append("[ca]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    open(os.path.join(d, 'fc.txt'), 'w').write(';\n'.join(fc))
    out = os.path.join(W, 'clips', f'{cid}.mp4')
    run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(W, 'master.mp4'), '-loop', '1', '-i', band] + pin + ['-filter_complex_script', os.path.join(d, 'fc.txt'),
         '-map', '[vout]', '-map', '[aout]', '-t', f'{total:.2f}', '-c:v', 'libx264', '-preset', 'fast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '24',
         '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
    print(cid, f'{total:.1f}s', len(keep), 'segments')

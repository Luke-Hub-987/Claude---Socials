"""Dead Legs EP3 clips, 9:16. python3 build_clips.py <workdir> [clip ids]   (c8-the-reveal = build_reveal.py)
Jamie (right half of the EP3 grid, colour-warmed) on top, white title band in the middle, Luke below.
NO burned-in captions (P291). Each clip is a list of (start, end) recording ranges; gaps over 0.4 s inside a range are cut."""
import json, os, subprocess, sys, wave
import numpy as np
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]; ONLY = sys.argv[2:]; AUDIO = os.environ.get('RAW_AUDIO')  # a wav of master.mp4: write clips/<id>-raw.wav and stop
CLIPS = [  # id, ranges, title, red word, media over Jamie's half: (photo or card scene, label, credit, recording second, seconds)
 ('c1-secret-entry', [(208.1, 214.35), (229.0, 231.75), (236.0, 241.5), (278.4, 286.75), (304.0, 306.75), (307.8, 318.15)], 'MY MATE SECRETLY / RAN THE DUBLIN / MARATHON BESIDE ME', 'SECRETLY', [('v:reveal@0.3', 'JAMIE HAS NO IDEA', '', 208.1, 3.6), ('v:reveal@2.0', 'THEN THE JACKET CAME OFF', '', 308.9, 9.0)]),
 ('c2-both-hamstrings', [(1341.25, 1351.0), (1912.95, 1919.95), (1923.8, 1935.0), (1977.05, 1984.45)], 'BOTH HAMSTRINGS GONE / 37K INTO A MARATHON / (5K STILL TO GO)', 'GONE', [('v:race@4.0', 'US, DUBLIN MARATHON', '', 1924.5, 4.0)]),
 ('c3-big-bodies', [(1059.55, 1077.9), (1086.1, 1103.9)], '40 RUNNERS HID / BEHIND US IN A / WINDY MARATHON', 'HID', [('p:park', 'PHOENIX PARK', '', 1061.6, 4.0)]),
 ('c4-carb-load-wrong', [(649.65, 667.55), (835.2, 865.0), (867.85, 880.1)], 'MY WEEK OF CARB / LOADING WENT WRONG / ON RACE DAY', 'WRONG', [('c:burst', '', '', 657, 5.0)]),
 ('c5-tangents', [(1157.55, 1203.6), (1212.25, 1214.3)], 'YOU RUN TOO FAR / IN YOUR MARATHON / (THIS ISN\'T CHEATING)', 'FAR', [('c:tangent', '', '', 1171, 7.6)]),
 ('c6-loo-stop', [(1236.2, 1241.85), (1252.4, 1264.6), (1270.3, 1287.15)], '1 LOO STOP: / 20 MINUTES OF PAIN / IN A MARATHON', 'PAIN', [('p:loos', 'MARATHON LOOS', '', 1236.8, 4.5)]),
 ('c7-bar-birds', [(2406.6, 2429.7), (2445.4, 2451.1)], 'WE FED OUR FAILED / MARATHON BAR / TO THE BIRDS', 'FAILED', [('c:batches', '', '', 2411, 8.0)]),
]
words = [w for s in json.load(open(os.path.join(W, 'words.json'))) for w in s['words']]
rms = json.load(open(os.path.join(W, 'rms.json')))
CRED = json.load(open(os.path.join(HERE, 'photos', 'credits.json')))
# loudnorm alone landed at -16 to -17 on this speech: compress first, then limit
LOUD = 'acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=1,loudnorm=I=-14:TP=-1.5:LRA=7,volume=3dB,alimiter=limit=0.84:level=false,aresample=48000'
def run(cmd): subprocess.run(cmd, check=True)
def make(c):
    cid, ranges, title, red, media = c; keep = []
    for s, e in ranges:
        a = s; r = int(s * 20) + 1; end = int(e * 20)
        while r < end:   # pauses over 0.4 s go, found on the audio level
            if rms[r] >= -38: r += 1; continue
            k = r
            while k < end and rms[k] < -38: k += 1
            if (k - r) / 20 > .4: keep.append((a, r / 20 + .14)); a = k / 20 - .1
            r = k
        keep.append((a, e))
    keep = [(round(x * 24) / 24, round(y * 24) / 24) for x, y in keep]
    if AUDIO:   # only the untouched sound of this cut, for master_audio.py
        w = wave.open(AUDIO, 'rb'); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype('f4'); o = []
        for p, q in keep:
            g = x[round(p * sr):round(q * sr)].copy(); f = int(.015 * sr); g[:f] *= np.linspace(0, 1, f); g[-f:] *= np.linspace(1, 0, f); o.append(g)
        json.dump([q - p for p, q in keep], open(os.path.join(W, 'clips', cid + '-raw.json'), 'w'))
        with wave.open(os.path.join(W, 'clips', cid + '-raw.wav'), 'wb') as v: v.setnchannels(1); v.setsampwidth(2); v.setframerate(sr); v.writeframes(np.concatenate(o).astype('<i2').tobytes())
        return
    def remap(t):
        acc = 0
        for x, y in keep:
            if t < x: return acc
            if t <= y: return acc + t - x
            acc += y - x
        return acc
    total = sum(y - x for x, y in keep); d = os.path.join(W, 'clips', cid); os.makedirs(d, exist_ok=True); band = os.path.join(d, 'band.png')
    enc = lambda s: s.replace(' / ', '|').replace(' ', '%20').replace("'", '%27')
    url = 'file://' + os.path.join(HERE, 'band.html') + '?t=' + enc(title) + '&r=' + red
    run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:340}}}});
await p.goto({json.dumps(url)});await p.waitForFunction('document.title==="ready"');await p.screenshot({{path:{json.dumps(band)}}});await b.close();}})()"""])
    t0 = keep[0][0] - 1; t0 = max(0, t0); inp = []; fc = []; n = len(keep)
    for i, (x, y) in enumerate(keep):  # one seek per piece: fast, and frame exact
        inp += ['-ss', f'{x:.4f}', '-t', f'{y - x:.4f}', '-i', os.path.join(W, 'master.mp4')]
        fc.append(f"[{i}:v]fps=24,setpts=PTS-STARTPTS[w{i}];[{i}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={max(0, y - x - .02):.3f}:d=0.02[b{i}]")
    fc.append(''.join(f'[w{i}][b{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[cv][ca]')
    fc.append('[cv]split[l][r];[r]crop=960:702:960:50,colorbalance=rm=.05:bm=-.07:rh=.03:bh=-.06,eq=gamma=1.03,scale=1080:790[top0];[l]crop=960:702:0:120,scale=1080:790[bot]')
    inp += ['-loop', '1', '-framerate', '24', '-i', band]; last = 'top0'
    for k, (src, label, cr, at, dur) in enumerate(media):
        j = n + 1 + k; ts = remap(at)
        if src.startswith('v:'):   # our own footage (new/reveal.mp4, new/race.mp4)
            v, ss = src[2:].split('@'); inp += ['-ss', ss, '-t', f'{dur}', '-i', os.path.join(W, 'new', v + '.mp4')]
            f = f"fps=24,crop=1080:790:0:490,drawtext=fontfile={HERE}/../../fonts-ttf/Anton-Regular.ttf:text='{label}':fontsize=54:fontcolor=black:box=1:boxcolor=white:boxborderw=16:x=50:y=690"
        elif src.startswith('p:'):
            inp += ['-loop', '1', '-framerate', '24', '-t', f'{dur}', '-i', os.path.join(HERE, 'photos', src[2:] + '.jpg')]
            f = (f"scale=1188:869:force_original_aspect_ratio=increase,crop=1188:869,zoompan=z='1.02+0.0008*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x790:fps=24,"
                 f"drawtext=fontfile={HERE}/../../fonts-ttf/Anton-Regular.ttf:text='{label}':fontsize=60:fontcolor=black:box=1:boxcolor=white:boxborderw=18:x=50:y=640,"
                 f"drawtext=fontfile={HERE}/../../fonts-ttf/Anton-Regular.ttf:text='Photo {CRED[src[2:]]['source'].replace(',', '')}':fontsize=24:fontcolor=white:shadowx=2:shadowy=2:x=w-tw-30:y=24")
        else:
            inp += ['-framerate', '24', '-i', os.path.join(W, 'frames1080', src[2:], 'f%05d.png')]
            f = 'format=rgb24,scale=1080:-2,pad=1080:790:0:(oh-ih)/2:white'
        fc.append(f"[{j}:v]{f},setsar=1,format=yuv420p,setpts=PTS-STARTPTS+{ts:.4f}/TB[p{k}];[{last}][p{k}]overlay=0:0:enable='between(t,{ts:.3f},{ts + dur:.3f})':eof_action=pass[tv{k}]"); last = f'tv{k}'
    fc.append(f'color=c=white:s=1080x1920:r=24:d={total:.3f}[bg];[bg][{last}]overlay=0:0[b1x];[b1x][{n}:v]overlay=0:790:shortest=1[b2x];[b2x][bot]overlay=0:1130[vout]')
    fc.append('[ca]' + LOUD + '[aout]')
    open(os.path.join(d, 'fc.txt'), 'w').write(';\n'.join(fc)); out = os.path.join(W, 'clips', cid + '.mp4')
    run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-filter_complex_script', os.path.join(d, 'fc.txt'), '-map', '[vout]', '-map', '[aout]', '-t', f'{total:.3f}', '-c:v', 'libx264', '-preset', 'fast', '-crf', '19',
         '-pix_fmt', 'yuv420p', '-r', '24', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
    print(cid, f'{total:.1f}s', n, 'pieces', flush=True)
with ThreadPoolExecutor(2) as ex: list(ex.map(make, [c for c in CLIPS if not ONLY or c[0] in ONLY]))

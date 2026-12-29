"""Dead Legs EP4 clips, 9:16. python3 build_clips.py <workdir> [clip ids]
Jamie on top (photos and cards play over him), white title band in the middle, Luke below. NO burned-in captions (P291).
clips.json: id, title, red word, ranges (recording seconds), media over the top half (source, label, recording second, seconds).
Every piece is cut to an exact number of frames and the sound to the same frames, so nothing drifts."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]; ONLY = sys.argv[2:]; PLAN = os.environ.get('PLAN'); sys.argv = sys.argv[:2]
from build_yt import tighten
from sound import cut, master
CLIPS = json.load(open(os.path.join(HERE, 'clips.json'))); CRED = json.load(open(os.path.join(HERE, 'photos', 'credits.json')))
FONT = os.path.join(HERE, '..', '..', 'fonts-ttf', 'Anton-Regular.ttf'); os.makedirs(os.path.join(W, 'clips'), exist_ok=True)
run = lambda c: subprocess.run(c, check=True); esc = lambda s: s.replace("'", '\u2019').replace(':', '\\:').replace(',', '\\,').replace('%', '\\%')


def make(c):
    cid = c['id']; keep = tighten(c['ranges'], gap=.4, lead=.1, tail=.14); n = len(keep); total = sum(y - x for x, y in keep); keep_max = max(y for _, y in keep)

    def remap(t):
        k = round(t * 24); acc = 0
        for x, y in keep:   # ranges can run out of order (C2, C3): find the piece that holds k, else the next piece after a trimmed pause
            if x <= k < y: return (acc + k - x) / 24
            acc += y - x
        return remap((k + 1) / 24) if k < keep_max else acc / 24
    print(cid, f'{total / 24:.1f}s', n, 'pieces', flush=True)
    if PLAN: return
    d = os.path.join(W, 'clips', cid); os.makedirs(d, exist_ok=True); band = os.path.join(d, 'band.png')
    enc = lambda s: s.replace(' / ', '|').replace(' ', '%20').replace("'", '%27').replace('?', '%3F')
    url = 'file://' + os.path.join(HERE, 'band.html') + '?t=' + enc(c['title']) + '&r=' + enc(c['red'])
    run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:340}}}});
await p.goto({json.dumps(url)});await p.waitForFunction('document.title==="ready"');await p.screenshot({{path:{json.dumps(band)}}});await b.close();}})()"""])
    inp = []; fc = []
    for i, (x, y) in enumerate(keep):
        inp += ['-ss', f'{x / 24:.4f}', '-t', f'{(y - x) / 24 + .3:.4f}', '-i', os.path.join(W, 'master.mp4')]
        fc.append(f'[{i}:v]fps=24,trim=end_frame={y - x},setpts=N/24/TB[w{i}]')
    fc.append(''.join(f'[w{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[cv]')
    fc.append('[cv]split[l][r];[r]crop=960:702:960:215,colorbalance=rm=-.02:bm=-.05:rh=.01:bh=-.03,eq=contrast=1.06:gamma=.97,scale=1080:790[top0];[l]crop=960:702:0:120,eq=gamma=1.12:saturation=1.05,scale=1080:790[bot]')
    inp += ['-loop', '1', '-framerate', '24', '-i', band]; last = 'top0'
    for k, (src, label, at, dur) in enumerate(c['media']):
        j = n + 1 + k; ts = 0 if at == 0 else remap(at); dur = min(dur, total / 24 - ts)
        if src.startswith('v:'):
            v, ss = src[2:].split('@'); inp += ['-ss', ss, '-t', f'{dur}', '-i', os.path.join(W, '..', 'ep3', 'new', v + '.mp4')]
            f = f"fps=24,crop=1080:790:0:490,drawtext=fontfile={FONT}:text='{esc(label)}':fontsize=54:fontcolor=black:box=1:boxcolor=white:boxborderw=16:x=50:y=690"
        elif src.startswith('p:'):
            inp += ['-loop', '1', '-framerate', '24', '-t', f'{dur}', '-i', os.path.join(HERE, 'photos', src[2:] + '.jpg')]; cr = CRED[src[2:]]
            f = (f"scale=1188:869:force_original_aspect_ratio=increase,crop=1188:869,zoompan=z='1.02+0.0008*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x790:fps=24,"
                 f"drawtext=fontfile={FONT}:text='{esc(label)}':fontsize=60:fontcolor=black:box=1:boxcolor=white:boxborderw=18:x=50:y=640")
            if 'NOT LICENSED' in cr['licence'] or 'Creative' in cr['licence']: f += f",drawtext=fontfile={FONT}:text='Photo {esc(cr['source'] if 'NOT' in cr['licence'] else 'Shever CC BY 2.0')}':fontsize=24:fontcolor=white:shadowx=2:shadowy=2:x=w-tw-30:y=24"
        else:
            inp += ['-framerate', '24', '-i', os.path.join(W, 'frames1080', src[2:], 'f%05d.png')]; f = 'format=rgb24,scale=1404:790,crop=1080:790' if label == 'zoom' else 'format=rgb24,scale=1080:-2,pad=1080:790:0:(oh-ih)/2:white'
        fc.append(f"[{j}:v]{f},setsar=1,format=yuv420p,setpts=PTS-STARTPTS+{ts:.4f}/TB[p{k}];[{last}][p{k}]overlay=0:0:enable='between(t,{ts:.3f},{ts + dur - .02:.3f})':eof_action=pass[tv{k}]"); last = f'tv{k}'
    fc.append(f'color=c=white:s=1080x1920:r=24:d={total / 24:.3f}[bg];[bg][{last}]overlay=0:0[b1x];[b1x][{n}:v]overlay=0:790:shortest=1[b2x];[b2x][bot]overlay=0:1130[vout]')
    open(os.path.join(d, 'fc.txt'), 'w').write(';\n'.join(fc)); wav = os.path.join(d, 'sound.wav')
    x, _ = sf.read(os.path.join(W, 'clean.wav'), dtype='float32'); master(cut(x, keep), wav); del x
    run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-i', wav, '-filter_complex_script', os.path.join(d, 'fc.txt'), '-map', '[vout]', '-map', f"{n + 1 + len(c['media'])}:a", '-frames:v', str(total), '-c:v', 'libx264', '-preset', 'fast', '-crf', '20',
         '-pix_fmt', 'yuv420p', '-r', '24', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', os.path.join(W, 'clips', cid + '.mp4')])


with ThreadPoolExecutor(1 if PLAN else 2) as ex: list(ex.map(make, [c for c in CLIPS if not ONLY or c['id'] in ONLY]))

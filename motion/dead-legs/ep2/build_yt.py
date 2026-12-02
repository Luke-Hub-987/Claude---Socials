"""Dead Legs EP2 YouTube cut. python3 build_yt.py <workdir>
<workdir>: master.mp4 (Riverside grid export 1920x1080, 24 fps, -14 LUFS), words.json (faster-whisper words),
frames1080/<scene>/f%05d.png (SCALE=1 node render-anim.js). Times are recording seconds, set from the word timings.
Cold open -> DEAD LEGS bumper -> body (cards, chapter tags, punch-ins, gaps over 1 s cut to 0.35 s), vote card over the last 7 s.
Writes plan.json, chapters.txt and yt.mp4 in <workdir>."""
import json, os, subprocess, sys
W = sys.argv[1]; F = os.path.join(W, 'frames1080')
RESUME = os.environ.get('RESUME')  # skip any step whose output already exists
def run(cmd):
    if RESUME and cmd[-1].endswith('.mp4') and cmd[-1] != os.path.join(W, 'yt.mp4') and os.path.exists(cmd[-1]): return
    subprocess.run(cmd, check=True)
words = [w for s in json.load(open(os.path.join(W, 'words.json'))) for w in s['words']]

BODY = (57.9, 1984.3)
CUTS = [(317.6, 362.9),    # Luke's pros-and-Carmo question, the long pause, and its answer (Luke, 2 Dec: take it out)
        (783.5, 839.6),    # hunting for a Hyrox-simulation website
        (1408.0, 1460.1)]  # aside about a person's build, off topic
COLD = (275.0, 285.4)      # "...you can only go as far as your competition will let you go"
SHARE = (1203.0, 1407.0)   # Luke's screen share: no punch-ins
CARDS = {'tiles': 58.6, 'wedding': 74.0, 'byformat': 193.8, 'onemore': 276.0, 'sleep5': 395.6, 'dublin': 544.2,
         'kit': 630.6, 'hyrox': 693.5, 'hurts': 945.0, 'athx': 1000.3, 'runrow': 1045.6, 'pairs': 1242.8,
         'reps': 1601.8, 'lunge': 1751.5, 'guesses': 1918.5, 'vote': BODY[1] - 7.2,
         'p_dublin': 563.6, 'p_hyroxrow': 702.0, 'p_deadlift': 1011.3, 'p_lunges': 1705.0, 'p_sled': 1725.2, 'p_glenmalure': 1816.0}
CHAPS = [(1, 64.2), (2, 121.5), (3, 282.2), (4, 530.7), (5, 585.3), (6, 689.5), (7, 886.5), (8, 972.0),
         (9, 1208.0), (10, 1487.9), (11, 1690.2), (12, 1810.2), (13, 1941.3)]
CHAPNAMES = ['Four races, and a wedding', 'The backyard ultra', 'Why you can only go as far as your competition lets you',
             'The marathon (and the Dublin ballot)', "Jamie's worst marathon: Connemara", 'Hyrox: the real thing vs gym simulations',
             'Hyrox or a marathon: which hurts more?', 'ATHX explained', 'The ATHX leaderboard: 950 kg', 'Getting stronger with no spotter',
             'Why runners do well in Hyrox', 'Your guesses for my Art O\'Neill finish', 'Christmas, and training through it']

coarse = []; a = BODY[0]
for x, y in CUTS: coarse.append((a, x)); a = y
coarse.append((a, BODY[1]))
# fine keep: inside the coarse segments, gaps over 1.0 s between words come down to 0.35 s
fine = []
for x, y in coarse:
    ws = [w for w in words if w['s'] >= x and w['e'] <= y]
    a = x
    for p, q in zip(ws, ws[1:]):
        if q['s'] - p['e'] > 1.0:
            fine.append((a, p['e'] + 0.17)); a = q['s'] - 0.18
    fine.append((a, y))
def rec2final(t, body_offset):
    acc = 0
    for x, y in fine:
        if t < x: return body_offset + acc
        if t <= y: return body_offset + acc + t - x
        acc += y - x
    return body_offset + acc
# punch-ins: alternate on fine segments of 2.5 s+, never during the screen share
zoom = []; state = False
for x, y in fine:
    if y - x >= 2.5: state = not state
    if state and not (x < SHARE[1] and y > SHARE[0]): zoom.append((round(x, 3), round(y, 3)))

# pass A: graphics on the master's own clock, then the 3 coarse pieces back to back
dur = lambda s: len(os.listdir(os.path.join(F, s))) / 24
layers = [(f'chap{n}', t) for n, t in CHAPS] + sorted(CARDS.items(), key=lambda kv: kv[1])
ins = ['-i', os.path.join(W, 'master.mp4')]
fc = ["[0:v]split[base][zs];[zs]crop=w=iw/1.12:h=ih/1.12:x=(iw-ow)/2:y=0,scale=1920:1080,setsar=1[z]",
      "[base][z]overlay=enable='" + '+'.join(f'between(t,{x},{y})' for x, y in zoom) + "'[v0]"]
last = 'v0'
for i, (name, t) in enumerate(layers, 1):
    ins += ['-framerate', '24', '-i', os.path.join(F, name, 'f%05d.png')]
    fc.append(f"[{i}]format=rgba,setpts=PTS-STARTPTS+{t}/TB[l{i}];[{last}][l{i}]overlay=eof_action=pass[o{i}]"); last = f'o{i}'
n = len(coarse)
fc.append(f"[{last}]split={n}" + ''.join(f'[a{i}]' for i in range(n)) + f";[0:a]asplit={n}" + ''.join(f'[b{i}]' for i in range(n)))
for i, (x, y) in enumerate(coarse):
    fc.append(f"[a{i}]trim={x}:{y},setpts=PTS-STARTPTS[s{i}];[b{i}]atrim={x}:{y},asetpts=PTS-STARTPTS[t{i}]")
fc.append(''.join(f'[s{i}][t{i}]' for i in range(n)) + f"concat=n={n}:v=1:a=1[vo][ao]")
open(os.path.join(W, 'passA.txt'), 'w').write(';\n'.join(fc))
run(['ffmpeg', '-v', 'error', '-stats', '-y'] + ins + ['-filter_complex_script', os.path.join(W, 'passA.txt'), '-map', '[vo]', '-map', '[ao]',
     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-r', '24', '-c:a', 'aac', '-b:a', '192k', os.path.join(W, 'body-cut.mp4')])
# pass B: drop the long gaps (fine keep, mapped onto body-cut's clock)
def rec2cut(t):
    acc = 0
    for x, y in coarse:
        if x <= t <= y: return acc + t - x
        acc += y - x
sel = '+'.join(f'between(t,{rec2cut(x):.3f},{rec2cut(y):.3f})' for x, y in fine)
open(os.path.join(W, 'passB.txt'), 'w').write(f"[0:v]select='{sel}',setpts=N/FRAME_RATE/TB[v];[0:a]aselect='{sel}',asetpts=N/SR/TB[a]")
run(['ffmpeg', '-v', 'error', '-stats', '-y', '-i', os.path.join(W, 'body-cut.mp4'), '-filter_complex_script', os.path.join(W, 'passB.txt'),
     '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-r', '24', '-c:a', 'aac', '-b:a', '192k', os.path.join(W, 'body.mp4')])
# cold open + bumper + body
run(['ffmpeg', '-v', 'error', '-y', '-ss', str(COLD[0]), '-t', f'{COLD[1] - COLD[0]:.2f}', '-i', os.path.join(W, 'master.mp4'),
     '-af', 'afade=t=out:st=' + f'{COLD[1] - COLD[0] - 0.25:.2f}' + ':d=0.25', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-r', '24',
     '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-ac', '1', os.path.join(W, 'cold.mp4')])
run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', os.path.join(F, 'bumper', 'f%05d.png'), '-f', 'lavfi', '-t', '2.6',
     '-i', 'anoisesrc=color=pink:amplitude=0.5:sample_rate=44100', '-filter_complex',
     '[0:v]format=yuv420p[v];[1:a]highpass=f=300,lowpass=f=3000,afade=t=in:d=0.35,afade=t=out:st=0.4:d=0.9,volume=0.35[a]',
     '-map', '[v]', '-map', '[a]', '-t', '2.6', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-r', '24', '-c:a', 'aac', '-b:a', '192k',
     '-ar', '44100', '-ac', '1', os.path.join(W, 'bumper.mp4')])
cold_d = COLD[1] - COLD[0]; head = cold_d + 2.6
run(['ffmpeg', '-v', 'error', '-stats', '-y', '-i', os.path.join(W, 'cold.mp4'), '-i', os.path.join(W, 'bumper.mp4'), '-i', os.path.join(W, 'body.mp4'),
     '-filter_complex', '[2:a]aresample=44100[ba];[0:v][0:a][1:v][1:a][2:v][ba]concat=n=3:v=1:a=1[v][a0];[a0]alimiter=limit=0.84:level=false[a]',
     '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-r', '24', '-c:a', 'aac', '-b:a', '192k',
     '-movflags', '+faststart', os.path.join(W, 'yt.mp4')])
chap = ['0:00 You can only go as far as your competition lets you'] + [
    f"{int(rec2final(t, head)) // 60}:{int(rec2final(t, head)) % 60:02d} {CHAPNAMES[n - 1]}" for n, t in CHAPS]
open(os.path.join(W, 'chapters.txt'), 'w').write('\n'.join(chap) + '\n')
json.dump({'coarse': coarse, 'fine_segments': len(fine), 'zoom': len(zoom), 'cards': CARDS, 'chapters': CHAPS, 'head': head},
          open(os.path.join(W, 'plan.json'), 'w'), indent=1)
print('\n'.join(chap))

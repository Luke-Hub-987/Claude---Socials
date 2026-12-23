"""Dead Legs EP3 intro (Luke's phone recording, 23 Dec). python3 build_intro.py <workdir> <intro.mov>
Writes intro_a.mp4/.wav (before the bumper), intro_b.mp4/.wav (after it) and intro.json (their frame counts).
A: our own start-line footage from frame 1, Luke's face from 'We both wanted', race footage under 'the carbs... Jamie's legs'."""
import json, os, subprocess, sys
W, SRC = sys.argv[1:3]; FPS = 24
A = [(.70, 3.64), (4.12, 6.98), (11.44, 14.92), (15.52, 17.28), (20.88, 22.96), (23.92, 25.32), (25.5, 26.66), (27.7, 30.04), (36.74, 39.9)]; B = [(44.12, 47.2)]
V = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '24', '-video_track_timescale', '12288']
def build(name, segs, over):
    segs = [(round(a * 24), round(b * 24)) for a, b in segs]; n = sum(b - a for a, b in segs); fc = []; st = []; acc = 0
    for i, (a, b) in enumerate(segs):
        z = 1.12 if i % 2 else 1   # punch-in on alternate lines
        fc.append(f"[0:v]fps=24,trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,crop=720:404:0:437,crop=iw/{z}:ih/{z}:(iw-ow)*0.6:0,hflip,scale=1920:1080:flags=lanczos,unsharp=5:5:0.6,colorbalance=rm=-0.02:bm=0.02,setsar=1,format=yuv420p[v{i}]")
        fc.append(f"[0:a]atrim={a / 24}:{b / 24},asetpts=PTS-STARTPTS,highpass=f=80,afade=t=in:d=0.012,afade=t=out:st={(b - a) / 24 - .03}:d=0.03[a{i}]"); st.append(acc); acc += b - a
    fc.append(''.join(f'[v{i}][a{i}]' for i in range(len(segs))) + f'concat=n={len(segs)}:v=1:a=1[c][ao]'); last = 'c'; inp = ['-i', SRC]; k = 0
    for f, ss, i0, i1, lab in over:
        t0 = st[i0] / 24; t1 = (st[i1] + segs[i1][1] - segs[i1][0]) / 24
        inp += ['-ss', str(ss), '-i', os.path.join(W, f), '-framerate', '24', '-i', os.path.join(W, 'frames1080', lab, 'f%05d.png')]
        fc.append(f"[{k + 1}:v]fps=24,setpts=PTS-STARTPTS+{t0}/TB[o{k}];[{last}][o{k}]overlay=enable='between(t,{t0},{t1 - .02})':eof_action=pass[x{k}];[{k + 2}]setpts=PTS+{t0}/TB[l{k}];[x{k}][l{k}]overlay=eof_action=pass[y{k}]"); last = f'y{k}'; k += 2
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-filter_complex', ';'.join(fc), '-map', f'[{last}]', '-frames:v', str(n)] + V + [os.path.join(W, name + '.mp4'), '-map', '[ao]', '-ac', '1', '-ar', '48000', os.path.join(W, name + '.wav')], check=True)
    return n
na = build('intro_a', A, [('new/reveal16.mp4', 1.2, 0, 1, 'lab_noidea'), ('new/race16.mp4', 3.15, 5, 7, 'lab_race')]); nb = build('intro_b', B, [])
json.dump([na, nb], open(os.path.join(W, 'intro.json'), 'w')); print('intro', na / 24, nb / 24)

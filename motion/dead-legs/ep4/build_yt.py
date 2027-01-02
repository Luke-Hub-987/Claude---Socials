"""Dead Legs EP4 YouTube and Spotify cut. python3 build_yt.py <workdir> [plan]   ("plan" = work out the edit, render nothing)
<workdir>: master.mp4 (Riverside grid), clean.wav (its sound, echo off, same clock, 48 kHz mono), rms.json (dB per 50 ms of a48.wav), frames1080/<scene>/f%05d.png.
Cold open -> bumper -> body. Everything is cut on whole 24 fps frames and the sound on the same frames, so the two can't drift.
edit.json holds the edit in recording seconds: cold, body, cuts, cards, chapters."""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]; PLAN = 'plan' in sys.argv; FPS = 24; SR = 48000; SPF = SR // FPS; BUMP = 62
F = os.path.join(W, 'frames1080'); M = os.path.join(W, 'master.mp4'); E = json.load(open(os.path.join(HERE, 'edit.json'))); rms = json.load(open(os.path.join(W, 'rms.json')))
q = lambda t: round(t * FPS)


def tighten(ranges, gap=.55, lead=.14, tail=.2, db=-38):
    """cut every pause longer than gap, on the sound level (word timings stretch over silence)"""
    fine = []
    for x, y in ranges:
        a = x; r = int(x * 20) + 1; end = int(y * 20)
        while r < end:
            if rms[r] >= db: r += 1; continue
            e = r
            while e < end and rms[e] < db: e += 1
            if (e - r) / 20 > gap: fine.append((q(a), q(r / 20 + tail))); a = e / 20 - lead
            r = e
        fine.append((q(a), q(y)))
    return [f for f in fine if f[1] > f[0]]


if __name__ == '__main__':
    coarse = []; a = E['body'][0]
    for x, y, _ in sorted(E['cuts']): assert x >= a, (x, a); coarse.append((a, x)); a = y
    coarse.append((a, E['body'][1])); fine = tighten(coarse); cold = tighten(E['cold']); NC = sum(y - x for x, y in cold); head = NC + BUMP
    iw = os.path.join(W, 'intro', 'intro.wav'); INTRO = len(sf.read(iw)[0]) // SPF if os.path.exists(iw) else 0   # Luke's intro goes in after the bumper (intro.py); episode.wav never holds it
    assert all(p[1] <= n[0] for p, n in zip(fine, fine[1:]))

    def out(t):
        k = q(t); acc = 0
        for x, y in fine:
            if k < x: return acc
            if k < y: return acc + k - x
            acc += y - x
        return acc
    total = sum(y - x for x, y in fine)
    layers = [(f'chap{i+1}', out(c[0])) for i, c in enumerate(E['chapters'])] + [(n, out(t)) for n, t in E['cards']]
    layers = [(n, s, len(os.listdir(os.path.join(F, n)))) for n, s in layers]; layers = [(n, (total - L if n == 'vote' else s), L) for n, s, L in layers]
    full = sorted([l for l in layers if not l[0].startswith('chap')], key=lambda l: l[1])
    for p, n in zip(full, full[1:]):
        if p[1] + p[2] > n[1]: print('CARD OVERLAP', p, n)
    mmss = lambda f: f"{f // FPS // 60}:{f // FPS % 60:02d}"
    chap = ['0:00 ' + E['open_name']] + [f"{mmss(head + INTRO + out(t))} {n}" for t, n in E['chapters']]
    open(os.path.join(W, 'chapters.txt'), 'w').write('\n'.join(chap) + '\n')
    print('\n'.join(chap)); print('final', mmss(head + INTRO + total), '| pieces', len(fine), '| pauses out', round((sum(y - x for x, y in coarse) - total / FPS)), 's | cold', NC / FPS)
    for n, s, L in full: print('  ', mmss(head + s), n)
    if PLAN: sys.exit()
    # Luke's room is dark, Jamie's camera is pink and flat: a light lift on the left, a bit of contrast on the right
    GRADE = 'split[g0][g1];[g1]crop=960:1080:960:0,colorbalance=rm=-.02:bm=-.05:rh=.01:bh=-.03,eq=contrast=1.06:gamma=.97[g2];[g0]eq=gamma=1.12:saturation=1.05[g3];[g3][g2]overlay=960:0,'
    V = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-video_track_timescale', '12288']
    run = lambda c: subprocess.run(c, check=True)
    chunks = [(f'cold{i}', 0, tighten([r])) for i, r in enumerate(E['cold'])]; NCH = len(chunks); cur = []; acc = start = 0
    for s in fine:
        cur.append(s); acc += s[1] - s[0]
        if acc - start > 100 * FPS and not any(l[1] < acc < l[1] + l[2] for l in layers): chunks.append((f'{len(chunks) - NCH + 1:02d}', start, cur)); cur = []; start = acc
    if cur: chunks.append((f'{len(chunks) - NCH + 1:02d}', start, cur))

    def chunk(c):
        name, st, segs = c; o = os.path.join(W, f'chunk-{name}.mp4'); base = segs[0][0]; n = sum(y - x for x, y in segs)
        if os.environ.get('RESUME') and os.path.exists(o): return o
        ins = ['-ss', f'{base / FPS:.4f}', '-t', f'{(segs[-1][1] - base) / FPS + .5:.3f}', '-i', M]; sel = '+'.join(f'between(n,{x - base},{y - 1 - base})' for x, y in segs); z = []; p = 0
        for k, (x, y) in enumerate(segs):   # punch-in on alternate cuts, and every 14 s inside a long stretch
            L = y - x; step = 14 * FPS
            for j in range(0, L, step):
                if (k + j // step) % 2: z.append((p + j, p + min(L, j + step) - 1))
            p += L
        fc = [f"[0:v]fps={FPS},select='{sel}',setpts=N/{FPS}/TB,{GRADE}split[b][s];[s]crop=iw/1.1:ih/1.1:(iw-ow)/2:(ih-oh)*0.45,scale=1920:1080,setsar=1[z];[b][z]overlay=enable='" + ('+'.join(f'between(n,{x},{y})' for x, y in z) or '0') + "'[v0]"]; last = 'v0'; k = 0
        for nm, s, L in sorted(layers, key=lambda l: (not l[0].startswith('chap'), l[1])):
            if not name.startswith('cold') and st <= s < st + n:
                k += 1; ins += ['-framerate', str(FPS), '-i', os.path.join(F, nm, 'f%05d.png')]
                fc.append(f"[{k}]format=rgba,setpts=PTS+{(s - st) / FPS:.5f}/TB[l{k}];[{last}][l{k}]overlay=eof_action=pass[o{k}]"); last = f'o{k}'
        open(o + '.txt', 'w').write(';\n'.join(fc))
        run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex_script', o + '.txt', '-map', f'[{last}]', '-frames:v', str(n), '-threads', '2'] + V + [o]); print('chunk', name, flush=True); return o
    bump = os.path.join(W, 'bumper.mp4'); run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', os.path.join(F, 'bumper', 'f%05d.png'), '-frames:v', str(BUMP), '-vf', 'format=yuv420p,setsar=1'] + V + [bump])
    if os.environ.get('SOUND') != 'only':
        with ThreadPoolExecutor(3) as ex: vs = list(ex.map(chunk, chunks))
        open(os.path.join(W, 'list.txt'), 'w').write(''.join(f"file '{v}'\n" for v in vs[:NCH] + [bump] + vs[NCH:]))
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(W, 'list.txt'), '-c', 'copy', os.path.join(W, 'picture.mp4')])
    x, sr = sf.read(os.path.join(W, 'clean.wav'), dtype='float32'); assert sr == SR and x.ndim == 1
    from sound import cut, master
    hiss = np.convolve(np.random.default_rng(1).normal(0, 1, BUMP * SPF), np.ones(24) / 24, 'same'); t = np.arange(len(hiss)) / SR; hiss *= np.clip(t / .3, 0, 1) * np.clip((1.3 - t) / .9, 0, 1) * .05 / abs(hiss).max()
    y = np.concatenate([cut(x, cold), hiss.astype('f4'), cut(x, fine)]); assert len(y) == (head + total) * SPF
    wav = os.path.join(W, 'episode.wav'); master(y, wav)
    os.makedirs(os.path.join(W, 'out'), exist_ok=True)
    run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-c:a', 'libmp3lame', '-b:a', '160k', '-metadata', 'title=Dead Legs EP4', '-metadata', 'artist=Dead Legs', os.path.join(W, 'out', 'dead-legs-ep4-spotify.mp3')])
    if os.path.exists(os.path.join(W, 'picture.mp4')):
        run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(W, 'picture.mp4'), '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', os.path.join(W, 'out', 'dead-legs-ep4-youtube.mp4')])

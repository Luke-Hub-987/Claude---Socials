"""Dead Legs EP2 YouTube cut. python3 build_yt.py <workdir>
<workdir>: master.mp4 (Riverside grid export 1920x1080, 24 fps, -14 LUFS), words.json, frames/<scene>/f%05d.png (render-anim.js).
Cold open -> DEAD LEGS bumper -> body (cards, chapter tags, punch-in zooms, gaps over 0.8 s cut to 0.3 s) with the vote card at the end.
Writes plan.json (every time used) and yt.mp4."""
import json, os, re, subprocess, sys
W = sys.argv[1]; F = os.path.join(W, 'frames')
words = [w for s in json.load(open(os.path.join(W, 'words.json'))) for w in s['words']]
norm = lambda x: re.sub(r"[^a-z0-9']", '', x.lower())
WN = [norm(w['w']) for w in words]
def find(phrase, after=0.0):
    """time of the first word of phrase (whisper words), searching from `after` seconds"""
    p = [norm(x) for x in phrase.split()]
    for i in range(len(words) - len(p)):
        if words[i]['s'] >= after and WN[i:i + len(p)] == p: return words[i]['s']
    raise SystemExit(f'phrase not found: {phrase!r} after {after}')
def end_of(phrase, after=0.0):
    p = phrase.split(); t = find(phrase, after)
    i = next(k for k, w in enumerate(words) if w['s'] == t)
    return words[i + len(p) - 1]['e']
def run(cmd): subprocess.run(cmd, check=True)

# ---- the cut (recording seconds) ----
BODY_START = find('four races', 55) - 0.25
BODY_END = end_of('terrible six months', 1900) + 0.6
CUTS = [(find('is there a website', 760) - 0.2, find('anytime you\'ve done it', 790) - 0.15),   # Hyrox-sim website hunt
        (find('the ali martin', 1380) - 0.2, find('fell across this', 1430) - 0.6)]             # off-topic aside about a person
COLD = (find('he has to complete the last loop', 270) - 0.15, end_of('your competition will let you go', 270) + 0.3)
coarse = []; a = BODY_START
for x, y in CUTS: coarse.append((a, x)); a = y
coarse.append((a, BODY_END))

# ---- cards at the moment they're said (recording seconds) ----
CARDS = {
  'tiles':   find('four races', 55) + 0.3,
  'wedding': find('getting married', 60) + 0.2,
  'byformat':find('six point seven kilometer', 170) - 0.3,
  'onemore': find('he has to complete the last loop', 270) + 0.5,
  'sleep5':  find('run run for fifty five minutes', 380) if 'run run' else 0,
  'dublin':  find("didn't get into dublin", 520) - 0.2,
  'kit':     find('pack of jellies', 600) - 5.9,
  'hyrox':   find('high rocks as well', 680) + 0.6 if False else None,
  'hurts':   find('definitely harder than a half marathon', 900) - 0.3,
  'athx':    find('three different pillars', 960) - 0.4,
  'runrow':  find('twenty two minutes', 1030) - 0.2,
  'pairs':   find('nine hundred and fifty', 1230) - 0.3,
  'reps':    find('three sets of five', 1590) - 0.5,
  'lunge':   find('single head lunge', 1730) - 0.6 if False else None,
  'guesses': find('fifteenth', 1880) - 1.0,
}
open(os.path.join(W, 'cards_raw.json'), 'w').write(json.dumps(CARDS))

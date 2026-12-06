import json, re, os
def load(W):
    T = json.load(open(os.path.join(W, 'transcript.json'))); words = [w for s in T for w in s['words']]
    keep = json.load(open(os.path.join(W, 'keep.json')))
    offs, acc = [], 0
    for a, b in keep: offs.append(acc); acc += b - a
    def remap(x):   # works when keep is reordered (5 Dec noon plate): find the range, else the next range in raw time
        for (a, b), o in zip(keep, offs):
            if a <= x <= b: return o + (x - a)
        nxt = [(a, o) for (a, b), o in zip(keep, offs) if a > x]
        return min(nxt)[1] if nxt else acc
    norm = [re.sub(r'[^a-z0-9]', '', w['w'].lower()) for w in words]
    def at(phrase, end=False):
        toks = [re.sub(r'[^a-z0-9]', '', x) for x in phrase.lower().split()]
        for i in range(len(norm)):
            if norm[i:i + len(toks)] == toks: return remap(words[i + len(toks) - 1]['e'] if end else words[i]['s'])
        raise SystemExit('not found: ' + phrase)
    return words, keep, remap, at, sum(b - a for a, b in keep)

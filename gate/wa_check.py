#!/usr/bin/env python3
"""Working Athlete OS (rules/working-athlete-cashvertising-os.md, Luke 7 Dec): the mechanical half of the 4-question gate.
Advisory only, never blocks. python3 gate/wa_check.py <file>
Reads front matter `format: A|B|C` and `ost:`; spoken lines are the paragraphs in straight double quotes."""
import re, sys
RANGE = {'A': (110, 145), 'B': (140, 170), 'C': (140, 180)}
def syll(w):
    w = re.sub(r'[^a-z]', '', w.lower())
    if not w: return 0
    if len(w) <= 3: return 1
    w = re.sub(r'(?:[^laeiouy]es|ed|[^laeiouy]e)$', '', w); w = re.sub(r'^y', '', w)
    return max(1, len(re.findall(r'[aeiouy]{1,2}', w)))
s = open(sys.argv[1], encoding='utf-8').read()
fm = dict(re.findall(r'^(\w+):\s*(.+)$', s.split('\n---', 2)[0] if s.startswith('---') else '', re.M))
fmt = (fm.get('format') or 'A').strip()[0].upper(); ost = (fm.get('ost') or '').strip()
spoken = ' '.join(re.findall(r'^"(.+)"\s*$', s, re.M))
words = re.findall(r"[A-Za-z0-9'’:]+", spoken); sents = [x for x in re.split(r'(?<=[.!?])\s+', spoken) if x.strip()]
out = []
if ost:
    n = len(ost.split()); caps = sum(1 for w in ost.split() if w.isupper() and len(w) > 1)
    out.append(('OST 5 to 8 words', 5 <= n <= 8, f'{n} words: {ost}'))
    out.append(('OST sentence case', caps <= 1, f'{caps} ALL-CAPS words'))
else:
    out.append(('OST present', False, 'no `ost:` in the front matter'))
lo, hi = RANGE.get(fmt, RANGE['A'])
out.append((f'Format {fmt} length {lo} to {hi} words', lo <= len(words) <= hi, f'{len(words)} words'))
avg = len(words) / max(1, len(sents)); out.append(('Average sentence about 11 words', avg <= 13, f'{avg:.1f}'))
one = sum(1 for w in words if syll(w) == 1) / max(1, len(words)); out.append(('70 to 80% one-syllable words', one >= 0.68, f'{one:.0%}'))
punch = sum(1 for x in sents if 2 <= len(x.split()) <= 5); out.append(('At least one 2 to 5 word punch', punch >= 1, f'{punch}'))
for name, ok, d in out: print(f"  {'ok  ' if ok else 'LOOK'}  {name}: {d}")
print('  Judgement (not measured): LF8 hit in the OST, a mental movie in the first 2 sentences, the world signal.')

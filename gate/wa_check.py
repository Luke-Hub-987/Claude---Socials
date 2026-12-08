#!/usr/bin/env python3
"""Working Athlete OS (rules/working-athlete-cashvertising-os.md): the mechanical half of the gate.
Advisory only, never blocks. python3 gate/wa_check.py <file>

Reads front matter: format (A|B|C), ost, frame1, props_from, caption, pinned.
Spoken lines are the paragraphs in straight double quotes.
P283 (Luke, 8 Dec, batch 1 lessons): 80 to 105 words for every format; proven open-loop
OSTs; no "In one study"; no brand in frame one, props from 7 s; a 2-sentence sport-keyword
caption and a 1-line pinned comment."""
import re, sys

WORDS = (80, 105)
BRANDS = r"fulfil|kellogg|squares|lucozade|maynards|bassetts|tayto|guinness|tesco|supervalu|dunnes|lidl|aldi|centra|spar|innocent|myprotein|grenade|nature valley|flahavan|cadbury|mars|snickers|coca|pepsi|red bull|monster|sis\b|maurten|high5|torq|garmin|nike|adidas|hyrox logo|logo|packshot|wrapper|branded"
KEYWORDS = r"gaa|sunday league|club rugby|rugby|hyrox|marathon|half marathon|half-time|parkrun|5-a-side|football|hurling|camogie|lgfa|training|match|long run|kick-off"
OST_OK = [r"^where\b.*\bactually\b", r"^where\b.*\bgoes wrong\b", r"^what to eat (before|when|if)\b", r"^what to do (if|when)\b"]


def syll(w):
    w = re.sub(r'[^a-z]', '', w.lower())
    if not w: return 0
    if len(w) <= 3: return 1
    w = re.sub(r'(?:[^laeiouy]es|ed|[^laeiouy]e)$', '', w); w = re.sub(r'^y', '', w)
    return max(1, len(re.findall(r'[aeiouy]{1,2}', w)))


s = open(sys.argv[1], encoding='utf-8').read()
fm = dict(re.findall(r'^(\w+):\s*(.+)$', s.split('\n---', 2)[0] if s.startswith('---') else '', re.M))
ost = (fm.get('ost') or '').strip()
lines = re.findall(r'^"(.+)"\s*$', s, re.M)
spoken = ' '.join(lines)
words = re.findall(r"[A-Za-z0-9'’:.%]+", spoken); sents = [x for x in re.split(r'(?<=[.!?])\s+', spoken) if x.strip()]
out = []
if ost:
    n = len(ost.split()); caps = sum(1 for w in ost.split() if w.isupper() and len(w) > 1)
    out.append(('OST 5 to 8 words', 5 <= n <= 8, f'{n} words: {ost}'))
    out.append(('OST sentence case', caps <= 1, f'{caps} ALL-CAPS words'))
    ok = any(re.search(p, ost.lower()) for p in OST_OK)
    out.append(('OST is a proven open loop (Where... actually / goes wrong / What to eat before / What to do if)', ok,
                'soft "Why..." OST' if ost.lower().startswith('why') else ost))
else:
    out.append(('OST present', False, 'no `ost:` in the front matter'))
out.append((f'{WORDS[0]} to {WORDS[1]} words (26 to 33 s)', WORDS[0] <= len(words) <= WORDS[1], f'{len(words)} words'))
first = ' '.join(lines[:1]).split()
out.append(('Line one is the disaster in 15 to 20 words', 12 <= len(first) <= 21, f'{len(first)} words'))
study = re.findall(r"\b(in one study|a study|studies show|research shows|researchers found|scientists found)\b", spoken, re.I)
out.append(('No "In one study" talk', not study, ', '.join(study) or 'none'))
tail = re.findall(r"\b(give us a follow|follow for more|have a good one|let us know in the comments)\b", ' '.join(lines[-1:]), re.I)
out.append(('Ends on the punchline, no polite tail', not tail, ', '.join(tail) or 'clean'))
f1 = fm.get('frame1', '')
brand = re.findall(BRANDS, f1, re.I) if f1 else []
out.append(('Frame one: raw photo, no brand or logo', bool(f1) and not brand, (', '.join(sorted(set(b.lower() for b in brand))) or f1[:60]) if f1 else 'no `frame1:`'))
try:
    pf = float(re.findall(r'[\d.]+', fm.get('props_from', ''))[0])
except IndexError:
    pf = None
out.append(('Props enter at 7 s or later', pf is None and 'none' in fm.get('props_from', 'none').lower() or (pf is not None and pf >= 7),
            fm.get('props_from', 'no `props_from:`')))
cap = fm.get('caption', '')
csent = len([x for x in re.split(r'(?<=[.!?])\s+', cap) if x.strip()])
kw = sorted(set(k.lower() for k in re.findall(KEYWORDS, cap, re.I)))
out.append(('Caption: 2 sentences with sport keywords', csent == 2 and len(kw) >= 2, f'{csent} sentences; keywords: {", ".join(kw) or "none"}'))
pin = fm.get('pinned', '')
out.append(('Pinned comment: one line', bool(pin) and len(pin.split()) <= 16, pin or 'no `pinned:`'))
avg = len(words) / max(1, len(sents)); out.append(('Average sentence about 11 words', avg <= 13, f'{avg:.1f}'))
one = sum(1 for w in words if syll(w) == 1) / max(1, len(words)); out.append(('70 to 80% one-syllable words', one >= 0.68, f'{one:.0%}'))
punch = sum(1 for x in sents if 2 <= len(x.split()) <= 5); out.append(('At least one 2 to 5 word punch', punch >= 1, f'{punch}'))
for name, ok, d in out: print(f"  {'ok  ' if ok else 'LOOK'}  {name}: {d}")
print('  Judgement (not measured): LF8 hit in the OST, a mental movie in line one, the world signal, the swap worth saving.')

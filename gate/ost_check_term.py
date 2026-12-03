"""Kicker + coined-term titles (Miranda Shanahan's format, P263). python3 gate/ost_check_term.py --file <candidates.md>
Each entry: '## id', then kicker:, term:, examples: (2 named, '; '), want: (LF8 #), tension:, facts:."""
import re, sys, argparse
HEDGES = r"\b(MIGHT|MAY|COULD|PERHAPS|MAYBE|SOME|PROBABLY|POSSIBLY|SEEMS?)\b"
ap = argparse.ArgumentParser(); ap.add_argument('--file', required=True); a = ap.parse_args()
txt = open(a.file).read(); bad = 0
for blk in re.split(r"\n## ", txt)[1:]:
    head, *rest = blk.split("\n"); f = {}
    for line in rest:
        m = re.match(r"(\w+):\s*(.*)", line)
        if m: f[m.group(1)] = m.group(2).strip()
    k, t = f.get('kicker', ''), f.get('term', ''); res = []
    def add(name, ok, msg): res.append((name, ok, msg))
    add("M1 two layers", bool(k and t), f"kicker '{k}' / term '{t}'")
    add("M2 kicker", k == k.upper() and 2 <= len(k.split()) <= 7 and len(k) <= 32, f"{len(k.split())} words, {len(k)} chars, capitals")
    add("M3 term", 1 <= len(t.split()) <= 5 and len(t) <= 34, f"{len(t.split())} words, {len(t)} chars (big serif line)")
    add("M4 no hedge", not re.search(HEDGES, (k + ' ' + t).upper()), "no hedge word")
    ex = [e for e in f.get('examples', '').split(';') if e.strip()]
    add("M5 two named examples", len(ex) >= 2, f"{len(ex)} examples (borrowed interest, shown on screen)")
    add("M6 want", bool(re.search(r"#[1-8]", f.get('want', ''))), f"LF8 {f.get('want','none')}")
    add("M7 tension", len(f.get('tension', '').split()) >= 5, "the scene this week")
    add("M8 facts", f.get('facts', '').lower().startswith('in hand'), f"facts: {f.get('facts','?')}")
    fails = [r for r in res if not r[1]]; bad += bool(fails)
    print(f"{head.strip()}  {k} / {t}: {'FAIL' if fails else 'PASS'}")
    for n, ok, m in res: print(f"  {'PASS' if ok else 'FAIL'}  {n:22s} {m}")
print(f"-> {'FAIL' if bad else 'PASS'} ({len(re.split(chr(10)+'## ', txt))-1} titles)")
sys.exit(1 if bad else 0)

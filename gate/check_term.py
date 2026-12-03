"""Gate for kicker + coined-term scripts (Miranda Shanahan's 7 beats, P263). python3 gate/check_term.py <file>
Files: ideas/engine-room-nutrition/YYYY-MM-DD-term-*.md. Front matter needs kicker:, term:, want:, format:.
Script: '## Script' then 7 beats, each '**[1 TERM]**'... '**[7 FORWARD]**' above a quoted paragraph."""
import re, sys, subprocess, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BEATS = ["TERM", "EXAMPLES", "MISUNDERSTANDING", "OLD WAY", "REVERSAL", "WHY", "FORWARD"]
def check(path):
    t = open(path).read(); res = []
    add = lambda n, ok, m: res.append((n, ok, m))
    fm = dict(re.findall(r"^(\w+):\s*(.+)$", t.split("---")[1], re.M)) if t.startswith("---") else {}
    for k in ("kicker", "term", "want", "format", "brief_ok"):
        add(f"T0 {k}", k in fm, fm.get(k, "missing")[:70])
    body = t.split("## Script", 1)[1].split("\n## ", 1)[0] if "## Script" in t else ""
    marks = re.findall(r"\*\*\[(\d) ([A-Z ]+)\]\*\*", body)
    add("T1 7 beats", [m[1].strip() for m in marks] == BEATS, f"{[m[1] for m in marks]}")
    paras = [p.strip().strip('"“”') for p in re.findall(r'^"(.+)"\s*$', body, re.M)]
    spoken = " ".join(paras); n = len(re.findall(r"[\w'’-]+", spoken))
    add("T2 length", 110 <= n <= 175, f"{n} words (110 to 175, about 40 to 60 s)")
    term = fm.get("term", "").lower().replace("'", "").replace("’", "")
    first = paras[0].lower().replace("'", "").replace("’", "") if paras else ""
    add("T3 term in line one", bool(term) and term.split()[0] in first, f"line one: {paras[0][:70] if paras else ''}")
    ask = [i for i, p in enumerate(paras) if re.search(r"\bcomment\b|\bemail\b|link in (the )?bio|send this", p, re.I)]
    add("T4 ask last only", all(i >= len(paras) - 1 for i in ask) and bool(ask), f"asks in paragraphs {ask} of {len(paras)}")
    add("T5 facts table", "## Facts check" in t and t.count("| Pass") + t.count("|Pass") >= 2, "facts table with sources")
    dated = re.findall(r"\b(this weekend|tomorrow|tonight)\b", spoken, re.I)
    add("T6 no dated words", not dated, f"{dated}" if dated else "none")
    long = [s for s in re.split(r"(?<=[.!?])\s+", spoken) if len(s.split()) > 26]
    add("T7 sentence length", not long, f"{len(long)} sentences over 26 words")
    hz = subprocess.run([sys.executable, os.path.join(ROOT, ".claude/skills/humanizer/check.py"), path], capture_output=True, text=True).stdout
    flags = re.search(r"(\d+) flags?", hz); nf = int(flags.group(1)) if flags else 0
    add("T8 humanizer", nf == 0, f"{nf} flags")
    ost = subprocess.run([sys.executable, os.path.join(ROOT, "gate/ost_check_term.py"), "--file", "/dev/stdin"], input=f"# x\n\n## t\nkicker: {fm.get('kicker','')}\nterm: {fm.get('term','')}\nexamples: {fm.get('examples','')}\nwant: {fm.get('want','')}\ntension: {fm.get('tension','')}\nfacts: {fm.get('facts','')}\n", capture_output=True, text=True).stdout
    add("T9 title check", "-> PASS" in ost, "ost_check_term " + ("PASS" if "-> PASS" in ost else "FAIL"))
    bad = [r for r in res if not r[1]]
    print(f"== {os.path.basename(path)}: {'FAIL' if bad else 'PASS'}")
    for nme, ok, m in res: print(f"  {'PASS' if ok else 'FAIL'}  {nme:22s} {m}")
    return not bad
if __name__ == "__main__":
    ok = all([check(p) for p in sys.argv[1:]]); sys.exit(0 if ok else 1)

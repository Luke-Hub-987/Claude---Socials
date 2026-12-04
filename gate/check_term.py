"""Gate for kicker + coined-term scripts (Miranda Shanahan's 7 beats, P263). python3 gate/check_term.py <file>
Files: ideas/engine-room-nutrition/YYYY-MM-DD-term-*.md. Front matter needs title: (3-line white band, passes ost_check.py), red:, frame_one: (Luke alone), term:, want:, format:. Row 35, 4 Dec: a borrowed format keeps our first 3 seconds.
Script: '## Script' then 7 beats, each '**[1 TERM]**'... '**[7 FORWARD]**' above a quoted paragraph."""
import re, sys, subprocess, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BEATS = ["TERM", "EXAMPLES", "MISUNDERSTANDING", "OLD WAY", "REVERSAL", "WHY", "FORWARD"]
def check(path):
    t = open(path).read(); res = []
    add = lambda n, ok, m: res.append((n, ok, m))
    fm = dict(re.findall(r"^(\w+):\s*(.+)$", t.split("---")[1], re.M)) if t.startswith("---") else {}
    for k in ("title", "red", "frame_one", "term", "want", "format", "brief_ok"):
        add(f"T0 {k}", k in fm, fm.get(k, "missing")[:70])
    body = t.split("## Script", 1)[1].split("\n## ", 1)[0] if "## Script" in t else ""
    marks = re.findall(r"\*\*\[(\d) ([A-Z ]+)\]\*\*", body)
    add("T1 7 beats", [m[1].strip() for m in marks] == BEATS, f"{[m[1] for m in marks]}")
    paras = [p.strip().strip('"“”') for p in re.findall(r'^"(.+)"\s*$', body, re.M)]
    spoken = " ".join(paras); n = len(re.findall(r"[\w'’-]+", spoken))
    add("T2 length", 110 <= n <= 175, f"{n} words (110 to 175, about 40 to 60 s)")
    term = fm.get("term", "").lower().replace("'", "").replace("’", "")
    first = paras[0].lower().replace("'", "").replace("’", "") if paras else ""
    early = " ".join(paras[:2]).lower().replace("'", "").replace("’", "")
    add("T3 term named early", bool(term) and term in early, "the coined term inside beats 1-2 (the named concept, not the title: row 35)")
    add("T10 line one is theirs", "held" in fm.get("frame_one", "").lower() or bool(re.search(r"\b(you|your|youve|youre)\b", " ".join(first.split()[:12]))), f"you/your in the first 12 words (row 30): {paras[0][:60] if paras else ''}")
    add("T11 frame one", "luke alone" in fm.get("frame_one", "").lower() or "held" in fm.get("frame_one", "").lower(), "frame_one: Luke alone with the white band for 3 s (row 22)")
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
    held = fm.get("title", "").strip().lower() == "none"
    if held: add("T9 title check", True, "held reel, no title")
    else:
        ost = subprocess.run([sys.executable, os.path.join(ROOT, "gate/ost_check.py"), fm.get("title", ""), "--red", fm.get("red", "")], capture_output=True, text=True).stdout
        ok9 = bool(ost.strip()) and not any(l.strip().startswith("FAIL") for l in ost.splitlines())
        add("T9 title check", ok9, "gate/ost_check.py on the white-band title (rows 27, 35): " + ("PASS" if ok9 else "; ".join(l.strip() for l in ost.splitlines() if "FAIL" in l)[:160]))
    bad = [r for r in res if not r[1]]
    print(f"== {os.path.basename(path)}: {'FAIL' if bad else 'PASS'}")
    for nme, ok, m in res: print(f"  {'PASS' if ok else 'FAIL'}  {nme:22s} {m}")
    return not bad
if __name__ == "__main__":
    ok = all([check(p) for p in sys.argv[1:]]); sys.exit(0 if ok else 1)

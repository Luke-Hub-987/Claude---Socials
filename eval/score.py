#!/usr/bin/env python3
"""The scorecard. A script is sent back until every line passes. usage: score.py [scripts.md] [cards.csv]
The first 3 lines come from our own numbers (test_checks.py). The rest are mistakes we've already made. Lines 1 to 3 are judged by a person and written in cards.csv; 4 to 7 are counted here."""
import csv, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); P = sys.argv[1] if len(sys.argv) > 1 else D + "/../ideas/working-athlete/2026-12-29-january-scripts.md"; K = {r["n"]: r for r in csv.DictReader(open(sys.argv[2] if len(sys.argv) > 2 else D + "/cards.csv"))}
SMALL = set("a an and at before by for from if in is it not of on or stop the to too want where while with won't don't you your actually play let few go fix running run wait walk every quit starts cut match gaa january marathon".split())
CLEVER = r"\b(pay (it|that) back|costs? you nothing|you owe|interest on|game.?changer|unlock|journey|here's the thing|secret)\b|[—–]"
bad = 0
for m in re.finditer(r"^## (\d+)\. ([^:]+): (.+?)\n(.*?)(?=^## \d+\.|\Z)", open(P).read(), re.M | re.S):
    n, date, title, body = m.groups(); c = K.get(n); said = " ".join(re.findall(r'^"(.+)"$', body, re.M)).lower(); card = (re.search(r"\*\*Card:\*\*(.+)", body) or [0, ""])[1]; shown = said + " " + card.lower(); out = []
    ck = lambda ok, name, why: out.append((name, why)) if not ok else None
    ck(c and c["frame_one"].strip() and not re.search(r"[,+&]| and ", c["frame_one"]), "one thing in the first frame", c["frame_one"] if c else "no line in cards.csv")
    ck(c and len(c["belief"].split()) >= 4, "goes against something they believe", "write the belief in cards.csv")
    ck(c and not c["posted_before"].strip(), "answer is new", c["posted_before"] if c else "")
    ck(len(re.findall(r"\d[\d:.]*", card)) >= 2 or len(card.split("/")) >= 4, "something to keep", "fewer than 2 numbers and fewer than 3 steps on the card")
    words = [w for w in re.findall(r"[a-z0-9:']+", title.lower()) if w not in SMALL]; miss = [w for w in words if w.rstrip("s") not in shown and re.sub(r"\D", "", w) not in ("",) and w not in shown or (not re.search(r"\d", w) and w.rstrip("s") not in shown)]
    miss = [w for w in miss if not (w == "7:30" and "half 7" in said or w in ("2pm", "12", "30k", "32k") and re.sub(r"\D", "", w) in shown)]
    ck(not miss, "says what the title promises", "never mentioned: " + ", ".join(miss))
    run = bool(re.search(r"marathon|18k|gel", title.lower())); ask = re.findall(r'[^.]*link in our bio[^.]*\.?', said); ck(ask and all(("goal" in said or "own time" in said) if run else ("weight" in said) for _ in ask), "ask matches the free tool", "marathon needs race and goal time" if run else "team sport needs weight and start time")
    f = re.findall(CLEVER, said); ck(not re.search(CLEVER, said), "sounds like Luke", str(f))
    bad += bool(out); print(("SENT BACK " if out else "PASS      ") + f"{n:>2}  {title}" + "".join(f"\n              {a}: {b}" for a, b in out))
print(f"\n{bad} sent back"); sys.exit(bool(bad))

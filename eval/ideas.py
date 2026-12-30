#!/usr/bin/env python3
"""The idea scorecard (P319): 3 questions, scored before anything is written. usage: ideas.py     grades our posted reels, then the batch in cards.csv
  1 one person or thing in the first frame   2 does it make me question something I've always assumed?   3 is the answer new (not posted by us, not known already)?
Before a new batch is scored, find 5 videos already out there on each topic and put the links in cards.csv under 'seen'. If all 5 say the same thing as us, question 3 is a no."""
import csv, os, re
D = os.path.dirname(os.path.abspath(__file__)); m = lambda x: sum(x) / len(x) if x else float("nan")
R = [r for r in csv.DictReader(open(D + "/posts.csv"))]
for r in R: r["n"] = (r["one_thing"] == "1") + (r["belief"] == "1") + (r["known_payoff"] == "0"); r["skip"] = float(r["skip"])
for name, S in (("all posted reels", R), ("since 10 Nov only", [r for r in R if r["date"] > "2026-11-09"])):
    print(f"{name} ({len(S)}), lower skip is better: " + ", ".join(f"{k}/3 = {m([r['skip'] for r in S if r['n'] == k]):.1f}% ({sum(r['n'] == k for r in S)})" for k in (3, 2, 1, 0)))
    b = sorted(S, key=lambda r: r["skip"]); print("  best 4: " + "; ".join(f"{r['title'][:42]} {r['n']}/3" for r in b[:4]) + "\n  worst 4: " + "; ".join(f"{r['title'][:42]} {r['n']}/3" for r in b[-4:]))
print("next batch:")
for r in csv.DictReader(open(D + "/cards.csv")):
    q = [not re.search(r"[,+&]| and ", r["frame_one"]), len(r["belief"].split()) >= 4, not r["posted_before"].strip()]; print(f"  {sum(q)}/3  script {r['n']}: they believe \"{r['belief']}\"" + (f"  (repeat: {r['posted_before']})" if not q[2] else ""))

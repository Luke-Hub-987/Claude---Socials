#!/usr/bin/env python3
"""Which checks separate our winners from our losers? Average skip rate with and without each one, and how often chance alone would do as well.
Lower skip is better. usage: test_checks.py"""
import csv, os, random
R = [r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "posts.csv")))]
for r in R: r["skip"] = float(r["skip"]); r["saves_pct"] = float(r["saves_pct"]) if r["saves_pct"] else None
random.seed(1); mean = lambda x: sum(x) / len(x)
print(len(R), "reels, average skip", round(mean([r["skip"] for r in R]), 1))
def test(name, f, key="skip"):
    S = [r for r in R if r[key] is not None]; a = [r[key] for r in S if f(r)]; b = [r[key] for r in S if not f(r)]
    if len(a) < 5 or len(b) < 5: return
    d = mean(a) - mean(b); al = a + b; n = 0
    for _ in range(5000): random.shuffle(al); n += abs(mean(al[:len(a)]) - mean(al[len(a):])) >= abs(d)
    print(f"{key:9s} {name:46s} yes {mean(a):5.1f} ({len(a):2d})  no {mean(b):5.1f} ({len(b):2d})  gap {d:+5.1f}  chance {n / 50:5.1f}%")
T = {"a time, distance or number in the title": lambda r: r["moment"] == "1", "food or fuel": lambda r: r["food"] == "1", "goes against something they believe": lambda r: r["belief"] == "1", "one person or thing in frame one": lambda r: r["one_thing"] == "1",
     "payoff they already knew, or a repeat": lambda r: r["known_payoff"] == "1", "a story about us or someone else": lambda r: r["story_or_us"] == "1", "team sport or HYROX": lambda r: r["sport"] != "run", "posted as a trial": lambda r: r["kind"] == "trial",
     "title is 9 words or fewer": lambda r: len(r["title"].split()) <= 9, "title starts How/What/Why/Where": lambda r: r["title"].split()[0] in ("How", "What", "Why", "Where"),
     "one thing in frame one AND against a belief": lambda r: r["one_thing"] == "1" and r["belief"] == "1", "one thing, a belief, AND not known already": lambda r: r["one_thing"] == r["belief"] == "1" and r["known_payoff"] == "0"}
if __name__ == "__main__":
    for k, f in T.items(): test(k, f)
    print()
    for k, f in T.items(): test(k, f, "saves_pct")

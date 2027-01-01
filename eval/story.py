#!/usr/bin/env python3
"""The story scorecard (P326). Run it on every story that asks for an answer, before Luke sees it. usage: story.py [stories.csv]
One row per version: the words on the photo, the words in the question box, the reply, and where the clear space starts and ends (y, in a 1920 picture; it ends where a face starts). The newest version of each story has to pass."""
import csv, os, re, sys
R = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)) + "/stories.csv"))); W = lambda s: re.findall(r"[a-z0-9:']+", s.lower())
SMALL = set("a an the to of in on at and or what which one do you your you're i i'm i'll i've we we'll us me my this that it is are for from with want tell time times year today should every too say".split())
HIT = r"\b(last in|dreading|scared|wall|dead|dropped|hooked|unfit|cramp\w*|sick|starving|passed|missed|beaten|beat|wrecked|quit|walk(ed|ing)? the|heavy legs|bench|embarrass\w*)\b"; GIVE = r"(send|sent|give|do|build|tell|show) (you|yours|\d+ runners|over)"; ABOUT = ({"marathon", "10k", "30k", "40k"}, {"62k", "night"}, {"match", "gaa", "kick-off", "team", "sport", "training"}); last = {r["id"]: r["version"] for r in R}; bad = 0
for r in R:
    p, b, rep = r["photo"], r["box"], r["reply"]; out = []; first = rep.split("http")[0]
    one = re.split(r"(?<=[?.])", p)[0].lower()
    if not (re.match(r"[2368] ", r["want"]) and re.search(HIT, one)): out.append("the first line hits something they feel: a fear, a shame, winning or food (Life-Force 8)")
    if not r["surprise"] or r["surprise"].lower() not in p.lower(): out.append("it tells them something they hadn't thought of, so they want to know more")
    if not re.search(GIVE, p.lower()): out.append("they get something for answering, and it's on the photo")
    a, c = set(W(p)) - SMALL, set(W(b)) - SMALL
    if c and len(a & c) / len(c) > .5: out.append("the box doesn't repeat the photo")
    t = [{i for i, g in enumerate(ABOUT) if g & set(W(x))} for x in (p, b)]
    if t[0] and t[1] and not t[0] & t[1] or not t[1] and 1 in t[0]: out.append("the photo and the box are about the same thing")
    if b.count("?") != 1 or len(W(b)) > 12: out.append("one short question they can answer in a few words")
    if len(re.findall(r"\d[\d:]+", first)) < 2: out.append("the reply gives it to them before the link")
    if int(r["space_to"]) - int(r["space_from"]) < 520: out.append("the question box fits without covering a face")
    now = r["version"] == last[r["id"]]; bad += bool(out) and now
    print(("SENT BACK " if out else "PASS      ") + f"{r['id']} v{r['version']}" + (f"   Luke: {r['luke_said']}" if r["luke_said"] else "") + "".join("\n            no: " + o for o in out))
print(f"\n{bad} of the newest versions sent back"); sys.exit(bool(bad))

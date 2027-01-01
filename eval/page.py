#!/usr/bin/env python3
"""Page bio scorecard (P328). usage: page.py "<bio>"   No argument: runs it on the bios Luke has judged."""
import re, sys
HAVE = r"\b(get|free|plan|paces?|gel times?)\b"
def score(b):
    first = b[:80]
    return [("fits Facebook's 101 characters", len(b) <= 101),
            ("a real result with a number, before 'See more' (about 80 characters)", bool(re.search(r"\d+ ?(mins?|minutes)|\d:\d\d|sub-\d", first)) and bool(re.search(r"\b(off|PB|ran|faster)\b", first))),
            ("two or more numbers", len(re.findall(r"\d+(?::\d+)?", b)) >= 2),
            ("says exactly what they get", bool(re.search(r"paces?|gel times?|splits", b, re.I))),
            ("says it's free", "free" in b.lower()),
            ("opens on runners' results, not on us", not re.match(r"(we|our|two irish|by two|engine room)\b", b, re.I))]
def show(b):
    r = score(b); n = sum(o for _, o in r); print(f"{n}/6 ({len(b)} characters) {b}")
    for t, o in r:
        if not o: print("   no:", t)
    return n == 6
if len(sys.argv) > 1: sys.exit(0 if show(sys.argv[1]) else 1)
bad = ["Two Irish endurance athletes with multiple marathons, ultras & cycling events behind us", "Free marathon plan for your race and time. GAA, soccer and rugby times too. By two Irish runners."]
ok = [not show(b) for b in bad]; print("both bios Luke rejected are sent back:", all(ok))

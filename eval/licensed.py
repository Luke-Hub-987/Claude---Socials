#!/usr/bin/env python3
"""Every photo in the videos, one-shots and carousels has to be on the list Luke got licensed (30 Dec). Exits 1 and names any that isn't."""
import re, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../motion/formats/"); lic = open(R + "PHOTO-LICENCES.md").read(); bad = {}
OK = {l.split()[0].split("/")[-1][:-4]: l.split()[1] for l in open(R + "data/photo-urls.txt") if l.strip()}
NAMED = {"be7_0": "1357770", "hu1_2": "1461085", "dm2_4": "Runner jumping", "dm2_7": "hands and knees", "dg1_2": "Dublin Marathon crowd", "dg1_8": "Runner holding his leg", "mt1_4": "rainbow", "bd1_0": "Buttered toast", "bd2_0": "Loaf being sliced", "bd5_0": "Toast and jam", "bg3_0": "Bagels", "co3_3": "Espresso", "co3_4": "Pour-over", "rc3_0": "Roast chicken", "rc4_0": "Chicken and mushroom", "rp2_0": "Roast potatoes", "spag_0": "Spag bol", "pacer345": "3:45 pacer", "cereal": "Rice Krispies"}
for f in ("takes.py", "oneshots.py", "carousels.py"):
    for k in set(re.findall(r'"(?:ph/|px/[nh]/)?([0-9a-f]{8}|[a-z]{2,4}\d?_\d|pacer345)(?:\.jpg)?"', open(R + f).read())):
        if NAMED.get(k, k) not in lic: bad.setdefault(k, []).append(f)
print("all licensed" if not bad else f"NOT LICENSED: {bad}"); sys.exit(bool(bad))

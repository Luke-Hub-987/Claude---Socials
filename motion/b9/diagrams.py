"""Schematic panels in the Are.na 'Diagrams of Thought' archival style (Luke's 14 Dec spec).
python3 diagrams.py <outdir>  -> <outdir>/<id>.html, then shoot.js renders each at 2x, grain.py adds 3% grain.
Paper #F2EFE9, ink #111 3px, inverted black stamps for key numbers, JetBrains Mono labels, Inter grotesque, a serif figure caption.
All text >= 32px; content kept above y 545 (the blue pill straddles y 650)."""
import os, sys

INK = "#111111"; PAPER = "#F2EFE9"
CSS = f"""<style>
html,body{{margin:0;background:{PAPER}}}
svg{{display:block}}
.m{{font-family:'JetBrains Mono';font-weight:700;fill:{INK}}}
.ml{{font-family:'JetBrains Mono';font-weight:500;fill:{INK}}}
.g{{font-family:'Inter';font-weight:800;fill:{INK}}}
.st{{font-family:'JetBrains Mono';font-weight:800;fill:#fff}}
.fig{{font-family:'Liberation Serif';font-style:italic;fill:{INK}}}
.ln{{stroke:{INK};stroke-width:3;fill:none}}
.dash{{stroke:{INK};stroke-width:3;fill:none;stroke-dasharray:10 8}}
</style>"""
DEFS = f"""<defs><marker id="ar" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto">
<path d="M0,0 L12,6 L0,12 z" fill="{INK}"/></marker></defs>"""

def stamp(x, y, text, size=44, padx=16, pady=10, anchor="start"):
    """Inverted black stamp: black rect, white mono text. (x, y) = top-left (or top-centre if anchor=middle)."""
    w = int(len(text) * size * 0.62) + 2 * padx; h = int(size * 1.05) + 2 * pady
    if anchor == "middle": x -= w // 2
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{INK}"/>'
            f'<text class="st" x="{x + w/2}" y="{y + pady + size*0.86}" font-size="{size}" text-anchor="middle">{text}</text>'), w, h

def t(x, y, s, size=34, cls="m", anchor="start"):
    return f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{s}</text>'

def fig(x, y, s, anchor="start"):
    return t(x, y, s, 32, "fig", anchor)

def page(w, body):
    return f'<!doctype html><html><head><meta charset="utf-8">{CSS}</head><body><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="650" viewBox="0 0 {w} 650">{DEFS}{body}</svg></body></html>'

D = {}

# 1 rugby (left half): -3.5HR 100g white carbs (cleared) -> -20MIN BENCH [30g] crisp carbs + 120mg Na + 3 sips H2O
s1, w1, _ = stamp(150, 300, "30g", 46)
D["d01"] = page(538, f"""
{fig(34, 62, "Fig. 1  The pre-match clock")}
<circle cx="62" cy="130" r="14" class="ln" fill="{INK}"/>
{t(98, 124, "−3.5 HR", 38)}
{t(98, 166, "100g white carbs", 33, "ml")}
{t(98, 204, "(cleared)", 33, "ml")}
<line x1="62" y1="146" x2="62" y2="300" class="ln" marker-end="url(#ar)"/>
<rect x="48" y="304" width="28" height="28" fill="{INK}"/>
{t(98, 288, "−20 MIN · BENCH", 36)}
{s1}
{t(98 + w1 + 20, 345, "crisp carbs", 33, "ml")}
{t(98, 412, "+ 120mg Na", 34)}
{t(98, 456, "+ 3 sips H₂O", 34)}
<line x1="34" y1="510" x2="504" y2="510" class="ln"/>
{t(34, 548, "KICK-OFF 2:30PM →", 32)}
""".replace('x="150" y="300"', 'x="98" y="304"').replace(f'x="{150 + w1/2}"', f'x="{98 + w1/2}"'))

# 2 GAA (right half): 180 BPM gut shutdown: skip fat/oats -> -20MIN [30g] zero-fibre carbs + salt
s2, w2, _ = stamp(34, 330, "30g", 46)
D["d02"] = page(538, f"""
{fig(34, 62, "Fig. 2  Throw-in, minus 30")}
<path d="M34,150 L120,150 L150,96 L182,200 L212,130 L240,150 L504,150" class="ln"/>
{t(270, 124, "180 BPM", 40)}
{t(34, 262, "GUT SHUTDOWN:", 36)}
{t(34, 304, "skip", 33, "ml")}
{t(124, 304, "fat / oats", 33, "ml")}
<line x1="118" y1="293" x2="316" y2="293" class="ln"/>
<line x1="34" y1="350" x2="504" y2="350" class="dash"/>
{t(34, 404, "−20 MIN", 38)}
{stamp(210, 366, "30g", 46)[0]}
{t(34, 464, "zero-fibre carbs", 34, "ml")}
{t(34, 506, "+ salt", 34, "ml")}
""")

# 3 squat (left half): 6:30AM speed run --(11hr gap)--> 5:30PM [3x4] squat (2 RIR)
D["d03"] = page(538, f"""
{fig(34, 62, "Fig. 3  Same-day hard double")}
<circle cx="62" cy="128" r="14" fill="{INK}"/>
{t(98, 122, "6:30AM", 40)}
{t(98, 164, "speed run", 34, "ml")}
<line x1="62" y1="146" x2="62" y2="360" class="ln" marker-end="url(#ar)"/>
<path d="M98,210 L118,210 L118,320 L98,320" class="ln"/>
{t(140, 278, "11 HR GAP", 38)}
<rect x="48" y="364" width="28" height="28" fill="{INK}"/>
{t(98, 392, "5:30PM", 40)}
{stamp(98, 414, "3×4", 44)[0]}
{t(240, 460, "squat", 36, "ml")}
{t(98, 534, "(2 reps in reserve)", 32, "ml")}
""")

# 4 GAA pitch (full): END LINE --smooth build--> 20m --[90% MAX SPEED]--> 45m, walk back x6
D["d04"] = page(1080, f"""
<style>.stip{{stroke:#111;stroke-width:9;fill:none;stroke-linecap:round;stroke-dasharray:0.1 17}}</style>
{t(40, 64, "Fig. 4  2-week pitch prep, before pre-season", 34, "fig")}
<line x1="80" y1="112" x2="1060" y2="112" class="ln"/>
<line x1="80" y1="468" x2="1060" y2="468" class="ln"/>
<line x1="80" y1="112" x2="80" y2="468" class="ln" style="stroke-width:6"/>
<line x1="340" y1="112" x2="340" y2="468" class="ln"/>
<line x1="480" y1="112" x2="480" y2="468" class="ln"/>
<line x1="980" y1="112" x2="980" y2="468" class="ln"/>
<line x1="80" y1="250" x2="100" y2="250" class="ln" style="stroke-width:6"/>
<line x1="80" y1="330" x2="100" y2="330" class="ln" style="stroke-width:6"/>
<rect x="80" y="236" width="90" height="108" class="ln"/>
<path d="M96,206 L462,206" class="stip"/>
<path d="M452,190 L478,206 L452,222 z" fill="#111"/>
{t(200, 178, "BUILD", 38, "g", "middle")}
<line x1="492" y1="206" x2="950" y2="206" class="ln" style="stroke-width:6"/>
<path d="M946,190 L972,206 L946,222 z" fill="#111"/>
{stamp(730, 238, "90% MAX SPEED", 38, anchor="middle")[0]}
<path d="M966,392 L96,392" class="dash" style="stroke-width:4" marker-end="url(#ar)"/>
<rect x="320" y="408" width="420" height="50" fill="#F2EFE9"/>
{t(530, 446, "WALK BACK × 6 REPS", 36, "m", "middle")}
{t(80, 522, "END LINE", 34, "m", "start")}
{t(340, 522, "13m", 34, "m", "middle")}
{t(480, 522, "20m", 34, "m", "middle")}
{t(980, 522, "45m", 34, "m", "middle")}
""")

# 5 workday clock + glucose curve (full)
xs = [100, 300, 520, 760, 980]
lab = [("1:00PM", "[80g]", "starch"), ("2:00PM", "caffeine", "cut-off"), ("4:00PM", "500ml", "+ Na"), ("5:45PM", "[30g]", "fast carb"), ("7:00PM", "RUN", "")]
body = [fig(40, 62, "Fig. 5  The desk-to-run clock")]
body.append('<path d="M60,300 C130,140 200,140 300,230 S470,330 560,320 S700,300 760,300 C800,220 860,170 1020,190" class="ln"/>')
body.append(t(1020, 168, "glucose", 32, "ml", "end"))
body.append('<line x1="60" y1="360" x2="1030" y2="360" class="ln"/>')
for x, (tm, a, b) in zip(xs, lab):
    body.append(f'<line x1="{x}" y1="345" x2="{x}" y2="375" class="ln"/>')
    body.append(t(x, 420, tm, 34, "m", "middle"))
    if a.startswith("["):
        body.append(stamp(x, 440, a.strip("[]"), 36, anchor="middle")[0])
    elif a == "RUN":
        body.append(stamp(x, 440, "RUN", 36, anchor="middle")[0])
    else:
        body.append(t(x, 478, a, 32, "ml", "middle"))
    if b: body.append(t(x, 536, b, 32, "ml", "middle"))
D["d05"] = page(1080, "\n".join(body))

# 6 bagel (right half): 90m kitchen = bagel wins | 5:45am / 5:30pm car / pocket = [30g] fast carb
D["d06"] = page(538, f"""
{fig(34, 62, "Fig. 6  Where you eat decides")}
{t(34, 136, "90 MIN OUT", 38)}
{t(34, 178, "in the kitchen", 33, "ml")}
<line x1="34" y1="214" x2="300" y2="214" class="ln" marker-end="url(#ar)"/>
{stamp(312, 186, "BAGEL", 34)[0]}
<line x1="34" y1="262" x2="504" y2="262" class="dash"/>
{t(34, 314, "5:45AM / 5:30PM", 38)}
{t(34, 356, "car / pocket", 33, "ml")}
<line x1="34" y1="396" x2="230" y2="396" class="ln" marker-end="url(#ar)"/>
{stamp(242, 368, "30g", 40)[0]}
{t(242, 474, "fast carb", 36, "ml")}
""")

# 7 half-time clock (full)
x0, x1 = 70, 1010; sc = (x1 - x0) / 10
def X(m): return x0 + m * sc
body = [fig(40, 62, "Fig. 7  The 10-minute half-time")]
body.append(f'<rect x="{x0}" y="150" width="{x1-x0}" height="60" class="ln"/>')
body.append(f'<rect x="{X(0)}" y="150" width="{sc}" height="60" fill="{INK}"/>')
body.append(f'<line x1="{X(8.5)}" y1="130" x2="{X(8.5)}" y2="230" class="ln" style="stroke-width:5"/>')
for m in range(0, 11):
    body.append(f'<line x1="{X(m)}" y1="210" x2="{X(m)}" y2="226" class="ln"/>')
body.append(t(X(0), 268, "0–1m", 32, "m"))
body.append(t(X(0), 308, "nose", 32, "ml")); body.append(t(X(0), 346, "breathe", 32, "ml"))
body.append(t(X(4.5), 268, "1–8m", 32, "m", "middle")); body.append(t(X(4.5), 308, "manager talk", 32, "ml", "middle"))
body.append(t(X(8.5), 120, "8:30", 34, "m", "middle"))
body.append(stamp(X(8.5), 252, "30g", 40, anchor="middle")[0])
body.append(t(X(10), 362, "fast carb", 32, "ml", "end")); body.append(t(X(10), 400, "+ 3 sips H₂O", 32, "ml", "end"))
body.append(f'<path d="M{X(8.5)},430 L{X(8.5)},480 L{X(5.2)},480" class="ln" marker-end="url(#ar)"/>')
body.append(stamp(X(2.6), 452, "55th MIN", 36, anchor="middle")[0])
body.append(t(X(2.6) + 128, 530, "legs still kicking", 32, "ml", "start"))
D["d07"] = page(1080, "\n".join(body).replace(t(X(2.6) + 128, 530, "legs still kicking", 32, "ml", "start"), t(X(2.6), 548, "kick", 32, "ml", "middle")))

# 8 70km week bar chart (full)
days = [("MON", 0, "Off"), ("TUE", 12, "Thr"), ("WED", 15, "Med"), ("THU", 10, "Easy"), ("FRI", 10, "Easy"), ("SAT", 0, "Off"), ("SUN", 23, "Long")]
body = [fig(40, 62, "Fig. 8  A 70km week around a 9-to-5"), stamp(1040, 30, "70.0 KM", 40, anchor="middle")[0].replace('x="', 'x="', 1)]
base = 440; unit = 11
for i, (d, km, kind) in enumerate(days):
    cx = 110 + i * 142
    if km:
        h = km * unit
        body.append(f'<rect x="{cx-44}" y="{base-h}" width="88" height="{h}" fill="{INK}"/>')
        body.append(t(cx, base - h - 14, f"{km}k", 34, "m", "middle"))
    else:
        body.append(f'<line x1="{cx-44}" y1="{base-2}" x2="{cx+44}" y2="{base-2}" class="dash"/>')
    body.append(t(cx, 488, d, 32, "m", "middle"))
    body.append(t(cx, 530, kind, 32, "ml", "middle"))
body.append(f'<line x1="50" y1="{base}" x2="1030" y2="{base}" class="ln"/>')
s8 = "\n".join(body)
# move the total stamp under the caption, right-aligned
s8 = s8.replace(stamp(1040, 30, "70.0 KM", 40, anchor="middle")[0], stamp(640, 98, "TOTAL 70.0 KM", 40, anchor="middle")[0])
D["d08"] = page(1080, s8)

# 9 marathon (left half): pre-block load = [75%] of wk1 volume | 4x easy runs + 2x12 calf raises
D["d09"] = page(538, f"""
{fig(34, 62, "Fig. 9  The 14 days before Week 1")}
{t(34, 136, "PRE-BLOCK LOAD", 38)}
{stamp(34, 160, "75%", 52)[0]}
{t(190, 200, "of Week 1", 34, "ml")}
{t(190, 238, "volume", 34, "ml")}
<line x1="34" y1="290" x2="504" y2="290" class="dash"/>
<circle cx="52" cy="352" r="12" fill="{INK}"/>
{t(84, 364, "4× easy runs", 36)}
<circle cx="52" cy="428" r="12" fill="{INK}"/>
{t(84, 440, "2×12 calf raises", 36)}
<line x1="34" y1="500" x2="490" y2="500" class="ln" marker-end="url(#ar)"/>
{t(34, 544, "WEEK 1", 32)}
""")

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, v in D.items():
        open(os.path.join(out, k + ".html"), "w").write(v)
    print(len(D), "diagrams")

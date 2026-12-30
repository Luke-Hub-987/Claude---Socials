#!/usr/bin/env python3
"""The 4 photo carousels (P318): one full photo a slide, TikTok's own text, cut-outs on the covers, a drawn plan last. No stock.
usage: carousels.py <work dir> <out dir> [pasta cereal pacer studies]"""
import sys, os, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import look; look.H = 1350
from look import *
work, out = sys.argv[1:3]; out = os.path.abspath(out); os.chdir(work); os.makedirs(out, exist_ok=True); H = 1350; N = "px/n/"
def pic(p, cx=.5, cy=.5, z=1.0, top=0):
    im = cover(p if "/" in p else f"{N}{p}.jpg", W, H, cx, cy, z); return above(im, top) if top else im
def T(im, lines, y, fs=62): t = tiktok(lines, fs); put(im, t, W / 2, y); return im
def cut(im, p, w, x, y, rot=0): put(im, prop(p, w, rot), x, y); return im


def plan(photo, title, rows, foot, y0=430, st=190, xa=330, fa=92, fb=80):
    def f(d):
        d.text((W / 2, 200), title, font=HF(124), fill=PEN, anchor="mm"); tw = d.textlength(title, font=HF(124)) / 2; wob(d, [(W / 2 - tw, 278), (W / 2 + tw, 273)])
        for i, (a, b) in enumerate(rows): d.text((xa, y0 + i * st), a, font=HF(fa), fill=PEN, anchor="rm"); d.text((xa + 60, y0 + i * st), b, font=HF(fb), fill=POP, anchor="lm")
    return T(chalk(pic(photo), f), foot, 1230, 50)


def quote(name, src, what, html):
    """the study's own words on a paper card, the finding highlighted"""
    h = f"<style>*{{margin:0;box-sizing:border-box}}body{{background:transparent}}#c{{width:900px;padding:40px 46px;background:#fff;border-radius:14px;color:#1b1b1b;font-family:Inter}}small{{display:block;font:500 27px/1.35 Inter;color:#5b6472}}b{{display:block;font:700 31px/1.3 Inter;margin:8px 0 18px;color:#1d4f91}}p{{font:500 39px/1.38 Inter}}mark{{background:#FFE66B;padding:3px 2px}}</style><div id=c><small>{src}</small><b>{what}</b><p>{html}</p></div>"
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1000,height:900},deviceScaleFactor:2});await p.setContent(process.argv[1]);await (await p.$('#c')).screenshot({path:process.argv[2],omitBackground:true});await b.close()})()"
    subprocess.run(["node", "-e", js, h, f"st/q-{name}.png"], check=True)
    return f"st/q-{name}.png"


def study(photo, head, card, foot, yc=890):
    im = pic(*photo); T(im, head, 170, 60); c = sticker(card, 900, -1.2, 0); put(im, c, W / 2, yc); return T(im, foot, 1190, 50)


def pasta():
    c = pic("00258d1a", .53, .5, 1.12, 210); cut(c, "ct/pasta.png", 620, 770, 1050, 6); yield T(c, ["Pasta at 12 is too late", "for a 2pm match"], 190, 72)
    yield T(pic("spag_0", .42, .72, 1.45), ["10:30", "Big bowl of pasta"], 190, 72)
    yield T(pic("bg3_0", .4, .6, 1.15), ["Or 2 bagels with jam", "and a glass of juice"], 190, 66)
    yield T(pic("0023f70c", .46, .5), ["After the warm-up", "A banana"], 1160, 72)
    yield T(np.vstack([np.zeros((0, W, 3), np.uint8), wedges(pic("00254e57", .55), 1)]), ["You won't eat 12 at half-time,", "so bring another banana"], 1130, 60)
    yield plan("00254e57", "Match at 2", [("10:30", "Pasta, or 2 bagels"), ("Warm-up", "Banana after it"), ("Half-time", "Banana")], ["Your own times: link in our bio"], 470, 240, 390, 86, 78)


def cereal():
    c = pic("00252e3f", .47, .5, 1.0); cut(c, "ct/cereal.png", 800, W / 2, 1010, -4); yield T(c, ["Cereal, not dinner,", "before GAA at 7:30"], 200, 74)
    yield T(pic("hu1_2", .3, .4), ["Eat your dinner at 6 and", "you'll feel it in every sprint"], 1160, 62)
    yield T(pic(CEREAL, .47, .6, 1.2), ["6:00", "Big bowl of Rice Krispies,", "low-fat milk. Over 40g of carbs"], 1130, 58)
    yield T(pic("rc4_0", .5, .62, 1.1), ["1:00", "Have rice or pasta at lunch.", "Cereal won't make up for a few leaves"], 190, 54)
    yield T(pic("rc3_0", .52, .5, 1.05), ["9:00", "Your dinner's still there"], 170, 70)
    yield plan("00252e3f", "Training at 7:30", [("1:00", "Rice or pasta"), ("6:00", "Cereal, low-fat milk"), ("9:00", "Dinner")], ["Your own times: link in our bio"], 480, 230, 330)


def pacer():
    yield T(pic("ph/pacer345.jpg", .1, .4, 1.05), ["Want a 3:45 marathon?", "Don't run with the 3:45 pacer"], 1130, 64)
    yield T(pic("dm2_7", .5, .5), ["Go with them from the start and", "you could be walking by 32K"], 1160, 58)
    yield plan("mt1_4", "The 3:45 hand plan", [("10K sign", "54:00"), ("20K sign", "1:46"), ("30K sign", "2:39"), ("40K sign", "3:32")], ["Write it on your hand on race day"], 430, 185, 520, 92, 128)
    yield T(pic("mt1_4", .52, .5, 1.0, 120), ["First 10K: 5:20 on your watch", "10K to 40K: 5:13 on your watch"], 1140, 60)
    yield T(pic("dg1_2", .5, .5), ["The pacer probably started before you,", "maybe by a minute", "Don't chase that minute"], 1130, 54)
    c = chalk(pic("mt1_4"), lambda d: None); ph = Image.open("tool/t6.png").convert("RGB"); k = 760 / ph.width; ph = ph.resize((760, int(ph.height * k)), Image.LANCZOS).crop((0, int(262 * 760 / 700), 760, int(262 * 760 / 700) + 751))
    m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 759, ph.height - 1], 40, fill=255); ph.putalpha(m); put(c, np.array(ph), W / 2, 690); T(c, ["Not going for 3:45?"], 180, 72)
    yield T(c, ["Your own time for every 10K sign,", "free, link in our bio"], 1200, 54)


def studies():
    c = pic("00252e3f", .47, .5); cut(c, "st/luke.png", 960, W / 2, 1010)
    for p, w, x, y, r in (("ct/toast.png", 320, 185, 600, -10), ("ct/pasta.png", 400, 880, 590, 8), ("ct/hurler.png", 380, 165, 1100, -4), ("ct/sat.png", 460, 870, 1190, 4)): cut(c, p, w, x, y, r)
    yield T(c, ["4 studies worth saving", "if you train after work"], 210, 74)
    q1 = quote("hickson", "Hickson and Rosenkoetter, 1981<br>Medicine and Science in Sports and Exercise", "12 people, 25 weeks", "“…it is possible to maintain the increased VO2max for <mark>at least 15 wk by training at high intensity for 2 d/wk</mark>…”")
    q2 = quote("balsom", "Balsom and others, 1999<br>International Journal of Sports Medicine", "6 soccer players, 90-minute games", "“…significantly more <mark>(approximately 33%) high intensity exercise</mark> in the game played following the high carbohydrate diet.”")
    q3 = quote("banana", "Miller, 2012<br>Journal of Athletic Training", "9 men, an hour on the bike in the heat", "They ate 1 or 2 servings of banana after it. <mark>Potassium barely moved, and it took 30 to 60 minutes.</mark>")
    q4 = quote("pugh", "Pugh and others, 2018<br>Nutrients", "96 runners, Dublin and Liverpool marathons", "On average they took in <mark>about 24g of carbs an hour</mark>. That’s less than one 30g gel.")
    yield study(("0024b152", .6, .5, 1.0, 190), ["2 hard sessions a week", "kept them fit for 15 weeks"], q1, ["They'd been doing 6. Mad busy in work?", "Keep 2, as hard as normal"], 890)
    yield study(("00254e57", .58, .5, 1.0, 230), ["More carbs, and they did", "a third more hard running"], q2, ["Have bread, pasta or spuds", "the day before and the day of it"], 890)
    yield study(("dg1_8", .3, .5, 1.0, 110), ["A banana won't stop", "your cramp"], q3, ["Stop and stretch it", "Have the banana for the carbs"], 900)
    yield study(("dg1_2", .5, .4, 1.0, 0), ["4-hour runners average", "under 1 gel an hour"], q4, ["First gel at 20 minutes,", "then one every 30"], 890)
    yield plan("00252e3f", "For a busy week", [("Mad busy", "2 hard sessions"), ("Day before", "Bread, pasta, spuds"), ("Cramp", "Stop and stretch it"), ("Marathon", "A gel every 30 mins")], ["Your own times: link in our bio"], 420, 190, 430, 82, 74)


CEREAL = "px/h/cereal.jpg"
for n in sys.argv[3:] or ["pasta", "cereal", "pacer", "studies"]:
    for i, im in enumerate(globals()[n](), 1): Image.fromarray(im).save(f"{out}/{n}-{i}.jpg", quality=95)
    print(n, i)

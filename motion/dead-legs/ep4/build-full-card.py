"""Episode 4 cue card, everything on one image, word for word (Luke, 28 Dec: nothing hidden). python3 build-full-card.py"""
import html, os, re, subprocess
H=os.path.dirname(os.path.abspath(__file__))
css=re.search(r'<style>(.*?)</style>',open(H+'/../ep2/cue-card.html').read(),re.S).group(1)
css+='''.q{background:#f1f1f1;border-left:10px solid #d9473f;border-radius:10px;padding:20px 26px;margin-top:12px;font-size:35px;line-height:1.36}.row{padding:26px 0}.t{width:118px}.foot span{max-width:800px}.c{flex:1}.c p{font-size:33px;line-height:1.36;margin-top:12px;color:#111}.w{font-family:BC;font-weight:800;color:#d9473f;font-size:30px;letter-spacing:1px;margin-top:18px}
.stop{background:#0b0b0b;color:#fff;font-family:BC;font-weight:800;font-size:38px;padding:12px 20px;border-radius:8px;margin-top:20px}.c p.n{color:#666;font-size:27px}'''
def st(f):return [x.strip() for x in open(H+'/'+f).read().split('\n\n')]
L=st('stories-luke.md');i,y,k,s=[L.index(x) for x in ('GAA','LONG RUN','HYROX','SEND US YOURS')]
e=html.escape
def say(w,*ps):return f'<div class=w>{w} SAYS</div>'+''.join(f'<p>{e(p)}</p>' for p in ps)
def note(p):return f'<p class=n>{e(p)}</p>'
def story(ps):
    o='';after=False;fix=False
    for p in ps:
        if p.startswith('What happened'):o+=f'<div class=stop>"{p}" &nbsp;STOP. JAMIE GUESSES.</div>';after=True
        elif p.startswith('('):o+=note(p[1:-1].replace('If he asks','If Jamie asks').replace('food: ','food, say: "')+'"')
        elif p.startswith('> '):o+=f'<div class=w>LUKE READS {"THE REST" if after else "THE MESSAGE"}</div><div class=q>{e(p[2:])}</div>'
        else:
            o+=('' if fix else f'<div class=w>LUKE SAYS{", WHAT TO EAT" if after else ""}</div>')+f'<p>{e(p)}</p>';fix=after
    return o
rows=[
('0:00','Straight in, no hello',say('LUKE',"So he's lying on the floor at the burpees, at his first HYROX, and a woman of about 60 goes by him and says, you're doing great, love.","We'll get to him. I've three of these for Jamie. I read out the message, I stop before the end, and Jamie has to guess what went wrong. Then we'll tell you what they should have eaten.","It's the first week, so I wrote these three myself. The next ones are yours.")),
('0:30','Message 1: GAA',story(L[i+1:y])),
('3:30','Message 2: the long run',story(L[y+1:k])),
('6:30','Message 3: HYROX',story(L[k+1:s])),
('9:30','Send us yours',say('LUKE',*L[s+1:])),
('10:30','Dead Leg of the Week',say('LUKE',"This next one is real. In the last episode we asked for your worst blow-up in the comments, and this is the best one.")+note('Read the comment out. First name only. No good comment, skip to 11:30.')),
('11:30',"Jamie's race",say('LUKE',"Now, speaking of people who might be on the floor in a few months. Jamie, you said you'd pick your race. So it's the backyard, a marathon, HYROX or ATHX. Which one is it?")+note('Jamie answers.')+say('LUKE',"Why that one?")),
('13:30',"Luke's 62K",say('JAMIE',"And you've the Art O'Neill on Friday the 15th of January. For anyone who doesn't know it, what is it?")+say('LUKE',"It's 62K, through the night, from Dublin Castle to Glenmalure in Wicklow. I want top 10 in my class, and last year that took 10 hours, 35 minutes and 37 seconds.")+say('JAMIE',"And what do you eat at three in the morning, when it's freezing and you don't want anything?")+note('Luke answers.')+say('JAMIE',"What are you most worried about?")+note('Luke answers.')+say('LUKE',"Go on so, what time am I going to do?")+note('Jamie gives an exact time, in hours and minutes.')),
('17:00','Out',say('LUKE',"Right, we'll see how close you are. The next episode is how it went.","Put your own disaster in the comments, and if you've a match or a race coming up, the free plan is on engineroomnutrition.com.")),
]
body=''.join(f'<div class=row><div class=t>{t}</div><div class=c><h2>{e(h)}</h2>{b}</div></div>' for t,h,b in rows)
open(H+'/cue-card.html','w').write(f'''<!doctype html><meta charset=utf-8><style>{css}</style><div class=top><div class=k>DEAD LEGS · EPISODE 4 · CUE CARD · RECORD TUE 29 DEC</div><h1>WHAT HAPPENED HIM?</h1><p>Out Mon 4 Jan. About 18 minutes. In this order, word for word.</p></div><div class=rows>{body}</div><div class=foot><span>At each stop: a second of silence before the guess, and another before the ending. After recording: a photo of Luke holding a chicken fillet roll, for the thumbnail</span><img src="../../brand/ern-logo.png"></div>''')
js="""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:2});await p.goto('file://%s/cue-card.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%s/ep4-cue-card.png',fullPage:true});
const h=await p.evaluate(()=>document.documentElement.scrollHeight);await p.pdf({path:'%s/ep4-cue-card.pdf',width:'1080px',height:(h+2)+'px',printBackground:true});await b.close()})()"""%(H,H,H)
subprocess.run(['node','-e',js],check=True,cwd=H)

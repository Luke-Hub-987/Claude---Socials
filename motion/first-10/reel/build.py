import json, subprocess, re
SRC=[f for f in __import__('glob').glob('raw/*.mov')][0]
DUR=81.73; END=80.75  # drop "Have a good one"
# silences
out=subprocess.run(['ffmpeg','-i','audio.wav','-af','silencedetect=noise=-32dB:d=0.22','-f','null','-'],capture_output=True,text=True).stderr
starts=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)]
ends=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
PAD=0.07
cuts=[(s+PAD,e-PAD) for s,e in zip(starts,ends) if e-s>=0.25 and e-PAD>s+PAD]
keep=[]; t=0.0
for a,b in cuts:
    if a>t: keep.append((t,min(a,END)))
    t=b
    if t>=END: break
if t<END: keep.append((t,END))
keep=[(a,b) for a,b in keep if b-a>0.05]
def remap(x):
    acc=0
    for a,b in keep:
        if x<a: return acc
        if x<=b: return acc+(x-a)
        acc+=b-a
    return acc
total=sum(b-a for a,b in keep)
# zoom alternation: new zoom after cuts that follow a sentence end (pause>=0.3)
segs=[]
z=1.0
for i,(a,b) in enumerate(keep):
    if i>0:
        gap=a-keep[i-1][1]
        if gap>=0.30: z=1.07 if z==1.0 else 1.0
    segs.append((a,b,z))
# words
T=json.load(open('transcript.json'))
words=[w for s in T for w in s['words']]
FIX=[("auctioning","oxygen"),("auctions","oxygen"),("auction","oxygen"),(" bar "," borrow "),("7.05","7:05"),("6.30","6:30"),("6.35","6:35"),("sub 4 hour","sub-4"),("7 minutes and","7:00 and"),("4 hour marathoner","4-hour marathoner"),(" play "," supply ")]
chunks=[]; cur=[]
for w in words:
    if w['e']>END: break
    cur.append(w)
    txt=''.join(x['w'] for x in cur)
    if len(cur)>=3 or re.search(r'[.,?!]$',w['w'].strip()) or len(txt)>16:
        chunks.append(cur); cur=[]
if cur: chunks.append(cur)
def fx(s):
    s=' '+s+' '
    for a,b in FIX: s=s.replace(a,b)
    return s.strip()
def ts(x):
    h=int(x//3600); m=int(x%3600//60); s=x%60
    return f"{h}:{m:02d}:{s:05.2f}"
lines=[]
for c in chunks:
    a=remap(c[0]['s']); b=remap(c[-1]['e'])+0.05
    txt=fx(''.join(x['w'] for x in c)).upper().rstrip('.,')
    txt=re.sub(r'(\d[\d:]*|SUB-4|OXYGEN|10)',r'{\\c&H2EB5F5&}\1{\\c&HFFFFFF&}',txt)
    lines.append(f"Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{txt}")
ass=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Anton,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,7,2,2,60,60,560,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+"\n".join(lines)+"\n"
open('caps.ass','w').write(ass)
# key moments (original times) -> remapped
def W(phrase):
    toks=phrase.lower().split()
    ws=[re.sub(r'[^a-z0-9]','',w['w'].lower()) for w in words]
    for i in range(len(ws)):
        if ws[i:i+len(toks)]==toks: return words[i]['s']
    raise SystemExit('not found '+phrase)
ev={'stage1':W('so when you start'),'card1':W('screenshot this'),'stage2':W('okay so your breathing'),
    'rehook':W('so why does minute'),'stage3':W('because those easy'),'card2':W('so the 4 hour'),'judge':W('at minute 10'),'send':W('we all know someone')}
R={k:remap(v) for k,v in ev.items()}
json.dump({'keep':segs,'total':total,'ev':R},open('plan.json','w'),indent=1)
print(round(total,2),{k:round(v,2) for k,v in R.items()}, len(segs),'segments')

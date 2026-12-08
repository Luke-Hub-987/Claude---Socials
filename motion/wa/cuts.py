# usage: cuts.py <wav> <tx.json> <end_cut_time|0> [thr_offset] -> keep segments json
import sys,json,wave,numpy as np
wav,txf,endc=sys.argv[1],sys.argv[2],float(sys.argv[3]); off=float(sys.argv[4]) if len(sys.argv)>4 else 22
w=wave.open(wav); sr=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)
hop=sr//100; n=len(a)//hop
db=20*np.log10(np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(n)])+1)
thr=np.percentile(db,15)+off
v=db>thr
# sustained voiced: 6 of 8 frames voiced
sv=np.array([v[max(0,i-3):i+5].sum()>=6 for i in range(n)])
W=[(s,e,t) for seg in json.load(open(txf)) for (s,e,t) in seg['w']]
if endc: W=[x for x in W if x[0]<endc]
PAD=0.10
def last_voice(t0,t1):
    idx=[i for i in range(int(t0*100),int(t1*100)) if sv[i]]
    return (idx[-1]+1)/100 if idx else t0
def first_voice(t0,t1):
    idx=[i for i in range(int(t0*100),int(t1*100)) if sv[i]]
    return idx[0]/100 if idx else t1
cuts=[]
for (s0,e0,_),(s1,e1,_) in zip(W,W[1:]):
    if s1-e0<0.25: continue
    a0=last_voice(e0-0.3,min(e0+0.3,s1)) ; b0=first_voice(max(a0,s1-0.3),s1+0.3)
    if b0-a0>2*PAD+0.08: cuts.append((a0+PAD,b0-PAD))
start=max(0,first_voice(max(0,W[0][0]-0.3),W[0][0]+0.3)-0.12); end=last_voice(W[-1][1]-0.3,W[-1][1]+0.5)+0.2
keep=[];cur=start
for a,b in cuts: keep.append((round(cur,2),round(a,2))); cur=b
keep.append((round(cur,2),round(end,2)))
print(json.dumps(keep)); print(f"{len(keep)} segs, {sum(b-a for a,b in keep):.1f}s",file=sys.stderr)

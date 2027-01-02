"""EP4 intro: Luke's phone voice note. Steady hiss off, pauses trimmed, matched to the episode's loudness, put after the bumper.
Run from <workdir>/intro with raw.wav (48 kHz mono) there and episode.wav one folder up. Writes intro.wav and full.wav."""
import numpy as np, soundfile as sf, subprocess, sys
sys.path.insert(0,'/home/user/Claude---Socials/motion/dead-legs/ep4')
from sound import lufs
SR=48000; SPF=2000
x,_=sf.read('raw.wav',dtype='float32')
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af','highpass=f=85','-f','f32le','-'],input=x.tobytes(),capture_output=True,check=True).stdout,'<f4')
N=2048;H=512;win=np.hanning(N+1)[:-1]**.5
p=np.pad(x,(N,N)); idx=np.arange(0,len(p)-N,H); S=np.stack([np.fft.rfft(p[i:i+N]*win) for i in idx]); P=abs(S)**2
t=(idx-N/2)/SR; noise=P[((t>.5)&(t<3.6))|((t>33.7)&(t<34.9))].mean(0)
G=np.ones(P.shape[1]); out=np.empty_like(S); prev=np.zeros(P.shape[1]); floor=10**(-20/20)   # decision-directed Wiener, steady noise down by up to 20 dB
for k in range(len(S)):
    post=P[k]/noise; pr=.96*prev+.04*np.maximum(post-1,0); g=np.maximum(pr/(1+pr),floor); out[k]=S[k]*g; prev=(g**2)*post
y=np.zeros(len(p));w=np.zeros(len(p))
for k,i in enumerate(idx): y[i:i+N]+=np.fft.irfft(out[k])*win; w[i:i+N]+=win**2
y=(y/np.maximum(w,1e-3))[N:N+len(x)].astype('f4')
db=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9)
print('hiss before',db(x[SR:3*SR]),'after',db(y[SR:3*SR]))
# cut on whole 24 fps frames, lines kept whole, gaps about .5 s
segs=[(4.02,9.55),(10.0,14.1),(14.45,16.6),(16.85,20.75),(21.5,28.45),(28.85,33.65)]
o=[]
for a,b in segs:
    a,b=round(a*24),round(b*24); s=y[a*SPF:b*SPF].copy(); k=720; r=np.linspace(0,1,k); s[:k]*=r; s[-k:]*=r[::-1]; o.append(s)
y=np.concatenate(o+[np.zeros(6*SPF,'f4')])
ep,_=sf.read('../episode.wav',dtype='float32',start=int(17.667*SR),frames=SR*240); tg=lufs(ep)
g=tg-lufs(y)
for _ in range(3):
    z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.76:level=false:attack=3:release=60,aresample=48000','-f','f32le','-'],input=y.tobytes(),capture_output=True,check=True).stdout,'<f4'); z=np.pad(z,(0,max(0,len(y)-len(z))))[:len(y)]; g+=tg-lufs(z)
sf.write('intro.wav',z,SR,subtype='PCM_16'); print('episode',tg,'intro',lufs(z),'secs',len(z)/SR,'frames',len(z)/SPF)
def spec(a): 
    f=np.abs(np.stack([np.fft.rfft(a[i:i+4096]*np.hanning(4096)) for i in range(0,len(a)-4096,4096)]))**2; q=np.fft.rfftfreq(4096,1/SR); m=f.mean(0); tot=m.sum()
    return [round(10*np.log10(m[(q>=l)&(q<h)].sum()/tot),1) for l,h in((85,200),(200,500),(500,1000),(1000,2000),(2000,4000),(4000,8000),(8000,16000))]
print('bands intro',spec(z),'\nbands episode',spec(ep))
head=round(15.0833*24)+62
e,_=sf.read('../episode.wav',dtype='int16'); zi=(z*32767).astype('i2')
full=np.concatenate([e[:head*SPF],zi,e[head*SPF:]]); sf.write('full.wav',full,SR,subtype='PCM_16'); print('full',len(full)/SR,'head',head/24)

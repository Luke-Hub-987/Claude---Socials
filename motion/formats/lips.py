"""lips.py <name> <video> [wav]: inner-lip opening per frame vs speech loudness, best offset overall and per 6 s window. + = picture late"""
import sys,subprocess,numpy as np,mediapipe as mp
from mediapipe.tasks import python as P; from mediapipe.tasks.python import vision as V
name,f=sys.argv[1:3]; af=sys.argv[3] if len(sys.argv)>3 else f
lm=V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=P.BaseOptions(model_asset_path="m/face.task"),running_mode=V.RunningMode.VIDEO))
W,H=540,960
p=subprocess.Popen(["ffmpeg","-v","error","-i",f,"-vf",f"scale={W}:{H}","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE,bufsize=10**8)
op=[];n=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    r=lm.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()),int(n*1000/30)); n+=1
    if r.face_landmarks:
        L=r.face_landmarks[-1] if len(r.face_landmarks)==1 else max(r.face_landmarks,key=lambda l:abs(l[10].y-l[152].y))
        op.append(abs(L[13].y-L[14].y)/(abs(L[10].y-L[152].y)+1e-6))
    else: op.append(np.nan)
op=np.array(op); miss=np.isnan(op).mean(); op=np.interp(np.arange(len(op)),np.flatnonzero(~np.isnan(op)),op[~np.isnan(op)])
a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",af,"-vn","-ac","1","-ar","48000","-af","highpass=f=150,lowpass=f=4000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(float)/32768
np.savez(f"lips_{name}.npz",op=op,a=a)
n=min(len(op),len(a)//1600); env=np.log(np.sqrt((a[:n*1600].reshape(n,1600)**2).mean(1))+1e-3); op=op[:n]
hp=lambda s,k=31:s-np.convolve(np.pad(s,k//2,mode="edge"),np.ones(k)/k,mode="valid")
A,M=hp(env),hp(op)
def lag(a,m,R=30):
    L=range(-R,R+1); c=[]
    for k in L:
        x=a[max(0,-k):len(a)-max(0,k)]; y=m[max(0,k):len(m)-max(0,-k)]; c.append(np.corrcoef(x,y)[0,1])
    i=int(np.argmax(c)); return L[i],c[i]
b,c=lag(A,M); print(f"{name}: overall picture {b:+d} frames ({b*33:+d} ms) r={c:.2f} miss={miss:.0%} | "+" ".join(f"{s//30}s:{lag(A[s:s+180],M[s:s+180])[0]:+d}({lag(A[s:s+180],M[s:s+180])[1]:.1f})" for s in range(0,n-179,180)))

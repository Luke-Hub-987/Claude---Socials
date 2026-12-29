import cv2,numpy as np,onnxruntime as ort,subprocess,sys
s=ort.InferenceSession("m/rvm.onnx",providers=["CPUExecutionProvider"])
c=cv2.VideoCapture("cut_v.mp4");r=[np.zeros((1,1,1,1),np.float32)]*4;d=np.array([0.375],np.float32)
W,H=720,1280
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","gray","-s",f"{W}x{H}","-r","30","-i","-","-c:v","ffv1","pha.mkv"],stdin=subprocess.PIPE)
q=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","8","-preset","veryfast","-pix_fmt","yuv444p","fgr.mkv"],stdin=subprocess.PIPE)
n=0
while 1:
    ok,f=c.read()
    if not ok: break
    x=(f[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None]
    if n==0:   # warm the recurrent state on the first frame
        for _ in range(4): o=s.run(None,dict(src=x,r1i=r[0],r2i=r[1],r3i=r[2],r4i=r[3],downsample_ratio=d)); r=o[2:]
    o=s.run(None,dict(src=x,r1i=r[0],r2i=r[1],r3i=r[2],r4i=r[3],downsample_ratio=d)); r=o[2:]
    p.stdin.write((o[1][0,0]*255).round().astype(np.uint8).tobytes())
    q.stdin.write((o[0][0].transpose(1,2,0)[...,::-1]*255).clip(0,255).astype(np.uint8).tobytes()); n+=1
    if n%100==0: print(n,flush=True)
p.stdin.close();q.stdin.close();p.wait();q.wait();print("done",n)

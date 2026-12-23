"""C8, the reveal: one unbroken take of our own start-line footage, 9:16. python3 build_reveal.py <workdir> <IMG_5307.mov>
Luke's intro line runs over the first 6 s, then the real sound takes over as the jacket comes off."""
import json, os, subprocess, sys
W, SRC = sys.argv[1:3]; HERE = os.path.dirname(os.path.abspath(__file__)); band = os.path.join(W, 'clips', 'c8-band.png')
url = 'file://' + HERE + "/band.html?t=I%20SECRETLY%20ENTERED|MY%20MATE%27S%20MARATHON|(WATCH%20HIS%20FACE)&r=SECRETLY"
subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:340}}}});
await p.goto({json.dumps(url)});await p.waitForFunction('document.title==="ready"');await p.screenshot({{path:{json.dumps(band)}}});await b.close();}})()"""], check=True)
TM = "zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=0.4:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=saturation=0.8"
S, D = 1.2, 17.9
fc = (f"[0:v]fps=24,{TM},setsar=1[v];[v][1]overlay=0:190:shortest=1[vo];[0:a]highpass=f=110,afftdn=nr=8,volume='if(lt(t,5.7),0.12,if(lt(t,6),0.12+(t-5.7)*4.9,1.6))':eval=frame[n];"
      f"[2:a]acompressor=threshold=-22dB:ratio=3,volume=1.2[s];[n][s]amix=inputs=2:duration=first:normalize=0,acompressor=threshold=-24dB:ratio=3:attack=8:release=120,loudnorm=I=-14:TP=-1.5:LRA=7,volume=2dB,alimiter=limit=0.84:level=false,aresample=48000,afade=t=out:st={D - .3}:d=0.3[a]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(S), '-t', str(D), '-i', SRC, '-loop', '1', '-framerate', '24', '-i', band, '-t', '5.8', '-i', os.path.join(W, 'intro_a.wav'), '-filter_complex', fc,
    '-map', '[vo]', '-map', '[a]', '-t', str(D), '-c:v', 'libx264', '-preset', 'fast', '-crf', '19', '-r', '24', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', os.path.join(W, 'clips', 'c8-the-reveal.mp4')], check=True)

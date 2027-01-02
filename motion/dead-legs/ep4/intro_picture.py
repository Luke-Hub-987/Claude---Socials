"""Pictures over Luke's spoken intro, from the episode's own photo cards. Run from <workdir>/intro. Writes intro.mp4 (665 frames, same encode as build_yt's pieces)."""
import os, subprocess
P = [('p_gaa', 0, 133), ('p_tread', 133, 231), ('p_hyrox', 231, 304), ('p_hyrun', 304, 376), ('p_mam', 376, 446), ('p_pint', 446, 473), ('p_night', 473, 543), ('p_bibs', 543, 665)]
L = []
for n, a, b in P:
    for i in range(b - a):   # frames 15 to 100: after the card has come in, before it goes out
        L.append(f"file '{os.path.abspath(f'../frames1080/{n}/f{1 + 14 + round(i * min(1, 85 / (b - a))):05d}.png')}'\nduration {1 / 24:.6f}\n")
open('pics.txt', 'w').write(''.join(L))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-r', '24', '-f', 'concat', '-safe', '0', '-i', 'pics.txt', '-vf', 'format=yuv420p,setsar=1,setpts=N/24/TB', '-frames:v', str(P[-1][2]), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', '24', '-video_track_timescale', '12288', 'intro.mp4'], check=True)

# Everything needed to rebuild the January videos on a new machine (30 Dec)
The files were lost once when the cloud machine was replaced, so this folder holds what isn't in Drive.
1. Takes, from the Drive folder "Reel - first 10 mins": `curl -L "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"` (the connector stops at 10 MB). cereal copy_12B4, bread copy_6AD9, pacer copy_9661, coffee copy_4EDB, pasta copy_19E3; his runs IMG_1470, 1474, 1476 (HDR: tone-map to `mz_<n>.mp4`).
2. `EXACT=1 cut_take.py <raw> <words> <16k wav> "$(cat <name>/keep.json)" t_<name>`, then `tighten.py t_<name> t2_<name>`, then `matte.py` inside `t2_<name>` (about 9 minutes each, two at a time).
3. Photos: `photo-urls.txt` (Wikimedia asks for the 1920px size and a slow pace). Cut-outs: `plates.py`, then `cutout.py` for fours (dm2_7 .22,.12,.62,1), sat (dg1_8 .08,.16,1,1), hurler (hu1_2 0,0,.5,1), kick (00254e57 .25,0,.85,1), sliced (bd2_0 0,.1,.75,1), toast (bd1_0 .28,.15,.72,.95 solid).
   New on 30 Dec, evening (P323): cramp (0009752a .3,0,.7,1), kneel (0012c5b3 .35,.1,.85,1).
   One-shots (P324): his clips IMG_1468, 1469, 1473, 1474, 1475, 1476 saved as raw/<n>.mov, straight from the phone; `oneshots.py` does the HDR.
4. Tool screens: `tool_shots.js`. Fonts: Gloock, Patrick Hand, Inter Tight 700, TikTok Sans 600 (Google Fonts).
5. `takes.py cereal-cut|coffee-cut|pacer-cut|bread-small|pasta-small`, `oneshots.py`, `carousels.py`. Then `check_final.py` and `eval/edit.py`.

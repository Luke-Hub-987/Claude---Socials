# One idea, several formats (29 Dec)
Plan and council: `ideas/2026-12-29-repackage-one-idea-many-formats.md`. Finished videos go in chat, not in git.

1. Cut the take with `motion/wa/cuts.py` (CUT_GAP=0.22), then background removal with Robust Video Matting (rvm_mobilenetv3_fp32.onnx, downsample 0.375, on the CPU about 4 frames a second).
2. `compose.py green|split <work> <out.mp4> [--stills 1,5]`: the two talking versions from one scene list timed to the words.
3. `shots.py <work> <out dir>`: the one-shot and the quick cuts, no talking, natural sound.
4. `torc.py <work> <out.mp4>`: Torc, clips in order.
5. `carousel.html` + `carousel.js`: the 7 slides (paths are relative to the work folder's `car/`).
iPhone clips are HDR: convert with zscale + tonemap mobius (npl 203), then brightness -0.05, contrast 1.04, saturation 0.82.

## Photos to clear before posting
| Photo | Used in | Source |
|---|---|---|
| 3:45 pacer | green, split, slide 1 | Atlanta Track Club, atlantatrackclub.org/katrin-aragon |
| Runner grimacing, NYC 2017 | green, split, slide 2 | Getty 870590774, via outsideonline.com |
| Dublin 2015: start, legs, Fitzwilliam St | green, split, slide 3 | the42.ie article 2410143 |
| Pack with pacer | green, split, slide 4 | MPR News, Twin Cities pacers, 5 Oct 2026 |
| Runners from above | green, split, slide 5 | onepeloton.com, hitting the wall |
| Palm | green, split, slide 6 | Wikimedia Commons, Human-Hands-Front-Back.jpg (check the licence line) |

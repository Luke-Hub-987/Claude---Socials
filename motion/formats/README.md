# One idea, several formats (29 Dec)
Plan and council: `ideas/2026-12-29-repackage-one-idea-many-formats.md`. Finished videos go in chat, not in git.

0. **Run `check_sync.py <raw> <keep.json> <cut_v.mp4> --wav cut.wav` before adding any graphics (P309).** ffmpeg's `select` always keeps the picture in the raw order. If a line moves (a second opener to the front, the ask to the end), cut the picture with trim + concat, piece by piece, the same as the sound.
1. Cut the take with `motion/wa/cuts.py` (CUT_GAP=0.22), then background removal with Robust Video Matting (rvm_mobilenetv3_fp32.onnx, downsample 0.375, on the CPU about 4 frames a second).
2. `compose.py green|split <work> <out.mp4> [--stills 1,5]`: the two talking versions from one scene list timed to the words.
3. `shots.py <work> <out dir>`: the one-shot and the quick cuts, no talking, natural sound.
4. `torc.py <work> <out.mp4>`: Torc, clips in order.
5. `takes.py <cereal|bread|coffee|pasta|...> <work> <out.mp4>`: the other four takes, four looks (food around him, green screen, split, match-day board). `cut_take.py` makes the cut. `plain.py` makes the title-only version.
6. `oneshots.py <work> <out dir> [n ...]`: a 7.5 s one-shot for each January script. No sound; add one in the app.
7. `check_final.py <cut_v.mp4> <cut.wav> <finished.mp4>`: lips and sound on the finished file, after the graphics.
8. `carousel.html` + `carousel.js`: the 6 slides (paths are relative to the work folder's `car/`).
iPhone clips are HDR: convert with zscale + tonemap mobius (npl 203), then brightness -0.05, contrast 1.04, saturation 0.82.

## Photos to clear before posting
| Photo | Used in | Source |
|---|---|---|
| 3:45 pacer | green, split, slide 1 | Atlanta Track Club, atlantatrackclub.org/katrin-aragon |
| Walking legs (cropped, no face) | green, split, slide 2 | outsideonline.com, 'hitting the wall' article, cropdroppingout.jpg |
| Dublin 2015: start, legs, Fitzwilliam St | green, split, slide 5 | the42.ie article 2410143 |
| Pack with pacer | green, split, slide 4 | MPR News, Twin Cities pacers, 5 Oct 2026 |
| Runners from above | green, split | onepeloton.com, hitting the wall |
| Palm | green, split, slide 3 | Wikimedia Commons, Human-Hands-Front-Back.jpg (check the licence line) |

### The four takes and the one-shots (29 Dec, evening)
| Photo | Used in | Source |
|---|---|---|
| Bowl of Rice Krispies | cereal | mashed.com |
| Spaghetti bolognese; potatoes | cereal, pasta, pasta one-shot; bread | recipetineats.com |
| Sliced loaf | bread, bread one-shot | kingarthurbaking.com |
| Lettuce, bowl of rice | bread, cereal | loveandlemons.com |
| Orange juice | coffee, pasta | healthline.com |
| Latte and black coffee | coffee | Wikimedia Commons (check the licence line) |
| Newtownshandrum hurlers training under lights, 2003 | cereal, bread, coffee, cereal one-shot | the42.ie, "london hurlers" article, 2015 (press photo) |
| Player on all fours | bread, cramp one-shot | aip.org, "World Cup showcases elite players" (press photo) |
| Floodlit soccer pitch from above | bread | inkl.com, "Some guts, no glory" article |
| Hurlers at night | bread | Irish Times (Inpho or Sportsfile); licence it or swap it |
| Bagel, banana, oranges | coffee, pasta | 8 Dec stock folder |

# One idea, several formats (29 Dec)
Plan and council: `ideas/2026-12-29-repackage-one-idea-many-formats.md`. Finished videos go in chat, not in git.

0. **Run `check_sync.py <raw> <keep.json> <cut_v.mp4> --wav cut.wav` before adding any graphics (P309).** ffmpeg's `select` always keeps the picture in the raw order. If a line moves (a second opener to the front, the ask to the end), cut the picture with trim + concat, piece by piece, the same as the sound.
1. Cut the take with `motion/wa/cuts.py` (CUT_GAP=0.22), then background removal with Robust Video Matting (rvm_mobilenetv3_fp32.onnx, downsample 0.375, on the CPU about 4 frames a second).
2. `compose.py green|split <work> <out.mp4> [--stills 1,5]`: the two talking versions from one scene list timed to the words.
3. `shots.py <work> <out dir>`: the one-shot and the quick cuts, no talking, natural sound.
4. `torc.py <work> <out.mp4>`: Torc, clips in order.
5. `takes.py <cereal|bread|coffee|pasta|...> <work> <out.mp4>`: the other four takes, four looks (food around him, green screen, split, full-screen photos with him in a window). **First `tighten.py t_x t2_x` (P317) takes out the pauses.** **The Oren and Miranda look (P314): `cereal-cut` and `coffee-cut` (him full screen, then full-screen photos), `bread-small` and `pasta-small` (him in the corner). These use the press photos in `px/r/`; what to license is in `PHOTO-LICENCES.md`.** `cut_take.py` makes the cut. `plain.py` makes the title-only version.
6. `oneshots.py <work> <out dir> [n ...]`: a 7.5 s one-shot for each January script. No sound; add one in the app.
7. `check_final.py <cut_v.mp4> <cut.wav> <finished.mp4>`: lips and sound on the finished file, after the graphics.
8. `carousel_photo.py <work> <out dir>`: the pasta and cereal photo carousels, 6 slides each.
9. `studies.js <work> <out dir>` + `studies.html`: the studies carousel in Miranda's shape. Photos and cut-outs in `st/`, PubMed pages in `rc/`.
10. `carousel.html` + `carousel.js`: the 6 slides (paths are relative to the work folder's `car/`).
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

### The four takes, the one-shots and the two photo carousels (29 Dec, night; P311)
Every photo below is free to use, on Pexels or Wikimedia Commons. **Pexels needs no credit. Commons photos usually do: check the licence line on the file page and put the name in the caption.**
How to find more: web search with `pexels.com` as the only domain, take the number at the end of the page address, then `https://images.pexels.com/photos/<number>/pexels-photo-<number>.jpeg?auto=compress&cs=tinysrgb&w=2200`.

| Photo (`px/h/`) | Source |
|---|---|
| pasta_side, pasta, pasta_bowl, pasta_table | Pexels 17499766, 17499948, 18411462, 4057740 |
| loaf, slice | Pexels 6605208, 6935682 |
| spuds, rice, leaf | Pexels 9862286, 17563535, 1352199 |
| coffee, coffee_wood | Pexels 5836617, 7855564 |
| bagel, oj, oj_top | Pexels 28056716, 6412586, 7655903 |
| banana, oranges | Pexels 5915424, 30004656 |
| night, stadium, runs (rugby training in Dublin, cropped off the ball) | Pexels 16826138, 20496252, 33758973 |
| clock, milk, scale, plate | Pexels 707582, 5947086, 7991911, 3434517 |
| spud, dusk, road | Pexels 4110468, 12688688, 16980804 |
| fridge, tired, down, cup | Pexels 10379533, 7298629, 9517935, 34089573 |
| cereal (real Rice Krispies) | Commons: Kellogg's Rice Krispies, Toasted Rice Cereal, with milk.jpg |
| club2 (West Kerry semi-final 2021), catch (Luxembourg v Belgium hurling) | Commons: Castlegregory v An Ghaeltacht West Kerry Semi Final 2021.jpg; Hurling Szene zwischen Luxemburg GAA und Belgium GAA.jpg |

**Credit line for the caption (the 3 Commons photos are CC BY-SA 4.0, so a name is required):**
- Any cereal post: "Cereal photo: Th78blue, CC BY-SA 4.0"
- Pasta reel: "Match photos: Kerryforsam and DavidSpy, CC BY-SA 4.0"
- Pasta carousel: "Hurling photo: DavidSpy, CC BY-SA 4.0"


# Working Athlete car reels (P278, P280 v2)
Raw takes from the Drive folder (gdown by file id; not committed). One take per script, filmed in 1 to 2 sentence beats on the front camera.

1. Transcribe: faster-whisper medium.en with word times (one json per take).
2. `cuts.py <wav> <tx.json> <end>`: keep segments (v3: pauses over about 0.25 s cut; 0.15 s tail after each phrase's last sound, 0.08 s before the next; `--report` flags any clipped ending). Check the eye-line at every cut with a frame tile before rendering. The follow outro is cut.
3. `build_wa.py <id> <work>`: settings in `reels_wa.json` (source, OST lines, caption y under the chin, `dy` to move a high take down, face centre after the flip, punch-in times, caption spellings, the top cards and the spoken anchor that starts each). `cards_wa.py` draws the cards (photo, split tick/cross, trio, nutrition label, text) from `<work>/img/`.
4. QA stills at 1, 16 and 32 s and at every prop beat.

| Reel | Take | OST (pill, whole reel) | Cards (top zone) |
|---|---|---|---|
| 05 protein bar | 1sPB-e | Why a 5pm protein bar / ruins 7pm training | Fulfil front; the label (carbohydrate 15.9g, of which polyols 13.1g, as Luke read it); a Rice Krispies Square; the swap (square at 5pm, bar after training) |
| 01 calf cramp | 1xVCey | Where 70-minute calf cramp / actually starts | cramp on the pitch; banana (30 to 60 minutes); tired legs; stretch it; 6 jelly babies vs a slice of orange; calf raises 3 x 15 |
| 02 Sunday pints | 16dclp | Post-match pints without / dead legs on Monday | pint and Tayto; half the fuel 8 hours later; pasta first; a chipper vs 3 bags of Tayto |
| 03 unfit at 7pm | 13bLlU | Why you feel unfit / at 7pm training | the 1pm wrap; legs at 7pm; 1pm to 7pm; banana, jellies, crispy square; light lunch, heavy legs |
| 04 6am run | 1RNfhW | Where your 6am run / actually goes wrong | 6:05am in the dark; the watch at 3K; overnight; 20 minutes before; fast run, eat first |

## Image sources (Luke, 5 Dec: "I will worry about licensing later")
Retailer and article photos pulled with `pg.py` (og:image): Fulfil packshot and Rice Krispies Squares (Morrisons product pages), Jelly Babies bag (goodwoods.com), Tayto 6-pack (Morrisons), pint with Tayto (theirishroadtrip.com, left half of a composite), cramp stretch (fourfourtwo.com), calf raise (fitfatherproject.com), runners at dawn (inov8.com), watch (pocket-lint.com review). Wikimedia: Banana-Single.jpg, orange (Orange (fruit) page), French fries, wrap. Luke's own: the penne (G3). Added 8 Dec (v3): Tesco Chicken Caesar wrap packshot (onestop.co.uk) composited on a CC0 desk (StockSnap, Claudiu Sergiu Danaila); floodlit hurling squad (the42.ie, Newtownshandrum, brightened); exhausted player (aip.org); runner at night (trainingpeaks.com); Garmin Forerunner 165 run summary, 8.41 km at 5:09/km (DC Rainmaker review photo); latte and laptop (StockSnap CC0, Nolan Issac). The concrete-legs Gemini image is retired (Luke, 8 Dec).

Added 9 Dec (batch 3 v2, Pexels, free licence, by photo ID): floodlit astro 5-a-side 13907458; couple running in a winter park 6455662; push-up / burpee on a dark gym floor 4162487; plain white bagel 28056731; banana and honey on bread 7936716; orange sports drink 4720503. Cropped to 880 x 280 bands in `img/` (astro-night, park-runners, plank-floor, bagel-white, banana-honey, drink-orange), brightened.

**v5 template (9 Dec, P285):** `"pill_v5": true` (main pill font 46, padded to 800 wide, sub font 34, box y 545 to 730), card 880 x 280, captions on a rgba(0,0,0,.72) 10 px pill, take moved down 50 px (`dy`), `dropw` removes words a new in-point cuts through, `in_fade` softens the first cut.

Added 10 Dec (parkrun v2.1): two men running on a tarmac park path, Pexels 19203050 (img/park-racers.jpg). `panel_from_beat` hides the motion panel until that beat.

## Reference layout (154K/189K), `build_ref.py` + `reels_ref.json` (11 Dec)
`python3 build_ref.py <r01|r03|r04> <work dir>` (work dir holds raw/, txm/, img/, <tx_id>.keep.json; cuts via `CUT_GAP=0.35 python3 cuts.py`). Header photos to license before posting (P286):
- r01 xmas-plate.jpg: HelloFresh IE, hellofresh.ie/recipes/christmas-roast-turkey-dinner-670558739e048437c2cba090
- r01 xmas-run.jpg: Echo Live / PA, echolive.ie/nationalnews/arid-41542996.html (Stormont Christmas Day parkrun)
- r03 pb-porridge.jpg: Occasionally Eggs, occasionallyeggs.com/banana-porridge
- r03 stitch.jpg: Marathon Handbook, marathonhandbook.com/side-stitch-wont-go-away/
- r04 hyrox-run-lane.jpg: Concept2 blog, concept2.com/blog/2025-hyrox-world-championships-recap

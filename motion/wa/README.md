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

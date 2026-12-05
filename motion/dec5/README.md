# 5 Dec edits: 5 reels, no captions (Luke adds them)

Luke, 5 Dec: edit the 5 takes in the Drive folder with vivid images that make the viewer feel the pain, plus cards above his head for what / when / why / how much and race times; no captions.

| Reel | Take (Drive) | Out | Title (frame one, 3 s, Luke alone) |
|---|---|---|---|
| 05 noon plate | copy_4304D587 | `05-noon-plate.mp4` | YOUR 3PM KICK-OFF IS / LOST AT NOON / (NOT AT 2PM) |
| 08 HYROX | copy_DED6D163 | `08-hyrox-leg-day.mp4` | HYROX ISN'T LEG DAY. / FUEL IT LIKE YOUR / LONG RUN (2 HRS OUT) |
| 04 Mars bar mutiny | copy_89BC01C4 | `04-mars-bar-mutiny.mp4` | CUTTING CARBS COSTS / YOUR HARD RUNNING / A QUARTER (FOOTBALL) |
| 02 fuel theatre | copy_FB1AC5E7 | `02-fuel-theatre.mp4` | YOUR LEGS NEED TWO / WHOLE ORANGES AT / HALF-TIME, NOT A SLICE |
| Valencia sub-3:30 | copy_A52DCD3C | `valencia-sub-330.mp4` | HOW TO RUN A SUB-3:30 / VALENCIA MARATHON / (GELS AN HOUR LATE) |

## Pipeline
1. Download with gdown (the Drive connector stops at 10 MB) and transcribe (faster-whisper small.en, word times).
2. `python3 base5.py <work> <take> ["a-b,..."]`: pause cuts, retakes dropped (HYROX: the first "But the clock," and "send me"), upscale 720x1280 to 1080x1920, -14 LUFS.
3. `python3 build5.py <05|02|04|08|val>`: timelines in `reels5.py`, cards from `cards5.html` via `cards5.js`.
   - Frame one: Luke alone under the white title for 3 s (row 35).
   - Cards: white, top band (y < 740), clear of his face and body.
   - Full-screen images: slow push-in; landscape images go full width over a blurred copy.
   - A tag can sit on an image.
4. Check frames: `./sheet5.sh <video> <out.jpg> t1 t2 ...`.

## Images
Gemini slots G1 to G12 (prompts in `gemini-prompts.md`): put Luke's file in `<work>/gem/G#.jpg` and rebuild; the stand-in drops out and its stand-in card with it.

Stand-ins (CC, credit in the post caption if used):
- Concrete legs at floodlit training, sparks off the boots: Luke's Gemini set from reel 01 (0726, 0729).
- Spaghetti bolognese: HaJunkiyada, CC BY-SA 4.0 (Wikimedia Commons).
- Mars bar: Jacek Halicki, CC BY-SA 4.0 (Wikimedia Commons).
- West Stand entrance, Arsenal Stadium, Highbury: Julian Osley, CC BY-SA 2.0 (geograph, via Wikimedia Commons).
- Orange slice: rawpixel, CC0.
- Protein shake: Sandstein, CC BY 3.0 (Wikimedia Commons).
- City of Arts and Sciences, Valencia (Museo Príncipe Felipe x2, Àgora): Diego Delso, CC BY-SA 3.0 (Wikimedia Commons).
- Runner alone on a road (stand-in for 31K): William Murphy, Dublin Marathon 2009, CC BY-SA 2.0 (Wikimedia Commons). It isn't Valencia.

## Real photos from the web (Luke, 5 Dec: "I will worry about licensing later")
Found via web search, taken from each article's own photos (`pg.py` in the scratchpad: og:image + article images). Bing image results are unreliable from here, and the DuckDuckGo image API was refused by the permission check, so it isn't used.
- Valencia: valenciaciudaddelrunning.com race photos (runners in the streets, the blue line, runners at the City of Arts, the aerial over the course).
- 05: a player down with cramp being stretched (fourfourtwo.com cramp article).
- 02: a kid with an orange slice and the Lidl bag of oranges (scotsman.com / spond.com half-time orange pieces).
- 04: Wenger watching his first game, Blackburn v Arsenal, 12 Oct 1996 (Action Images, via shoot.co.uk; the caption strip cropped off).
- HYROX: article photos are posed, not pain, so G10 and G11 (Gemini) are still the way to show the wall-ball moment.

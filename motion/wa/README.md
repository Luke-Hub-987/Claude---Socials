# Working Athlete car reels (P278, P280)
Raw takes from the Drive folder (gdown by file id; not committed). One take per script, filmed in 1 to 2 sentence beats.
1. Transcribe: faster-whisper medium.en with word times (`tx.py` in the scratchpad pattern: one json per take).
2. `cuts.py <wav> <tx.json> <end>`: keep segments; silences longer than about 0.25 s cut to about 0.1 s of breath each side (car-noise floor + 22 dB). Check the eye-line at every cut with a frame tile before rendering.
3. `build_wa.py <id> <work>`: settings in `reels_wa.json` (source, OST lines, pill and caption y, face centre, punch-in times, caption spellings). Out: the MP4 and a cover PNG at 0.5 s.

| Reel | Take | OST | Status |
|---|---|---|---|
| 05 protein bar | 1sPB-e (71 s raw, 49 s cut) | Why your 5pm protein bar / kills 7pm legs | v1 sent 8 Dec for Luke's notes |
| 01 calf cramp | 1xVCey | Where 70-minute calf cramp actually starts | waiting on #05 notes |
| 02 Sunday pints | 16dclp | How to have Sunday pints without Monday legs | waiting |
| 03 unfit at 7pm | 13bLlU | Why you feel unfit at 7pm training | waiting |
| 04 6am run | 1RNfhW | Where your 6am run actually goes wrong (the run version was filmed) | waiting |

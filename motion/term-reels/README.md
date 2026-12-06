# Term reels in Miranda Shanahan's style (4 Dec, P263, P264)

Reel 01, protein-washing: take `copy_DE825836...mov` from Luke's Drive folder (66 s, HEVC 1080x1920, filmed in the car), cut to 53.3 s, -14 LUFS.

Pipeline, per take (work dir = scratchpad `ed/<reel>`):
1. `python3 base.py <work> <take.mov>`: pause cuts (0.25 s+, 0.07 s kept), loudnorm. No punch-ins (her look is a still frame with the backdrop moving).
2. `python3.13 mask.py <work>`: person matte from mediapipe `selfie_multiclass_256x256` (`seg.tflite`, not committed; download from storage.googleapis.com/mediapipe-models). Needs `libegl1`.
3. `node cards.js <work>/cards <card...>`: transparent overlays from `cards.html` (kicker + serif term, product cut-outs with white caption boxes, label line, comment card). Everything sits above y=790, clear of Luke's head.
4. `python3 build.py 01`: backdrop runs with a slow push-in, then Luke cut out, then the card, then lowercase white Inter captions (1 to 3 words, at chest height, from 3.0 s). Full-screen photo scenes drop Luke and keep his audio.

Reel 01 scenes: title over the snack shelf (frame one) -> Nature Valley Protein 10.5g -> + Oats & Honey 27g -> Fulfil 15.9g -> 13.1g polyols -> full-screen protein bars ("one of the most potent mistakes") -> full-screen rugby huddle (5PM the protein bar, 7PM legs heavy) -> CARBS BEFORE / PROTEIN AFTER -> the carbs line on the label -> PROTEIN struck out -> protein recovers / carbs burn -> PROTEIN-WASHING IS THE NEW greenwashing -> the comment card.

Caption fixes against the audio (checked with medium.en): "protein smacked", "2 bars of their normal oats have", "Fulfil", "sprinting" (both models hear "printing"); "potent" is what he said; "shite" shown as "sh*te".

Photo credits (Wikimedia Commons; put in the post caption):
- Snack bar shelf: User:Philrj, CC BY-SA 3.0 ("Retail grocery store shelf display of broad range of food bars...", 2013-04-19)
- Three protein bars: Mx. Granger, CC0
- Rugby training huddle: "Training session Stade francais 2013-04-19 t145008", CC BY 2.5 (author to copy from the file page before posting)
- Product photos: SuperValu Ireland (Luke OK'd, 3 Dec).

For the next 8 takes: film against a plain wall if possible (the car worked, but the cut-out is cleaner on a plain wall), top third empty, and a card set per reel in `cards.html`.

## v2 (4 Dec, Luke: "dark, dreary... not a full green screen"; P267, P268): `cards2.html` + `cards2.js` + `build2.py`
- Luke's car footage kept and graded brighter and warmer. No background swap.
- Frame one: PROTEIN BAR BEFORE TRAINING? over *Protein-washing*, the trophy arm (left) and the washing machine (right) either side of his head.
- Examples: Nature Valley and Fulfil cut-outs beside his head, with white headline boxes.
- Full-screen moments, hard cuts with a slow push-in:
  - petrol station (the mistake)
  - Dublin desk at 5pm
  - concrete legs at 7pm
  - Tesco aisle (turn it over)
  - the gallery (the big P word)
  - sparks (what your legs burn)
  - the moss bar (greenwashing)
- On Luke: THE SWAP / *Carbs before, protein after*; Sonia O'Sullivan and an Ireland footballer as photo panels at "the best athletes"; 3 real search results stacking in at "people will start checking"; then the comment box with the machine.
- Images: Luke's Gemini set and screenshots (Drive folder, IMG_0722 to 0735), kept outside the repo.
- Athlete panels (final): Sonia O'Sullivan with the tricolour and Johnny Sexton, from Luke (IMG_0736, 0737).

## Final (4 Dec, P269)
Title and THE SWAP in our white band with the red keyword (`make_title.js`); captions on the chest (y 1530), dark on the cream results page; search results on a blank page with Luke off screen; `base.py` drops wordless stretches (52.2 s).

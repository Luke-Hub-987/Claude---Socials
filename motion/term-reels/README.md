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

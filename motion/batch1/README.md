# Batch 1 reels (1 Dec)

Takes from Luke's Drive folder (3 HEVC 1080x1920 takes). `python3 build.py 01|02|03` edits one take end to end; `anim.html` + `render.js` draw the motion graphics.

| Reel | Take | Title card | Cutaways (full screen, Luke's audio underneath) | Top bands |
|---|---|---|---|---|
| 01 DEAD LEGS ON YOUR 6PM 10K AFTER WORK? (THE 4PM FIX) | DC04E8FD | b1-dead-legs-overlay-9x16.png | L_gap (lunch 5 hours out, the 1 to 4 hour window), L_bar (11 g carbs vs 31 g), L_card (the 4pm top-up by weight, twice), L_stack (75 kg = 75 g), L_last (6 jelly babies = 30 g) | stage 1-3, rehook, send |
| 02 NEVER STRETCH AFTER YOUR RUNS: GUILTY? (THE 10-MIN SWAP) | 016E1E45 | b2-never-stretch-overlay-9x16.png | S_trials (stretching no difference, strength injuries cut), S_card (the routine + 6 weeks, twice), S_routine (the 3 moves and the 10:00 timer), S_swap (stretch struck out, strength in) | stage 1-3, rehook, send |
| 03 DO 2 WEEKS OFF UNDO YOUR RUNNING? (12 RUNNERS TESTED) | 53DE0F12 | b3-2-weeks-off-overlay-9x16.png | C_14 (14 days crossed off, -9% treadmill, +6% heart rate), C_card (the dated Christmas calendar with paces, twice), C_held (2 a week for 15 weeks, oxygen test held), C_effort (same effort held, a third easier slipped) | stage 1-3, rehook, send |

Edit rules (same as `motion/first-10/reel/`): pauses of 0.25 s+ cut with 0.07 s kept each side; 1.00/1.07 punch-in after each sentence pause; frame one is the white title band only for 3 s (no captions before 3.0 s); Anton captions at chest height, numbers in yellow; cards keep everything above y=1380 so captions stay clear; -14 LUFS. "Have a good one" cut; the follow line kept as the last line.

Caption fixes against the audio (Whisper small.en mishears): 01 "31g of fat" (two other models heard "300"/"turn around": 31), "will feel like", "your weight's row is on it"; 03 "two weeks off at Christmas", "In one study", "6%", "save this", "December's effort". 02's "cut them by about a third" is as spoken (the review found injuries cut **to** about a third), so the graphic says "injuries cut" without a fraction.

Delivery: the Drive connector takes 10 MB, so the full 1080p finals go in the chat; `final-720.mp4` is a smaller copy.

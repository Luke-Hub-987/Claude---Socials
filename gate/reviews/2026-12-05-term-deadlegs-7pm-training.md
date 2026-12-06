# Gate review: 2026-12-05-term-deadlegs-7pm-training.md
Script hash: none (no packet built; graded from the script file and FACTS.md Snacks, Match day, Carb check labels)
Reviewed: 2026-12-05, independent (gate-reviewer), one pass
Mockup: none (no -phone.png named in the Gate fields or found in the repo)

| Test | Verdict | The line it rests on (quoted) | Why, and the exact fix |
|---|---|---|---|
| G2 | FAIL | frame_one: "Luke alone with the white band (make_title.js) and the series tag for 3 s" | There is no phone mockup to grade, and the "DEAD LEGS · 2" tag is a second line of words before 0:03, so shoot `node gate/shoot_frame.js` at phone size with the tag inside the band or held back to 0:03 (or Luke writes `luke_override: G2`). |
| G12 | FAIL | "WHY YOUR LEGS ARE / CONCRETE AT 7PM / TRAINING (IT'S LUNCH)" against "A lunch at 1 is 6 hours before a 7pm session" | The bracket answers its own WHY, and the why beat then says even a proper lunch is too far out, so the title points at the wrong cause; change the bracket to "(IT'S THE 6-HOUR GAP)" and rerun ost_check. |
| G21 | FAIL | "so the top-up fills the gap the guidelines leave." | Heard once, this is a clever turn: the guidelines don't leave a gap, so a stranger asks "what gap?"; say "A lunch at 1 is 6 hours before a 7pm session, outside the 1 to 4 hours the guidelines give, so the 5 o'clock top-up is what your legs run on." |
| G22 | PASS | "about 1 gram of carbs per kilo. At 75 kilos that's a banana, 2 slices of toast with jam and 2 jelly babies." | 25 + 40 + 10 = 75 g matches FACTS Snacks (top-up by weight). 5pm sits inside the 1 to 4 hours, 1pm to 7pm is 6 hours, and "as little as 11 grams" is the filmed bar's label (the 10.5 g Nature Valley rounds to the same figure). |
| G23 | FAIL | "top up around 5 too ... 2 slices of toast with jam" | At 5pm before 7pm training most of them are at a desk or in the car, nowhere near a toaster; make it "a banana, a flapjack and 6 jelly babies, about 75 grams" (FACTS: 25 + 21 + 30) and change the keep card to match. |
| G29 | FAIL | "Most people think eating light keeps you fast." | This is the noon plate's myth from the same day's filming ("Most players think a light lunch keeps them sharp."), so use the protein-bar myth instead: "Most people think a protein bar at 5 counts as eating before training." |
| P271 | PASS | "you're at the back of the group before the ball's even out" | Last in the run, in front of the group, in line one, with a picture word (concrete). |
| Row 32 | PASS | Title "(IT'S LUNCH)" against "Eat a proper lunch with carbs, but top up around 5 too" | The fix doesn't do what the title tells them to stop; the mismatch in the cause is graded under G12. |

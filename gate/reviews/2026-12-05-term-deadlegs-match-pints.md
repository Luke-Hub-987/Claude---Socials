# Gate review: 2026-12-05-term-deadlegs-match-pints.md
Script hash: none (no packet built; graded from the script file and FACTS.md The pints after a match)
Reviewed: 2026-12-05, independent (gate-reviewer), one pass
Mockup: none (no -phone.png named in the Gate fields or found in the repo)

| Test | Verdict | The line it rests on (quoted) | Why, and the exact fix |
|---|---|---|---|
| G2 | FAIL | frame_one: "Luke alone with the white band (make_title.js) and the series tag for 3 s" | There is no phone mockup to grade, and the "DEAD LEGS · 4" tag is a second line of words before 0:03, so shoot `node gate/shoot_frame.js` at phone size with the tag inside the band or held back to 0:03 (or Luke writes `luke_override: G2`). |
| G12 | FAIL | "WHY YOUR LEGS ARE IN / BITS AFTER MATCH / PINTS (IT'S DINNER)" | The bracket answers its own WHY, and the fix is "eat dinner", so someone could skip the reel and lose almost nothing; change the bracket to "(NOT JUST THE PINTS)" and rerun ost_check. |
| G21 | FAIL | "Eat a proper dinner with rice, pasta or potatoes before the first pint, and put protein in it." | The fix carries no amount, so the keep card holds nothing they couldn't remember (row 18); add a recovery carb figure to FACTS and say it at 75 kg (FACTS has none yet, so this can't be written from what's there). |
| G22 | FAIL | "and put protein in it. In another small study, alcohol cut muscle rebuilding by about a quarter, even with protein." | Heard straight after the instruction, the evidence undercuts it ("so why bother with protein?"); FACTS (Parr 2014) has 37% with carbs only against 24% with protein, so say "put protein in it, because in a small study alcohol cut muscle rebuilding by over a third with carbs alone, and by about a quarter with protein in." The Burke 2003 lines (half at 8 hours, caught up by 24 hours) check. |
| G23 | PASS | "Nobody's telling you to skip the pints" / "before the first pint" | Food in the clubhouse or pub before the first round is something they'd do, and there's no preaching. |
| G29 | PASS | "So it's straight from the pitch to the bar with a bag of Tayto for dinner, but Monday feels like a bus hit you." | It's a new picture with no line from the 5 Dec five or the other DEAD LEGS scripts, and nothing can be heard two ways. |
| P271 | PASS | "on Monday your legs are in bits while you're trying to look alive at work" | P271's own "legs in bits for work on Monday", in their words, in line one. |
| Row 32 | PASS | Title "(IT'S DINNER)" against "Eat a proper dinner ... before the first pint" | The fix does what the title points to, and the pints are never banned. |

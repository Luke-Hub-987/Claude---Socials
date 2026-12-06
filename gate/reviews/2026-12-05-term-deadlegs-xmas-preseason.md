# Gate review: 2026-12-05-term-deadlegs-xmas-preseason.md
Script hash: none (no packet built; graded from the script file and FACTS.md Two weeks off)
Reviewed: 2026-12-05, independent (gate-reviewer), one pass
Mockup: none (no -phone.png named in the Gate fields or found in the repo)

| Test | Verdict | The line it rests on (quoted) | Why, and the exact fix |
|---|---|---|---|
| G2 | FAIL | frame_one: "Luke alone with the white band (make_title.js) and the series tag for 3 s" | There is no phone mockup to grade, and the "DEAD LEGS · 5" tag is a second line of words before 0:03, so shoot `node gate/shoot_frame.js` at phone size with the tag inside the band or held back to 0:03 (or Luke writes `luke_override: G2`). |
| G12 | PASS | "HOW NOT TO BLOW AT / PRE-SEASON AFTER / 2 WEEKS OFF AT XMAS" | The how is held back, and 2 is the only number, so no rate reads as failure. |
| G21 | FAIL | "In another study, people cut to 2 sessions a week kept their fitness test score for 15 weeks" | Heard once, this leaves "which test? cut from what?", and the keep card gives no session length; say "In another study, people who cut from 6 sessions a week to 2, each 40 minutes and just as hard, kept their fitness for 15 weeks" (Hickson 1981) and put 40 MINUTES on the keep card. |
| G22 | FAIL | "Do 2 sessions a week over Christmas ... like Tuesday the 22nd and Tuesday the 29th." | Both dates are Tuesdays 7 days apart (true for 2026), so the example is 1 session a week, not 2; say "like Tuesday the 22nd and Sunday the 27th, then Tuesday the 29th and Saturday the 2nd" and fix the keep card's "E.G. TUE 22 DEC + TUE 29 DEC". Houmard's 12 runners, 14 days, about 9% and about 6% all check. |
| G23 | PASS | "at the same effort as your normal training" | Two sessions on their own over the break, with no kit or setup, is something they'd do. |
| G29 | FAIL | "You're the one blowing at the back of the first session back in January" | This is the retired "you're the one who" pain shape (P186, row 16), so cut "the one": "You're blowing at the back of the first session back in January, hands on your knees, while the whole panel watches." |
| P271 | PASS | "hands on your knees, while the whole panel watches" | Blowing at the back in front of the panel, in their words, in line one. |
| Row 32 | PASS | Title "AFTER 2 WEEKS OFF AT XMAS" against "Do 2 sessions a week over Christmas" | The title names their situation rather than telling them to stop anything, and the fix fills the break instead of contradicting a rule in the title. |

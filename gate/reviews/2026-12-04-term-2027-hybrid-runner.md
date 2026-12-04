# Gate review: 2026-12-04-term-2027-hybrid-runner.md
Script hash: none (term format, no packet built; graded from the script file and FACTS.md)
Reviewed: 2026-12-04, independent (gate-reviewer), one pass
Mockup: none named (term format has no Gate fields; G2 not graded)

| Test | Verdict | The line it rests on (quoted) | Why, and the exact fix |
|---|---|---|---|
| G21/G22 | PASS | "HYROX says its 2026 to 2027 season is planned for about 2 million athletes over 107 races. On Strava, strength training is now the third most common activity, up about 50 percent in a year." | Both trace to FACTS 2027 trends, with "HYROX says" as FACTS requires, and the 1 to 4 g/kg, 1 to 4 hours figure is the 2016 position word for word. |
| G12 | PASS | "2027 is the year of the hybrid runner, who spends half the week running but the other half lifting." | Neither the kicker nor the term gives away the fuel fix. |
| G23 | FAIL | "Fuel it like an endurance effort, with about 1 to 4 grams of carbs per kilo, 1 to 4 hours before." | Two ranges aren't an action (ledger row 21), and taken at its top end someone eats 4 g/kg an hour before a race, which isn't what the guideline means; fix: "Fuel it like an endurance effort, about 1 gram of carbs per kilo a couple of hours before, so 75 grams at 75 kilos." |
| G29 | FAIL | "2027 is the year of..." / "The misunderstanding is that..." / "It works because..." / "My bet is..." / "we'll email a race-day fuel plan for your weight" | Line one has the same shape as ballot FOMO's, the beat 3 and beat 6 openers appear in all 4 of today's scripts, "My bet is" opens fuel theatre's forward call, and the ask is close to word for word the 75-minute wall's ("a match-day plan for your weight"); fix: open with "The hybrid runner, half the week running and half lifting, goes mainstream in 2027", say beat 3 as "A gym race feels like a strength test, but your body treats it as an endurance one", start beat 6 at "An hour or more of hard work...", make the forward call "By the end of 2027, the hybrid runner will be normal", and make the ask "Comment HYBRID and we'll email your pre-race plate in grams." |
| 7 beats | PASS | "It works because an hour or more of hard work runs on stored carbs, whatever the venue." | Two named examples, a misunderstanding, the leg-day picture, the reversal, a real why and a forward call all come in order. |
| One ask, at the end | PASS | "Comment HYBRID and we'll email a race-day fuel plan for your weight." | It's the only spoken ask, and it's the last line. |

Known risks (not graded): the payoff is for a gym race, not a run, so it sits at the edge of the runners' lane; how long a HYROX takes isn't in FACTS, so never say "a HYROX takes over an hour"; the HYROX figures are the organiser's own; the file's "Soccer only" known-risk line was copied from batch 3 and is wrong here.

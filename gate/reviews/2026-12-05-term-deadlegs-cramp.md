# Gate review: 2026-12-05-term-deadlegs-cramp.md
Script hash: none (no packet built; graded from the script file and FACTS.md Cramp, Match day, Snacks)
Reviewed: 2026-12-05, independent (gate-reviewer), one pass
Mockup: none (no -phone.png named in the Gate fields or found in the repo)

| Test | Verdict | The line it rests on (quoted) | Why, and the exact fix |
|---|---|---|---|
| G2 | FAIL | frame_one: "Luke alone with the white band (make_title.js) and the series tag for 3 s" | There is no phone mockup to grade, and the "DEAD LEGS · 1" tag above the band is a second line of words before 0:03, so shoot `node gate/shoot_frame.js` at phone size with the tag inside the white band or held back to 0:03 (or Luke writes `luke_override: G2` if he wants it above the band from 0:00). |
| G12 | PASS | "WHY YOUR CALVES / LOCK AT 70 MINUTES / OF A MATCH (NOT SALT)" | NOT SALT rules one cause out but holds back the real cause and the fix, and 70 is the only number, so no rate reads as failure. |
| G21 | FAIL | "In one study, bananas barely nudged blood potassium, and only 30 to 60 minutes after eating them." | Heard once, this fails because no line before it mentions bananas or potassium, so a stranger asks "why bananas?"; change it to "Players eat bananas for cramp, but in one study they barely raised the potassium in people's blood, and it took 30 to 60 minutes." |
| G22 | FAIL (needs Luke) | "plus calf raises twice a week" | Everything else traces to FACTS: fatigue is the leading explanation (BJSM 2009), bananas 30 to 60 min (J Athl Train 2012), stretching is the acute treatment (Muscle Nerve 2016), and 30 g after the warm-up and at half-time (UEFA, Harper). Calf raises twice a week is "Our coaching" marked Pass, not "Luke to OK", so ask Luke "Do you OK calf raises twice a week as the strength fix, and how many reps?" and list it for him. |
| G23 | PASS | "stretch it out on the spot ... 30 grams of carbs after the warm-up and at half-time, plus calf raises twice a week" | A stretch, jelly babies and a calf raise use nothing they don't own, and the pickle juice is in the old way as the mistake, not the fix. |
| G29 | PASS | "Comment the minute your calves go, and I'll reply with where to put your carbs." | None of the 5 Dec five (noon plate, HYROX, Mars bar, fuel theatre, 75-minute wall) is repeated, "your man" is the VOC phrase P271 asks for, and the comment-reply shape is the series' on purpose (P266, P272). |
| P271 | PASS | "so you're flat on the grass while your whole team watches you try to stretch it out" | This is P271's own public moment (on the grass with cramp) in line one, with the team watching. |
| Row 32 | PASS | Title "(NOT SALT)" against "stretch it out on the spot ... 30 grams of carbs ... calf raises" | The fix never reaches for salt, so it can't contradict the title. |

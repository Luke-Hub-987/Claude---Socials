# Cold review: Christmas v2 (1 Dec)

No hook was supplied, so step 6 isn't scored. Repeat check: no posted reel on Christmas or time off. The 17 Sep injury script says "four days off costs you nothing in fitness", so any title has to keep it at 14 days. If it slides to "a few days off", it contradicts that script.

| # | Title | /9 | Must-passes | Strongest flop reason |
|---|---|---|---|---|
| T3 | WILL CHRISTMAS STEAL / YOUR RUNNING? / (YOUR BLOOD SHRINKS) | 7 | pass (just) | "Steal your running: steal what?" is this morning's dead "undo your running" with a new verb. FITNESS and 14 DAYS were cut to fit 20 characters, and that brought the hole back (test 3 = 0, test 5 = 0) |
| T1 | HOW FEW RUNS KEEP / YOUR FITNESS OVER / CHRISTMAS? | 3 | fail | Everyone guesses "2 or 3", and that's the payoff. The surprising half (keep the effort, not the miles) isn't in the title. No pulse word, no number, no sting |
| T4 | 2 WEEKS OFF RUNNING / AT CHRISTMAS: WHAT / DO YOU LOSE? | 3 | fail | The one-second answer is "fitness", so the question closes as soon as it's read. LOSE is a report word on line 3, and runners still doing 3 runs a week think "not me" (row 11) |
| T5 | WHAT DOES 14 DAYS / OFF RUNNING DO / TO YOUR BLOOD? | 3 | fail | Nobody worries about their blood over Christmas, so it fails "they already know it's their problem". It drops Christmas, the seasonal reason, and splits 14 DAYS from what it's counting |
| T6 | CAN 2 RUNS A WEEK / SAVE YOUR FITNESS / OVER CHRISTMAS? | 3 | fail | CAN is a hedge word, the title gives away the payoff's number, and every runner answers "yes, probably" in one second. SAVE (red) is on line 2 |
| T2 | HOW MANY RUNS KEEP / YOUR FITNESS OVER / CHRISTMAS? | 2 | fail | A search phrase with nothing broken and nothing at stake, so it gets forgotten |

Nothing reaches 8 as written.

**The one-second reads (T3, the only one where anyone stops):** the 4-hour marathoner thinks "I'm taking a week off, how bad is it?" and stops on BLOOD. The runner who has never raced thinks "steal what, my motivation?" and half-stops. The non-runner thinks "blood shrinks?" and stops. For every other title at least two of the three swipe: the non-runner on all of them, and the 4-hour marathoner because they've already guessed the answer.

**Levers:** only T3 has three: the enemy outside (Christmas), a moment they fear (the first January run) and a peak (blood). None has their number. T1, T2 and T6 have no lever at all. Grid and memory: only "your blood shrinks" would sit in diewithoutregretss' top row or be remembered an hour later.

## Top 3
1. **R1 (T3 fixed, below).** It keeps T3's stop and sting and fixes "of what?". It beats T3 because a stranger no longer has to work out what Christmas steals.
2. **T3 as written.** It's the only one with a pulse word on the top line, a sting and a non-runner who stops. It beats T1 because T1's answer is a guess anyone gets right.
3. **T1.** HOW FEW at least hints "fewer than you think". It beats T4 because T4's question is answered by the word "fitness" before anyone has finished reading it.

## Rewrites (run `gate/ost_check.py` at 7.0vw before Luke sees them)
- **R1: WILL CHRISTMAS STEAL / YOUR FITNESS? / (YOUR BLOOD SHRINKS)** (20/13/20), STEAL red. **8/9.** Test 5 = 0 (no number). Test 4 is soft: it holds only if line one says "14 days off" and "trained runners, about 5% less of the watery part of the blood" within 20 words. Without that, "how long?" goes unanswered and it's a 7.
- **R2: WILL CHRISTMAS STEAL / YOUR FITNESS? / (DAY 14: LESS BLOOD)** (20/13/20), STEAL red. **8/9**, but the points move: test 5 passes, and test 3 is at risk on "day 14 of what?". Use it only if a cold read gets "14 days off" without help.

**Truth limits for every version:** Houmard tested trained runners, Hickson tested young adults who weren't runners, and "fitness" means VO2max, not race time (Houmard 1993). Never "your blood" as if it had been measured in 4-hour runners. Never "keeps your race time".

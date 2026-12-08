# Review, 8 Dec: Working Athlete batch 1 (#01 to #05), IG trial reels, final numbers (Luke's screenshots)

All five went out as Instagram trial reels (P276) in the v3 template (P281): top proof card, persistent blue pill, chest captions.

| Reel | OST | Length | Views | Viewers | Skip | Avg watch | Likes | Saves | Shares | Comments | Follows |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **#01 calf cramp** | Where 70-minute calf cramp actually starts | 0:48 | **1,879** | 1,384 | 38.0% | **15 s** | 26 | **9** | 0.3% | 0 | 0 |
| #04 6am run | Where your 6am run actually goes wrong | 0:46 | 1,296 | 754 | **33.5%** (best) | 13 s | 7 | 3 | 0% | 0 | 1 |
| #03 unfit at 7pm | Why you feel unfit at 7pm training | 0:38 | 662 | 344 | 45.4% | 10 s | 3 | 1 | 0% | 0 | 0 |
| #02 Sunday pints | Post-match pints without dead legs on Monday | 0:39 | 580 | 293 | 36.6% | 9 s | 2 | 0 | 0% | 0 | 1 |
| #05 protein bar | Why a 5pm protein bar ruins 7pm training | 0:49 | 144 | 123 | **65.9%** (worst) | 4 s | 0 | 0 | 0% | 0 | 0 |

## What it says (Luke's reads, kept as he wrote them)
1. **#01 is the winner:** a real pitch photo up top plus a myth killed (banana and salt against 6 jelly babies) drove the saves and the only shares.
2. **#04 had the best hook (33.5% skip) but no surprising payoff anyone would send.**
3. **#03 lost scrollers early:** a static food photo up top and a soft "Why..." OST.
4. **#02 converted a follow, but watch time dropped at 9 s,** right where "In one study..." slowed the reel down.
5. **#05 is the critical lesson:** a branded Fulfil wrapper next to Luke's face, under a Fulfil packshot in the top card, read as a sponsored ad in frame one and was swiped instantly (65.9% skip, 4 s). Also our error: Luke's numbers (15.9 g carbs, 13.1 g polyols) are the **Peanut & Caramel** bar (FACTS, SuperValu label read 3 Dec), but the card showed the Salted Caramel packshot.
6. **0 comments on all five,** even #03, whose last line was a question. The question needs a pinned comment to start the thread.

## Rules this turned into (P283, OS section 7, `gate/wa_check.py`)
1. No branded product or logo in frame one (0 to 5 s): the top card is a raw sport, match, race or life photo; Luke's hands hold nothing branded; props come in from 7 s.
2. 26 to 33 s, 80 to 105 words: disaster (0 to 5 s), myth killed (5 to 12 s), one exact-number swap (12 to 25 s), punchline (25 to 30 s). Never "In one study...", no polite tails.
3. Proven open-loop OSTs only: "Where [failure] actually starts", "Where [session] actually goes wrong", "What to eat before [time or event]". "Why..." only for an ultra-sharp myth kill.
4. Every script ships with a 2-sentence keyword caption and a 1-line pinned comment.

Batch 2 (record 9 Dec): `ideas/working-athlete/2026-12-09-teleprompter-wa2.md`.

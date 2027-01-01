# The scorecards (P315, P319; Briar's method, 30 Dec)
A scorecard is Luke's corrections turned into questions. Work is graded against them before he sees it, fixed, graded again, and only then sent. If it can't pass, say which question and at what second.

| When | Command | Questions | Passes at |
|---|---|---|---|
| Choosing ideas | `python3 eval/ideas.py` | One thing in the first frame? Does it make me question something I've always assumed? Is the answer new? | 3 of 3 |
| Script written | `python3 eval/score.py` | 7 lines | All 7 |
| Edit finished | `python3 eval/edit.py <video> eval/match/<name>.csv` | Something new every 4 seconds; no quiet gaps; no blank, white or empty screens; something pops in for the hook; the picture shows what he's saying | Average over 90, nothing under 70, and no yes/no fail |
| Story that asks for an answer | `python3 eval/story.py` (a row per version in `stories.csv`) | The first line hits a want from the Life-Force 8 (fear, shame, winning, food); it tells them something they hadn't thought of; they get something for answering, and it's on the photo; the box doesn't repeat the photo; photo and box are about the same thing; one short question; the reply gives it before the link; the box fits without covering a face | 8 of 8 |
| Page bio | `python3 eval/page.py "<bio>"` | Fits 101 characters; a real result with a number before 'See more'; two or more numbers; says exactly what they get; says it's free; opens on runners, not us | 6 of 6 |

**Anything new we send (a story, an email, a podcast clip) with no scorecard gets one first** (Luke, 1 Jan: "I thought the evals should be reviewing these so I don't have to correct you"). Test it on what he has already sent back before trusting it.

**Yes/no fails for an edit** (`checks.csv`): lips out of sync, a stock photo, a readable surname on someone struggling, text over a face. One of these sends it back whatever the score. `cleared` is separate: it can pass and still not be allowed out until the photos are licensed.

## Did the edit scorecard agree with Luke?
| Versions | What Luke said | What it said |
|---|---|---|
| 6 from 29 Dec | "fucking shit", "blank, dead, white, quiet spaces" | All 6 sent back, 41 to 88. Quiet gaps in all 6, white screens in 3, nothing popping in for the hook in 2 |
| 4 from late 29 Dec | "Don't really like the stock photos" | Bread sent back at 75. The other 3 scored 96 to 99 and fail on the stock photo question |
| 4 from 30 Dec | "really, really good" | All 4 pass, 97 or 98 |
| 3 it had never seen | | 3:45 green screen sent back (13 quiet gaps); quick cuts pass; plain cereal sent back (12 quiet gaps) |

**One question was wrong.** I'd asked for 3 things to arrive in the first 3 seconds. That sent back bread and pasta, which Luke likes, so it's now "something pops in". When it disagrees with Luke, the question changes.

| 5 from 30 Dec, rebuilt | (waiting) | 96 to 99. On the first pass it caught empty sky in 2 of them, fixed and graded again |

**A question it missed (30 Dec):** Luke saw empty car roof above his head in videos it had passed at 97. "Empty" now counts as blank: car roof scores about 0.02 on detail and a photo about 0.57, and anything under 0.035 loses points.

## Do the idea questions find our good ones?
44 posted reels, skip rate, lower is better: 3 of 3 = 33.9%, 2 of 3 = 43.2%, 1 of 3 = 43.8%, none = 50.9%. Since 10 Nov, the 4 lowest-skip reels all score 3 of 3.

**What it can't do**
- I answered the questions on the old reels after I'd seen the results, so the real test is January's posts, scored before they go out.
- "The picture shows what he's saying" is my own eye. Luke changing one of my marks is the most useful thing he can do for it.
- It keeps our work at the standard Luke has already said yes to. It doesn't predict views.

## Each batch
1. Before scoring ideas, find 5 videos already out there on each topic and keep the links (`seen` in cards.csv). If all 5 say what we'd say, the answer isn't new.
2. Ask Luke which ideas he'd film before showing him the scores. If his picks score low, find what they have in common and make it a question.
3. A new correction from Luke replaces a weaker question. Never more than 5 graded and 4 yes/no on an edit: the 33-test gate died of length.

**Limit of the story scorecard (1 Jan):** the team sport story passed 8 of 8 and got 0 answers on its first evening; the race and goal time ones got 15. It checks the writing, not whether that audience wants the offer. Real answers go in the `answers` column of `stories.csv`, and they outrank the score.

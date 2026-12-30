# The Oren and Miranda look, the studies carousel, and the scorecard (29 Dec)

## What they do, and what we take
| They do | We do |
|---|---|
| Oren sitting down: him full screen, then a full-screen picture on nearly every phrase | Cereal, `takes.py cereal-cut`: 20 changes in 43 seconds |
| Oren's green screen: him small in the bottom corner, the picture fills the screen, dark at the bottom | Bread, `takes.py bread-small` |
| Miranda: a small plain line, then a big old-style title, gone after 3 seconds | Same on both |
| Both: a drawing by hand at the main point | The day plan, the bar chart, the week |
| Miranda's carousel: tiny pictures between the words, then one claim a slide with proof under it | 4 studies worth saving if you train after work, `studies.html` |
| Props around the head at the start | **Left out.** Our busy first frames lose 50% in the first 3 seconds, the simple ones 38% |
| Small captions mid-screen | **Left out.** Luke adds his own (P291) |

Ours, not theirs: his car, real GAA photos, food from the press, times on every plan.

## The studies carousel (series: "studies worth saving if you...")
Next ones: ...play GAA, ...have a marathon this spring, ...get cramp.
**Caption:** 4 studies worth saving if you train after work. Two hard sessions can hold your fitness through a busy patch, and a banana won't stop a cramp. Your own times to eat are free at the link in our bio. Studies: Hickson and Rosenkoetter 1981, Balsom 1999, Miller 2012, Pugh 2018.
**Pinned comment:** Which one do you want a video on?

| On the slide | From |
|---|---|
| 6 days a week for 10 weeks, then 2 days for 15 weeks, VO2 max held, 12 people | Abstract, PubMed 7219129. Same effort and length. Some did 4 days, some 2. Young adults, not trained runners |
| 6 players, about 33% more | Abstract, PubMed 10090462. About 65% carbs against about 30% |
| Banana: 30 to 60 minutes, barely | FACTS, PubMed 23182013 |
| Cramp is mostly tired muscle, stretch it | FACTS, Miller and others |
| About 24g an hour, 96 runners; plan for 60g | FACTS, Pugh 2018, and our tool |

Two of the four show the real PubMed page. The other two show the quote word for word, because PubMed and Europe PMC both blocked the screenshot.

## The scorecard (`eval/`)
**30 Dec: this is now three scorecards, for ideas, scripts and edits. `eval/README.md` is the current version (P319).**
Anthropic's eval folder is for apps that call a paid model thousands of times, so installing it as it is wouldn't check a script. We took its method: write down what good looks like, test the checks on old results, send work back until it passes, drop checks that stop working.

**Tested on our 44 reels with a skip rate (average 42.3%, lower is better):**
| Check | With | Without | Kept? |
|---|---|---|---|
| One person or thing in the first frame | 38.4% | 49.9% | Yes, the strongest |
| Answer already posted or widely known | 46.6% | 40.3% | Yes, so the answer has to be new |
| Goes against something they believe | 40.4% | 43.4% | Only with the two above: all three is 33.9% against 44.8% |
| A number or time in the title | 42.1% | 42.5% | No, makes no difference |
| Title starts How, What or Why | 42.4% | 42.2% | No for skip. Saves are double (1.4% against 0.7%) |
| Short title | 42.5% | 40.9% | No |

**Limits:** I labelled the 44 myself and knew the results, and October had bigger marathon traffic. So it keeps us consistent; it can't predict views. Saves need numbers to keep (saves review, 19 Nov), so that's a fourth check.

**7 lines** (`python3 eval/score.py`): one thing in the first frame; goes against a belief; answer is new; something to keep; says what the title promises; ask matches the free tool; sounds like Luke.

**January's ten: 6 pass, 4 sent back (4, 7, 9, 10), all because we've posted that answer since mid-November.** They stay as one-shots, and get filmed only if the one-shot wins. It also caught that script 7 never said "wall". Fixed in the script and the teleprompter.

**Every Monday:** add each result as a line in `eval/posts.csv`, then run `python3 eval/test_checks.py`. A check that stops separating good from bad comes out. No more than 7 lines, ever: the old 33-test gate died of length.

## The Sweat Equity advice, line by line
| Advice | Status |
|---|---|
| Test ideas as one-shots; several formats; compare on trial reels | In the calendar |
| Own a term | The hand plan |
| A quest | Art O'Neill, 15 Jan |
| Titles that state or compare, not "what is X" | Done in the January titles |
| Named series people come back for | **Was missing.** Three now: The hand plan (race times), Studies worth saving (carousels), What happened you? (podcast stories) |
| Something only you have | **Was missing.** Two men with office jobs who train after work and show what they ate. Show the car, the press, the lunch |
| Under 50% stay past the hook? Fix the hook first | **Added.** Skip over 50%: new first 3 seconds, same body. Skip fine but watch time low: find the second they leave and re-cut there |
| Make more of a winner, fast | **Added.** A winner gets a second format within 7 days |
| Jump on events | **Added.** GAA league weekends, the Six Nations, spring marathons. One a fortnight, only where we've a real food answer |
| Monthly sheet: which series brought emails | **Added** to the first Monday of the month |
| Video carousels | **Added.** Wed 13 Jan, Luke's race food: 4 clips of 3 seconds each |

## Second-order thinking (Miranda)
Everyone in running food now says "take more carbs". **So what happens next?** People know the number and still don't know what to eat at 6pm from their own press. That's the open space: real food, real times, for people with jobs. Gel brands can't say "have a bowl of cereal". **After that,** others will copy the food, so what's left that's ours is the free tool with their own times, and the two of them.
Before a topic goes on the list, one question: everyone's saying this, so what will people need next?

## Council, short
- **Contrarian:** the look is borrowed. If the words are weak it's a nicer video with the same result. The plain version stays in the test.
- **Assumption-ripper:** Oren and Miranda talk to marketers who save everything. GAA players might not.
- **Expansionist:** the carousel shape works for every sport we cover, with no filming.
- **Outsider:** I'd stop for the bread one. The title's bigger than anything else on the screen.
- **Executor:** cereal 6 Jan, bread 10 Jan, carousel 5 Jan. Nothing new to film.
- **Verdict:** go. The two new cuts replace the first cereal and bread edits; the old ones are held, not deleted.

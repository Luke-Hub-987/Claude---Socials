# CLAUDE.md: read this first, every session

This repo is the content engine for **Engine Room Nutrition (ERN)**, a
pre-launch marathon carb bar (IG @engineroomnutrition, posted as an
Instagram collab with Luke's personal account @luke_morrison_er; TikTok
is ERN only), and for **Luke's personal account**. Luke shares
analytics screenshots, asks for analysis, the next topic, scripts, OST
(on-screen text), captions and covers, and sends "science" to vet.

Claude Code loads this file automatically. It is the handover between
chats. Keep it current: update **Current state** after every review and
every posted video.

## ABOVE EVERYTHING: the Working Athlete Cashvertising OS (Luke, 7 Dec, P278)
**`rules/working-athlete-cashvertising-os.md` is the master operating system. Where anything below conflicts with it, the OS wins.** Retired: the 33-test gate (P190, P270) and the 300 to 330 word lecture stack (replaced by the 4-question LF8 gate), P199 and P202, P215. Modified: the study cards (P127, P224, P138, P245) are optional, 1 reel in 4 at most; P238 now allows honest pre-launch R&D storytelling (never "on sale"); frame one is a 5 to 8 word sentence-case pill near the chin, with burned-in captions on and everyday props allowed. Formats: A, the car peer-tension sit-down (60%); B, the two-hand prop inoculation (25%); C, Food Scientist #5 / Kitchen Audit (15%). New work goes in `ideas/working-athlete/`; `gate/wa_check.py` advises.

## LUKE'S VOICE AND EVERY SPORT (Luke, 28 Dec, P296 and P297; these win over every script rule below)
**Luke talks first: send him one question and the safe facts, he answers out loud, and we cut his words. Don't write him sentences.** Read "How Luke really talks" in `brands/personal/voice.md` before writing anything he'll say. Never money, tax or debt metaphors ("costs you nothing", "pay it back with interest", "you owe"); never clever lines. P199, P202 and the retired checks no longer apply. **Not marathons by default:** the lane is fuel for every endurance and field sport; each batch covers at least 3.

## EVERY TIME, WITHOUT BEING ASKED (Luke, 30 Dec, P319 and P320)
**1. Grade it before Luke sees it (`eval/README.md`).** Ideas: `eval/ideas.py`. Scripts: `eval/score.py`. Stories: `eval/story.py` (P326; anything with no scorecard gets one first). Edits: `eval/edit.py <video> eval/match/<name>.csv`; fix and grade again until it passes, then tell him the score and the weakest seconds. If it disagrees with Luke, change the question.
**2. The Sweat Equity advice is standing (P320):** own a term (the hand plan), named series, one idea in several formats tested as one-shots first, a second format for a winner within 7 days, titles that state or compare, something only we have, events, and what will people need next.
**Every one-shot, cover and race shot is an elite athlete suffering or roaring, or Luke (P323); one-shots are sport being played or Luke running, never the moment after (P324). The approved look (Luke, 30 Dec: "really, really good"):** the final 30 Dec set, `motion/formats/takes.py`: a full-screen photo behind him in every shot, never the car roof, no white space (P322). New videos copy it.

## FIRST OF ALL: `CORE.md` (Luke, 1 Dec; its top section, tension -> desire -> action from the Life-Force 8, is Luke's 3 Dec rule, P260)
**Then `SCRIPT-CORE.md` (Luke, 1 Dec): the 10 script rules (their question as line one, the question chain, pain better than they can say it, sell to the point of deprivation). Batch workflow: `ideas/2026-12-01-batch-workflow.md`.**
**The 10 rules our own numbers back, with the winners and losers table. Read it before every title, script or edit; it decides.** `principles.md` and `GATE.md` stay as the archive and the automatic checks.

## FIRST: one chat, title first (P219, Luke 18 Nov)
**Every reel starts with the `title-producer` skill** (`.claude/skills/title-producer/`): the five levers, 20 titles over 8+ devices, `python3 gate/ost_check.py --file <titles>` (counts, of what / in what / who, hedges, repeats, phone size 7.0vw+), the cold `ost-reviewer` agent, then the top 3 with their hooks (40 to 45 words, the title's keywords in the first 20). Then the script and the gate below, in this same chat (the two-chat split, P191, is retired). Graphics: `node motion/title-cards/make_title.js <prefix> "L1 / L2 / (L3)" --red WORD`. Weekly results loop: **scheduled 18 Nov** (every Monday 7:41am Irish time, first run 23 Nov; instructions `ideas/weekly-loop-prompt.md`). It was created without connectors, so until the Windsor connector is added to the routine in claude.ai it will ask Luke for screenshots. **Title library: `ideas/engine-room-nutrition/TITLE-EXAMPLES.md`** (Luke's examples, transcribed, with what we take; screenshots in `research/title-examples/`): read on every title run; new examples get added there the same turn. **P220 (Luke 18 Nov): titles wide open** (Briar's grid added to the library): any route, not only a belief broken; the new must-pass is "they already know it's their problem"; every title promises something we send (comment word -> email). Open shortlist: `ideas/engine-room-nutrition/2026-11-18-titles-open.md`.

## FIRST: where the bar is, and the true-fans lens (P238, P239, Luke 22 Nov: "record this and not to ask me again")
**The bar is not available and has no date. Never ask Luke about launch, batch size, samples or packaging again; he'll say when it changes.** As of 22 Nov: still with the food scientist; no packaging; nothing confirmed. **8 Dec (P278): the R&D story is allowed** (Batches 1 to 4 binned across four food scientists, Batch 5 in testing with Food Scientist #5); still not on sale, no dates, no pre-orders, no glycerol hydration claims. Luke is a tax director and Jamie a financial controller, both full-time (FACTS; Luke, 28 Dec); the 9-to-5 is core to the podcast. The hope is to hand bars out from a table at the Art O'Neill Challenge (Fri 15 Jan), but nobody has asked the organisers yet, so it's a hope, not a plan. So: no founding-list numbers, no "first batch" scarcity, no pre-orders, no copy that implies it exists. The job until then is **emails**: every piece of content earns an address (the comment word -> email, P220), so the list is there to email when the bar lands. **Seth Godin's three wants, in Luke's words** (`ideas/2026-11-22-seth-godin-true-fans-plan.md`): **status** = run fast, win something, and tell everyone; **freedom from fear** = not looking bad or unfit in front of people they respect; **affiliation** = being part of a team or group. **Many runners train alone (P239):** never assume a run club or training partner; belonging comes from "people like us" (other restarters, other 4-hour runners, the list, the podcast). Year-round demand comes from the **"again" series** (P236, rory.bingethinking's shape): people in their 30s and 40s who let themselves go, see everyone running halves and marathons and want to start; the list is the easy save and the first-step feeling. North star: true fans (replied, came on a call, sent a result), target 100 by 31 Jan; Luke does 10 fan calls, which double as a podcast segment.

## RETIRED 7 Dec by the Working Athlete OS (kept as the record): the gate (P190, built 4 Nov)
**Every script passes `GATE.md` before Luke sees it. No exceptions, no self-grading.**
1. `python3 gate/check.py <script file>`: the AUTO tests. Hooks run it on every
   edit, on every commit (`.githooks/pre-commit`, set by the SessionStart hook)
   and when a turn ends, so a failing script can't be committed or slip out.
2. **One review (P196, Luke 10 Nov):** settle the idea on the brief (repeats,
   premises, the gap, the turn: `brief_ok:` in the front matter), then build the
   packet (`python3 gate/check.py --packet <script>`) and run the `gate-reviewer`
   agent **once** on the words (G2, G12, G21, G22, G23, G29). Fix every FAIL and
   list it in `fixed_after_review:`; no second round. Luke's `luke_override:` ends
   it; a FAIL that needs his fact goes to him as "blocked on X" with the exact
   question. Judgement tests go in the Known risks box, ungraded.
3. Frame one mocked up at phone size: `node gate/shoot_frame.js <out.png> "<query>"`.
4. Forecasts are ranges from the last 3 to 5 comparable reels, never "confident".
**GATE.md is v0.9 until Luke settles the 24 contradictions in
`gate/contradictions.md`; the [C#] lines use the recommendation till then.**
A new script file copies the layout of
`ideas/engine-room-nutrition/2026-11-06-script-sub-430-secretly.md`.

## Read before writing anything (in this order)

0. **`GATE.md`: the 33 tests. It replaces the old quick reference and the
   checklist audit as the thing a script passes.**
1. **`FACTS.md`: every number and practical detail in a script comes from
   here. Do the maths (grams an hour) before writing.**
2. `PLAN-winners.md` (the grid) and the three newest `ideas/*-review.md`.
3. The newest scripts in `ideas/engine-room-nutrition/` (house style).
4. `principles.md` (P1 to P190) and `SCRIPT-CHECKLIST.md`: the evidence
   behind each test. Search them; GATE.md's "From" lines say where to look.
5. `ideas/state-archive.md`: everything that was in "Current state" before
   4 Nov, and the old quick reference.

## How we work (Luke's standing instructions)

- **Every correction Luke makes becomes a numbered principle in
  `principles.md` and a line in `SCRIPT-CHECKLIST.md`**, in the same
  turn. Luke should never have to repeat a correction.
- **Every data screenshot gets a review file**
  (`ideas/YYYY-MM-DD-<video>-review.md`) and an update to the grid in
  `PLAN-winners.md` when it changes.
- **Every script passes GATE.md before delivering** (P190, replacing the
  P99 checklist audit). Say plainly where a script fails, and why.
- **Vet Luke's science** before using it: keep what holds, change what
  contradicts earlier videos, cut what breaks the rules, and list each
  change with the reason.
- **Clarity beats short; specific beats vague** (P108, P115). Real
  numbers, one worked example, every cue measurable.
- **Every video hands over a method they use today (P127):** numbers,
  a framework, a table in the caption.
- **Advise only what this audience actually does (P126):** amateur
  runners in Ireland, the UK and Europe; no niche kit (arm sleeves).
- Recommend one option with reasons. Do not survey.
- **The story is the viewer's before and after (P158):** never the brand's past; Luke and Jamie are guides, the viewer is the hero.
- **Talk like a friend on a run (P157):** read aloud, short sentences, no jargon or method names, every instruction something you can picture.
- **Instagram ranks on watch, sends and likes (Mosseri, P156):** reviews lead with rates; every script has a spoken reason to send it; the week's reach reel gets two trial reels; 4 reels a week by default.
- **The LLM Council runs on every decision (P150, Luke 24 Oct):** topic,
  OST, line one, cover and structure. Five advisors: **Contrarian** (why
  it fails), **Assumption-ripper** (challenges every assumption, ours and
  Luke's), **Expansionist** (the upside we're missing), **Outsider** (no
  context, asks the obvious), **Executor** (only the end result: what to
  do, by when, and what it delivers). Then a **blind cross-review** (each
  judges the others' points as ideas, not by who said them) and a
  **Chairman verdict** with one recommendation and next steps. It sits in
  the file alongside the failure ledger; in chat, give the verdict and the
  points that changed something.
- Commit and push every change to branch
  `claude/engine-room-nutrition-brand-yc4tyf` (the repo's default
  branch). Commit attribution lines as the system reminder gives them.
  **Never send Luke's email address to any outside service**, including
  request headers.

## THE GAP: every hook stack, every time (P176, Luke 3 Nov: "I have to remind you every single time")

Briar's stack, copied from our winners: **(1) gate + line one that opens a
gap** (its last words leave "how?" or "which?"), **(2) pain as a picture,
(3) dream as a picture, (4) a named concept that keeps the gap shut + save,
(5) stages close it a piece at a time, the rehook reopens it before the last
stage, the last stage shuts it.** Every script file starts with a "The gap:"
line (what they're waiting for, what holds it, what closes it). **Every beat
is a scene they've lived, Ogilvy-specific (P177):** never "eat 3 hours
before"; always the ball 5 yards away and your legs won't go.

**P198 (Luke 11 Nov): 40 to 55 words before stage 1** (about 15 seconds): line one (viewer + gap), one pain-and-dream sentence, the named concept + save this. The turn sits in line one or stage 1.

**P194 (Luke 9 Nov): the turn.** Before the first stage, one spoken line
shows the moment something changed (what they were doing wrong, what they
realised), and it's something they didn't already believe (if they'd nod
along, it isn't a turn). It can be line one; it never gives away the fix the
last stage pays. Every script file has a "Turn:" gate field and "## The 4
questions" (a moment they recognise? why it matters? what changed? something
to do tonight?). Gate test G31, BLOCK.

**P186 (Luke 4 Nov, "every single time", a repeat): two checks in every
script file before Luke sees it.** (a) **The line-one gap test:** read line
one alone, write the one question a stranger would ask ("what 10 words?"):
one specific question, not guessable, answered by a named stage, nothing
earlier gives it away, and never about a stranger's result. (b) **Pain and
dream built new:** never "Get it wrong / Get it right" or "you're the one
who" (check.py flags them). Pain = the cost with the feeling or the cruel
timing (Briar: "...and hate throwing that money away"); dream = what they'll
see (Briar: "you will end up with..."; Luke: "after watching this you'll be
passing people at 32K"). A shape the last 3 scripts didn't use; the stack
table shows it.

## How to deliver in chat (Luke, 16 Oct: copy the old chat exactly, P122)

- **No AI-writing signs (P125, P169): run the humanizer skill
  (`.claude/skills/humanizer/`) on every script, caption, pinned comment,
  OST and story line before Luke sees it, without being asked.** The
  checker, then a full read against the Wikipedia catalog, then the
  rewrites, then the Humanizer table in the file. Words only: the hook
  stack, Briar's frameworks, the numbers and the length stay as they are.
- **Every beat turns (P199, Luke 11 Nov, Ogilvy):** but or so, never and then; every word counts; figures, not atmosphere; facts, not clichés. The humanizer checker flags them.
- **Even sentences (P202, Luke 11 Nov):** no 3- or 4-word sentence, and no short one straight after a long one (the AI tell); join it on with but, so or because. A study reel walks one runner through the study's numbers. The humanizer checker flags it.
- **Captivating (P206 to P208, Luke 12 Nov):** open on the myth killed or a goal-time call-out; one `Repeat line:` contrast pair (G33); the runner's own words aloud; the honest cost; the identity follow last; on screen, a count + escalation tag, the feeling word in red, the myth struck through per stage. The 60-second 3-item format is a trial reel only (`trial_format: 60s`).
- **OST scorecard (P210, Luke 13 Nov):** every OST 9+ of 10 on `ideas/engine-room-nutrition/OST-SCORECARD.md`, the score next to it in chat; the most aggressive true version first (G10 checks the `OST score:` field).
- **Urgent, opinionated, memorable (P200, Luke 11 Nov):** a real date to act on, a plain opinion backed by a fact, one line they'd repeat; nothing that could be in any running video.
- **Scripts:** never in a code box or a block quote (both break when
  pasted into the teleprompter). Each spoken paragraph in straight
  double quotes on its own line, a blank line between paragraphs, and
  each stage marker in bold square brackets on its own line above its
  paragraph, e.g. **[0-10K: PAY THE SPEED TAX]**. The hook, pain/dream,
  named concept, rehook and CTA are quoted paragraphs with no label.
- **Before a full script on a new topic (P138):** send a short brief first
  (the method in numbers, line one, pain and dream in one line each, and
  every fact used with where it comes from in FACTS.md) and get Luke's yes.
  Then write the script.
- **Facts check before delivering (P138):** a table in the notes of every
  number and practical claim in the script, each traced to FACTS.md or an
  earlier script. Anything that can't be traced gets cut or flagged.
- **Order when delivering a script:** one or two lines on what changed
  and why; a table of how the curiosity runs (moment, line, what it
  does); the OST in bold capitals on two lines; the markers as a
  numbered list in capitals; the script with its length; short notes.
- **Numbers as numerals in scripts (P131):** 3:30, 20K. **Paces as 5-second watch bands (P132):** "between 4:50 and 4:55".

- **Script length (Luke, 16 Oct):** the recent scripts ran 1,550 to
  1,670 characters of spoken text (about 310 to 330 words); the ceiling
  is about 1,800 characters, with all the detail kept.
- **OST always in capitals** (HOW TO RUN A MARATHON / WITHOUT HITTING
  THE WALL).
- **Captions:** prose paragraphs, no bullets, ready to paste.
- **[C12, pending Luke: AI covers were retired on 18 Oct, so I recommend
  deleting this item and giving search terms instead.]** **Gemini cover prompts:** "Paste this into Gemini as one block", then
  the prompt written as real photojournalism (scene, one person, face
  hidden, real details, camera body, lens, aperture, shutter, distance,
  natural muted colour, subtle grain, no retouching, aspect ratio),
  then an "Avoid:" line (no logos, brand names, readable text or
  numbers, flags or national symbols, no visible face, no cinematic
  light, HDR, oversaturation, plastic or airbrushed look, extra
  fingers). Never Irish or race branding (Luke, 15 Oct). Then why each
  part is there, and what to zoom in on before using it.

## The failure ledger (P148): the record of what failed

**Since 4 Nov every row is caught by a GATE.md test (the map is at the end of
GATE.md). A script file carries the gate table and the reviewer's verdicts in
place of this table [C16, pending Luke]. Reviews still check this list first:
a repeat is named as a repeat, and the gate test that missed it gets fixed.**

Luke, 24 Oct: "I have asked you to update this before and you clearly
haven't." The sleep video repeated three failures already on record. Rules
existed; nothing forced the check. **Every script file carries this table
with a pass/fail per row before Luke sees it. Every review that finds a
cause checks this list first: a repeat is named as a repeat (my miss), and
a new cause becomes a new row in the same turn.**

| # | Failure | Where it happened | The check |
|---|---|---|---|
| 1 | **The answer up front** (OST, line one, opening frame, named concept) | Gels count 42.9% ("the OST answered its own question", 20 Sep); taper v2, wall v1 (Luke caught); sleep 41.4% (the reassurance as a sentence on screen) | After the opening frame, line one and the named concept, what is the viewer still waiting to find out? |
| 2 | **Reassurance in place of instructions** | Heavy legs (0.5% saves); sleep (1.0%) | Every stage ends on an action with a number |
| 3 | **Off the race clock** (the gut, taper, training weeks, kit, sleep) | Stomach 4.1K; taper 43.1%; training 4.4-5.3K; cold 0.9% saves; sleep 1.0% saves | Race day, a race-pace decision, or a countdown with an action per stage (P117) |
| 4 | **A crowd, start or finish** in the cover or opening frame | 3:30 48.9%; out of the wall's first frame; last 24 hours 38.1%; sub-4 40.8% | One person, one object, or one number |
| 5 | **Collage, AI or repeated cover** | Cramp, taper, stomach collages; AI 39.3%, 46.7%; repeated splits 38.1% | One new real image (or a motion graphic of the hook) |
| 6 | **Abstract line one, or no reframe** | Taper 43.1%; without the wall 39.3% | Photograph test plus a reframe in new words (P116, P136) |
| 7 | **Too long** | How hard 1:48; cramp 1:31 on 300 words | About 300 to 320 words, 1,550 to 1,670 characters |
| 8 | **A "why" stage after the method** | Goal gone, half gone at 1:13 | The why is one line inside the payoff stage |
| 9 | **CTA late or long** (hook now 40 to 55 words, P198) | Sleep 0:49 (116-word hook); 4:30 0:40; enjoy 0:42 (38% to 26%); thread line plus CTA cliff (out of the wall); **10% rule, 12 Nov: the ask after stage 1 lost half the viewers left at 0:38 to 0:45 (a repeat)** | Hook 40 to 55 words; **no email ask in the body: last line or pinned only; save after stage 1, send after stage 2 (P204, G19)**. **Count the emails per video** so the step can be judged against what it brings in |
| 10 | **Sorting viewers** | Who hits the wall ~7.5K | Every viewer is the subject of every stage (P103) |
| 11 | **A problem few viewers have** | Gel 5.8K; narrow gates on IG (sub-4, Dublin) | What share of viewers have this problem? |
| 12 | **Mixed timelines in the stages** | Stomach | One clock |
| 13 | **A list of symptoms, not a sequence** | Heavy legs | Stages in time order, each an action |
| 14 | **Cover number not in the title** | Sub-4 (a 3:45 flag) | Every number on screen is in the title or line one |
| 15 | **A tip as line one** | Carb load v1 to v6 (Luke caught) | P120 pre-flight: would runners argue, and can't they guess why? |
| 16 | **Template lines repeated** | "That's your race going to plan" (P136); a viewer called a script AI (P125); **"Get it wrong / Get it right" in match v2, long run v2-v4, Valencia, 200 plans (Luke caught, 4 Nov, a repeat of 17 Oct)** | No line **or pain/dream shape** from the last three scripts; check.py 0 flags (P186) |
| 17 | **A reframe that answers line one, or no gap** | Enjoy v1, "that's how it's meant to go" (Luke caught, 24 Oct); 200 plans v1, a stranger's result with a guessable answer that no stage came back to (Luke caught, 4 Nov) | The line-one gap test table (P186): the stranger's one question, not guessable, the stage that answers it. A promise ends on the open loop, not a reframe (P149) |
| 18 | **Nothing too long to remember** | Cold 0.9% saves, sleep 1.0%, enjoy 1.2%, surprise 0.0% | A schedule, table or K-by-K plan they'd come back to on race morning (P152) |
| 19 | **Dated words in the gate or audio** | Enjoy ("this weekend": flat after day one) | No "this weekend", "tomorrow", "tonight" (P82, P153) |
| 20 | **A story with no stake for strangers** | Surprise 44.1% skip, 0 saves (opening frame: Luke talking, not the bib) | The stake as a picture in frame one; a story opens an advice video, not alone (P151) |
| 21 | **Maths in the audio** | Goal gone ("your A goal times 0.59"), 3:45 (the GPS explanation): viewers called it complicated (Luke, 27 Oct) | The answer as one number, never the sum; one worked example; the rest in the caption (P155) |
| 22 | **A busy first second** | Last marathon 52.4% (a splits list, tiles, labels and a strip in the top band; a repeat of P147) | One big element, or Luke alone with the title, for the first 3 seconds; graphics from stage 1; checked at phone size (P159) |
| 23 | **Someone else's numbers** | Email wall: a 3:23 plan, saves 0.4%, shares 0.1% (30 Oct) | The worked example is a goal most viewers have (3:45 to 4:00, sub-4), or the plan for every common goal is in the caption and the last frame |
| 26 | **Advice they already know** | Match reel v1: our race-morning clock ported to football (Luke caught, 3 Nov, before filming); the carousel stopped at 1.6 of 5 photos (consistent, not proof) | Name the belief we overturn and what they learn that they didn't know; known advice is one short stage at most (P175). Rows 24 and 25 were withdrawn on 1 Nov |
| 27 | **A general title: no number, no deadline, nothing new** | Long run 55.5% skip (4 Nov); where it goes wrong 52.1%; last marathon 52.4%; taper 43.1%; heavy legs 0.5% saves | Two of five in the title: number or race, deadline, constraint, proof, our own method (P178) |
| 28 | **Numbers that read as failure** | 200 plans / 10 PBs read as 5% (Luke caught, 4 Nov, before filming) | Divide each number on screen by the biggest one next to it; the true base, said aloud (P187) |
| 29 | **A picture that repeats the title** | 200 plans cover: the 16 / 10 / 2 scoreboard under the same numbers in the title (Luke caught, 4 Nov, before posting) | One line per layer (title, picture, line one); each says something new (P188) |
| 30 | **Line one about us, not them** | 16 results trial: "We've sent over 200 free marathon plans" first, gate second, title = our result; 44.4% skip, 80% gone by 0:05 (4 Nov) | The first-3-seconds gate (P189): first words the viewer, one thing on screen, the question inside 10 words, the title their goal |
| 31 | **A sequel to the same followers within days** | Sub-4:30 (secretly), 9 Nov: the parent's title twist, line one and method with the goal changed, posted to the profile 3 days after the parent: skip 51.3% (Higher), 10s watched against 23s, reach stopped at followers (Feed the top source). A repeat in part: the known risks G17 and the one-change sequel were in its box, and ledger row 16 | On the profile, a sequel gets a new twist, a new line-one shape and a new frame-one picture, and posts at least 7 days after the parent; a one-change test only as a trial reel (G32, P195) |
| 32 | **A payoff that contradicts the title** | 10% rule, 11 Nov: title STOP USING THE 10% RULE, method "add 10% to your longest run" (Luke caught, before filming) | Title, line one and last stage read together: the fix never does what the title says to stop (P201; reviewer, under G22) |
| 33 | **A title you can't read in one second** | 10% rule, 12 Nov: small, mid-frame, mid-blue box on a blue T-shirt; the third post running where frame one wasn't the brief's (row 22) | Top band, full width, black bold on white, shot at phone size with `spec=white` (P205; G15 mockup) |
| 34 | **A new audience posted to the profile** | 'I LET MYSELF GO', 22 Nov: a restarter topic posted as a profile collab, so marathon followers saw it first (Feed top source): skip 58.9%, 10s on 1:49, 807 views at 5h, two thirds gone by 0:04 | A topic for people who don't follow us yet goes out as a trial reel (non-followers first, P174); its frame one shows the proof (the before and after), not a line asking them to imagine it |
| 35 | **A borrowed format without our levers** | Protein-washing trial, 4 Dec: Miranda's coined-term title (PROTEIN BAR BEFORE TRAINING? (PROTEIN-WASHING)) plus a collage frame one (band, trophy arm, washing machine, car): skip 58.3%, 4s on 52s, half gone by 0:02; the term gate never ran ost_check or the scorecard (rows 22 and 27 repeated) | Any borrowed format keeps our first 3 seconds: Luke alone with a white-band title that passes `ost_check.py` and scores 9+ (a number, 'your', the feeling word in red), and the borrowed look from 0:03 |

## Current state (update this every session; older entries in `ideas/state-archive.md`)

**As of 4 November 2026.**

**2 Jan, the research chat (P329): research, copywork, AI time and the routes to selling move to their own chat (prompt `research/desk/prompt.txt`, from Briar's three new year habits). This chat keeps titles, scripts, edits, posting and replies, and reads `research/desk/for-the-main-chat.md` before each batch. List 584. Council reviewed it the same day (`research/desk/2027-01-02-council.md`): main question is whether the list would pay; keep or stop on Mon 18 Jan.**

**1 Jan, where we deliver first, proposed (`ideas/2027-01-01-where-we-deliver-first.md`): the island of Ireland first (286 of 583 on the list), Britain second (127), content and list open to everyone. Posting 12 bars: EUR 6.95 against EUR 12.50. Waiting on Luke.**

**THIS WEEK, 2 to 8 Jan: `ideas/2027-01-02-week-plan.md` (post, story, question, replies and list target for each day; 7 new stories, all pass `eval/story.py`; Facebook cover and bio redone the same night to match the website, with runners' results in numbers (P328, `motion/formats/fbcover-site/`, `eval/page.py`)). 5 Facebook comments with a race and time came from the 3:45 one-shot. Of 20 people who answered, 2 are on the list, 3 might be.**

**1 Jan, night, THE DAILY PLAN (`ideas/2027-01-01-daily-actions-to-full-time.md`): answer everyone who sends a race and time and get their email (target 8 a day), one race-and-goal-time story, that day's post, one message to someone with a club; email Thursday, numbers Monday. Team sport story got 0 answers on its first evening against 15 for marathon, so stories that ask for an answer are race and goal time until a team one gets 5; team sport stays in the posts. Milestones 635 (8 Jan), 705 (18 Jan), 800 (31 Jan), 1,000 (28 Feb).**

**1 Jan, evening: the race and goal time stories got 15 answers in a day, 10 on one account and 5 on the other (`ideas/2027-01-01-race-story-review.md`); 0 sign-ups from them yet, list 583. Replies use the live tool's times (`ERNPlan.build` on the site). Team sport story Sat 2 Jan. Stories follow P325 to P327 and pass `eval/story.py`. GAA links use `/?m=match`.**

**1 Jan: the 3:45 pacer one-shot (trial, up 31 Dec ~1:15pm) is at 30,554 views in 22 h, nearly all Facebook by my estimate; 1,243 viewers, skip 38.1%, 6 s of 7.5, 2 saves, 4 comments (on Facebook), 1 follow (`ideas/2027-01-01-345-pacer-one-shot-review.md`). List 582; 3 marathoners joined after it, source not proven. Today: reply and put the tracked link on Facebook, share the trial to everyone, post the 4:30 one-shot with the same offer as the repeat test, race-and-goal story. Black coffee one-shot moves to Sat 2 Jan. Marathon posts get a tracked link as the first Facebook comment (the bio link is no use there). EP4 is live on YouTube already; Luke's own story there thanked people "for writing in", so the made-up caveat matters.**

**31 Dec, first read of the new look: Don't cut the bread, posted 30 Dec as a profile collab, not a trial (`ideas/2026-12-31-dont-cut-the-bread-review.md`): 2,297 views at 20 h (823 IG, 1,474 FB), skip 44.7% Lower, 11 s of 44, 2 saves, 1 follow. Half gone by 0:05 (the answer is in the title and line one, row 1), the ask at 0:36 reached about 1 in 10 (row 9), a GAA topic shown to marathon followers (row 34). List 579; the one sign-up since Monday is a 3:45 marathoner. So: the 3:45 pacer one-shot goes up Fri 1 Jan with the offer on screen, a race-and-goal story the same day, GAA as trials only. Judge Mon 4 Jan on races and goal times sent in. Still to do: move the ask up in the cereal video before 6 Jan. Windsor is still paused (3 accounts on the free plan).**

**30 Dec, night (P324; Luke: "still terrible... athletes playing sport, or me out running, and text clear on it"): all 10 one-shots rebuilt. 6 are Luke's own Torc running clips (moving, nothing to license), 4 are cleared action photos of GAA players mid-play. Big text, never on a face. All 10 can go up. Still waiting on 14 photos: the 4 carousels and the 3:45 pacer and black coffee videos. Drive has 10 more of his running clips (IMG_1468 to 1482) to use before any press photo.**

**30 Dec, evening (P323; Luke: the one-shots were "absolutely terrible", use elite athletes suffering or roaring, or himself): 8 one-shots, all 4 carousels and the 3:45 pacer and black coffee videos recast with 17 new press photos; the cereal opening stays. The 17 photos are WAITING on licences (`motion/formats/PHOTO-LICENCES.md`, run `python3 eval/licensed.py`). Cleared to post now: the black coffee one-shot (Luke in the rain, Thu 31 Dec), the cereal one-shot (Fri 1 Jan), and the bread, cereal and pasta videos. The posting sheet has a Photos line for every post; names on the files changed to match.**

**30 Dec, final set sent (P322): 5 videos (cereal 96, bread 99, black coffee 98, pasta 98, 3:45 pacer 99 on `eval/edit.py`), 10 one-shots and 4 carousels, all rebuilt with a photo behind him in every shot, no white, no car roof. Photos all licensed (Luke, 30 Dec); `eval/licensed.py` blocks anything not on the list. Post from `ideas/2026-12-30-posting-sheet.md` (dates, captions, pinned comments), 31 Dec to 30 Jan. A rebuild on a new machine starts at `motion/formats/data/README.md`. Read results at 72 hours, first Monday 11 Jan. Still to make: the race food video carousel (Wed 13 Jan).**

**30 Dec, later: Luke likes the new videos and has no changes. The edit scorecard is built and tested on his own verdicts (6 rejected versions sent back, 4 approved ones pass at 97 to 98). Posting order for the 18: `ideas/2026-12-29-testing-calendar.md`. The 3:45 green screen (8 Jan) fails it on 13 quiet gaps, so it's re-cut in the new look first. The 4 plain versions are re-made from the tight cuts. The pacer carousel's slide 3 is now "The 3:45 hand plan".**

**30 Dec (P318; Luke: "no stock photos to be used ever"): everything rebuilt with real press and food photos and sent: the 4 talking videos (big cut-outs now pop in round him in the hook), all 10 one-shots (TikTok's own text) and the 4 carousels (pasta, cereal, 3:45 pacer, studies; 6 slides each). Photo review: `ideas/2026-12-30-photo-review.md`. No photo is cleared yet: `motion/formats/PHOTO-LICENCES.md`; nothing gets posted before its photos are. Still in the old look: the pacer green screen, quick cuts and split screen. Worth Luke taking: his own bowl of Rice Krispies, a mug of black coffee.**

**29 Dec, 23:00 (P317): cereal, bread, black coffee and pasta re-cut with real match photos and the pauses taken out (39, 45, 45 and 46 s; Luke: "the photos are fucking shit", "dead, white, quiet spaces"). Not to be posted until the photos in `motion/formats/PHOTO-LICENCES.md` are licensed for promotion. Build: `tighten.py`, then `takes.py cereal-cut|bread-small|coffee-cut|pasta-small`. The one-shots and the plain versions still use the old photos or none.**

**29 Dec, latest (`ideas/2026-12-29-oren-miranda-look-and-scorecard.md`, P314 to P316): cereal and bread re-cut in the Oren and Miranda look (6 and 10 Jan), a studies carousel in Miranda's shape (Tue 5 Jan, first of a series), and a 7-line scorecard, `python3 eval/score.py`, that sends a script back until it passes. Its checks were tested on our 44 reels: one thing in the first frame is the strongest (38.4% skip against 49.9%). 4 of January's 10 repeat an answer we've already posted, so they're one-shots only unless they win. Each Monday: add results to `eval/posts.csv`, run `eval/test_checks.py`.**

**29 Dec, late: THE CURRENT SCHEDULE is the testing calendar (`ideas/2026-12-29-testing-calendar.md`, P310; Luke: "we need a mix of formats based on the advice and we have to test loads"). 9 new one-shots (10 with the pacer), and the cereal, bread, black coffee and pasta takes each in its own look plus a plain title-only version (`motion/formats/takes.py`, `oneshots.py`, `plain.py`; every talking video passes `check_sync.py` and `check_final.py`). One-shots of the 5 unfilmed ideas go first and decide which 3 get filmed on 23 or 24 Jan. Judge on saves per 1,000 views at 72 hours; read on Mondays from 11 Jan. The pacer's quick cuts and split screen are back in. All photos swapped the same night for free Pexels and Commons ones after Luke called the pasta photo "dog shit on a plate" (P311); the pasta take is now full-screen photos with him in a window, and cereal and pasta each have a photo carousel (`carousel_photo.py`).**

**29 Dec night, the plan to 1,000 emails by Sun 28 Feb, proposed (`ideas/2026-12-29-plan-to-1000-emails.md`; it holds the current posting schedule):** list 578, December 15 joined and 20 left. 13 to 23 Oct: 280 joined and only 11 through the tool, the rest emailed Luke and got a plan by hand. Marathon tool about 136 sign-ups, match tool 1. Needs about 8 a day. 3 daily actions: get 5 people's race and goal time by reply, one story with the link, message one person with a group. The 3:45 green screen moves up to Fri 8 Jan (replacing the long run clip). Next edits: cereal (due 6 Jan), bread, black coffee, pasta. Waiting on Luke: yes to the green-screen look.

**29 Dec evening, one idea in several formats (P308; plan, council, captions and take notes: `ideas/2026-12-29-repackage-one-idea-many-formats.md`; build `motion/formats/`):** Luke filmed scripts 1, 2, 3, 5 and 6 (Drive folder "Reel - first 10 mins"; 4, 7, 8, 9, 10 still to film). The 3:45 pacer take is done as a green screen (Luke cut out in front of changing photos), a split screen (house layout), a one-shot, quick cuts and a 7-slide carousel. Torc Mountain is cut for his own account (57 s, Benbulben's shape). Plan: Torc Wed 30 Dec; one-shot trial Sat 2 Jan; quick cuts trial Sat 9 Jan; green screen Mon 18 Jan; carousel Tue 26 Jan; compare saves per 1,000 views at 72 hours, then use the winner on 1, 2, 5 and 6. The term we own: the hand plan. **Version 2 the same evening (P309): Luke caught the lips about 4 seconds out on both talking versions (I'd reordered the sound, not the picture); fixed and now checked by `motion/formats/check_sync.py`, which every talking video must pass. After a second review: the ask moved to 0:31, the split screen binned, the carousel is 6 slides, Torc is 45 s.** Waiting on Luke: which look for the other four takes, photo licences. Torc v5 (50 s) is ready for Wed 30 Dec on his own account, normal reel, no collab: him pointing first, the photo of Torc at 2 seconds, the landmarks in order, no music, wind down, TikTok Sans text boxes (P312, P313).

**30 Dec, Dead Legs intros (P321): every episode and long-form video gets a 35 to 40 second intro script without Luke asking. EP4's is `podcast/2026-12-30-ep4-intro-script.md`; since 2 Jan it makes no claim about whether the 3 stories are real (we wrote them, P300; Luke now calls them real, to settle), so the made-up line stays in the description and captions. "These are actual people now. These are emails in" is cut (Luke, 30 Dec). 2 Jan: his voice note is in; EP4 final is 33:16 for Spotify and YouTube, chapters in the package.**

**29 Dec, Dead Legs EP4 recorded and edited, out Mon 4 Jan (`podcast/2026-12-29-youtube-ep4-package.md`; build `motion/dead-legs/ep4/`): YouTube 32:52, Spotify MP3, 14 clips with dates, thumbnail final, Luke mid-bite and Jamie horrified, 45 MINS TO GO (`motion/dead-legs/thumbs/ep4/ep4-thumb-final.jpg`; Gemini prompt C in `podcast/2026-12-29-ep4-thumbnail-gemini-prompt.md`, reuse its shape). The 3 made-up stories stay in exactly as said (Luke: "keep those stories in, I will caveat later"); his caveat line is in the package and isn't in the video yet. Press photos allowed, Luke licenses them after (6 to clear). Headset audio is dry, so no echo removal. Clips so far (`ideas/2026-12-29-dead-legs-clips-review.md`): what wins on Instagram is something that happened to Luke or Jamie on a race day (secret entry 2,137, lose 3KG 1,658); gym comparisons lose. The Art O'Neill: Luke says on air there'll be test bars at the start, finish and checkpoints for 400 people; to confirm the organiser is happy with that being public.**

**28 Dec evening, RECORDING TUE 29 DEC (episode 4; `podcast/2026-12-29-episode-4-section.md`, P300): a 10-minute section of three made-up stories, said to be made up: GAA first night back on a January diet, an 18K long run on a black coffee (the 100K cycle was cut, P301), HYROX light lunch, written as first-person messages; Luke reads all three, Jamie guesses, said once at the start to be ours, and in every clip caption; no names; the question at the stop never mentions food. One cue card, word for word, nothing hidden (Luke, 28 Dec): `motion/dead-legs/ep4/ep4-cue-card.png`; the job after recording is at the end of the plan. Out Mon 4 Jan, then Thu 21 Jan on Luke's Art O'Neill (record Sun 17 or Mon 18, 20 minutes). The half-time sport video did 8,589 on ERN TikTok (per Gemini, no screenshot yet) against 3,418 on Instagram: name the app with every number. Accounts: ERN = the stories and Luke to camera; Dead Legs = copies only; Luke's own = the Art O'Neill run-up and race. Next: cut the episode and 3 clips; the next stories have to be real.**

**29 Dec, 10 scripts, FINAL, Luke's filming them (`ideas/working-athlete/2026-12-29-january-scripts.md`, teleprompter `2026-12-29-teleprompter-january.txt`, P303 to P307): 6 Jan Cereal, not dinner, before GAA at 7:30; 10 Jan Don't cut bread in January if you play GAA; 18 Jan Let the 3:45 marathon pacer go (ask a third in, the test against 1 Feb); 20 Jan Salt won't fix your 70-minute calf cramp; 22 Jan Stop running 18K on a black coffee; 24 Jan Pasta at 12 is too late for a 2pm match; 27 Jan Where the 32K marathon wall actually starts; 1 Feb Want a 4:30 marathon? Walk every drink station; 5 Feb Want to quit your marathon at 30K? Wait 10 minutes; 10 Feb One gel an hour is too few for a marathon. Built from Luke's episode 4 talk with the full hook stack; a second opener for each (re-cut if skip is over 40% at 24 h). No fry advice, nothing they obviously know (P305). HYROX waits for a real story. EP4's clips keep the GAA, long run and HYROX titles on 4, 8 and 11 Jan. Pain lines: `research/icp-pain-lines.md`; openers: `research/opening-lines-by-shape.md`. Next: Luke sends the takes, Claude edits.**

**28 Dec, THE CURRENT PLAN, waiting on Luke (`ideas/2026-12-28-content-strategy-long-and-short.md`, P299): Dead Legs stays a sit-down podcast on Riverside, no cooking on camera, and takes from all three shows: Fallow (exact answers), Kill Tony (you don't know what's coming), the 2 Johnnies (people write in). People send in something that happened; one reads it and stops before the end, the other guesses, then the ending and what to eat, how much, when. Weekly on Mondays from 11 Jan, two episodes recorded in one evening a fortnight; 3 videos and a photo a week from it; one email on Thursday. Four episodes, then decide on Mon 8 Feb. First job: 3 good stories. Gemini prompt v3: `ideas/gemini-show-research-prompt.md` (watch the three shows and ours). The entries below from the same day are how we got here.**

**28 Dec, the base is Fallow plus Kill Tony, not the 2 Johnnies (Luke corrected this; `ideas/2026-12-28-why-fallow-and-kill-tony.md`). What people watch is a taste of what they buy: laughs sell nights out, and we sell food, so food people trust has to be in it. Suggested: a real person's problem pulled out unseen, the answer made on the counter with exact amounts, an honest verdict, and they report back. Letters are only a way in. Waiting on Luke.**

**28 Dec, earlier the same day, the write-in idea, now one ingredient (`ideas/2026-12-28-write-in-show.md`): Dead Legs becomes a write-in show like the 2 Johnnies. People write in with what's going on around sport and a normal life, any sport; one of Luke or Jamie has read the letter and the other hasn't; they work it out and finish on something exact; a surprise topic in between; past writers come back; best letter gets a mug. Everyone who writes gets an answer, the rest in one weekly email. Test: 4 episodes, 10 letters a week by the fourth. Waiting on Luke's yes and 3 answers. Stunts are out (P298: it has to teach and build trust).**

**28 Dec, the show's working name is WHAT HAPPENED YOU? (The Audit, the receipt and "you owe" are dropped, P296). Worked example, a HYROX one, and the posting week: `ideas/2026-12-28-the-audit-example-case.md` (invented; never post it as real; card `motion/audit/card-example.png`). Film one evening a fortnight, post most days from it. Test: 3 cases from 3 sports.**

**28 Dec, The Audit version 2 after a pre-mortem (`ideas/2026-12-28-the-audit-v2-premortem.md`): a mystery, not a roast. A podcast segment: a runner's voice note, 3 clues (splits, food, what they left out), one of Luke or Jamie has the file and the other guesses, the receipt prints, one exact fix; they swap and keep score. Test: 3 cases in one evening, 3 trial reels, before anything else is designed. Luke said yes to pausing daily posting. Gemini prompt to attack it: `ideas/gemini-show-research-prompt.md`; when the answer comes back, check its links before using it.**

**28 Dec, new show proposed, waiting on Luke's 3 answers (`ideas/2026-12-28-new-show-the-audit.md`): THE AUDIT, two tax men audit your worst race and a receipt prints the minutes you owe (mock-up `motion/audit/receipt-luke-dublin.png`). The bucket of names is the email list; everyone who enters gets their own receipt. Pilot: Luke and Jamie audit each other's Dublin. Luke is tired of daily posting and wants something fun with real unpredictability (his favourites: Kill Tony, Fallow), so don't propose more tip reels as the answer. Grid the same day (`ideas/2026-12-28-grid-review.md`): the fourth hour is at 63.6K, 38% of the last 26 posts.**

**28 Dec, deep review of every post (`ideas/2026-12-28-deep-review-what-they-want.md`; reusable prompt `ideas/deep-review-prompt.md`):** 353 of 521 sign-ups since 20 Sep came 13 to 24 Oct, when core reels offered 'email us your race and goal time, we'll build your plan, free' in the 12 days before Dublin (29 a day; offer and race timing can't be separated, and the ask only moved to a third of the way in on 18 Oct); since the ask went pinned-only (12 Nov), 0.7 a day; Dec 13 sign-ups, 439 opens, 6 clicks. Every new-audience test (team sport, HYROX, restarters, podcast) stayed under 2.5K. (The 70% spring-marathon split was overruled by Luke, P297.) the plan offer back, automated as a Klaviyo race card by goal time; emails per reel tracked. Windsor reads paused (3 accounts on the Free plan, which allows 1). Psychology brief for Gemini, endurance vs team sport: `ideas/gemini-psychology-brief.md`.

**23 Dec, Dead Legs EP3 v2, ready to post: Luke's phone intro over our own start-line footage, the reveal played in full, pauses cut on the audio level (v1 had 79 gaps over 0.7 s: never trust whisper word timings for pauses). YouTube 32:39 1080p, Spotify MP3 without the reveal, thumbnail `motion/dead-legs/ep3/ep3-thumb.png` (HE HAD NO IDEA), 8 clips (c8 the reveal goes first). Package `podcast/2026-12-23-youtube-ep3-package.md`; build `motion/dead-legs/ep3/` (build_intro.py, build_yt.py, build_clips.py, build_reveal.py, edit.json). Sign-up line removed from the description; Luke to delete `[SIGN-UP LINK]` on EP1 and EP2, clear 7 press photos, and settle the batch number (12 on air, 5 in the reels). In EP3 Luke is on the LEFT of the grid.**
**Sound v3 (23 Dec, Luke: bad echo on the intro): room echo removed with `dereverb.py` (anvuew/dereverb_room), then `master_sound.py`: one fixed gain and a limiter at about -16 LUFS. Never use loudnorm or heavy compression on the podcast: it lifts the echo in the gaps. Match audio to picture per piece on the clips (the clip renders gain a frame at some joins).**

**10 Dec, carousel slides 6 + 7 v3 (Luke, honest-claims pass): slide 6 takeaway drops 'beef gelatine' (our bar has 0.15 g/bar); slide 7 spec = ~31g fast carbs (3.58:1 glucose:fructose), 142 kcal; 1.28g fat, minimal fibre, refined coconut oil (no palm), no oats/polyols; 128mg sodium built in, 'Supports gut glucose uptake & replaces sweat'; clean 1-bar dose; founder card 'dialling in this 38.3g toasted-rice bar' (UK spelling). FACTS for the bar: 38.3 g, 142 kcal, ~31 g carbs, 1.28 g fat, 128 mg sodium, contains gelatine.**

**10 Dec, carousel slide 7 v2 (Luke, posting 12:30): spec matches the locked 38.3 g Master Recipe: 30g+ Pure Fast Carbs (3.5:1 glucose to fructose), 142 kcal; fat/fibre and polyol/palm rows kept, '100% veggie, zero beef gelatine'; ~325 mg sea salt (128 mg sodium), 'Speeds gut glucose transport & replaces sweat' (his wording; flagged as an unauthorised UK/EU health claim for a bar). Slides 1 to 6 unchanged. Price note: €2.50 a bar.**

**10 Dec, parkrun v2.1 (Luke): frame-one photo swapped to two runners on a tarmac park path (Pexels 19203050, no bibs, full 880 x 280, no tag); the textured panel now starts at card 2 (`panel_from_beat: 1`, cover without it); in-point 6.56 -> 6.58 s with a 40 ms fade, so it opens on a clean 'You rock up' (Whisper check). Rest unchanged. Also fixed: odd `dy` (65, 115) gave 1080 x 1918 frames; dy now rounds to even, video and cover 1080 x 1920.**

**10 Dec, carousel slide 1 v3 (Luke): sub-pill and swipe pill solid white with #0F172A 800 text and drop shadows; sub-pill font 38 px (+12%), two balanced lines (break after 'ranked:', non-breaking '3-hr' and '15 mins').**

**10 Dec, car snack carousel v2 (Luke): slide 1 rebuilt on his windscreen-onto-floodlit-astro photo, eyebrow deleted, pills over the sky (main 920 px: Why your 5:30pm “healthy” snack causes 7pm dead legs; sub: (5 shop snacks ranked: 3-hr gut brick to 15 mins), colon for his em dash), Swipe to check your bag →; Fulfil wrapper trimmed (artefacts sat 10 to 22 px in, so 23/24 px); TREK fat note rapeseed & palm oil; single 28 g Squares bar; takeaway 'palm oil, beef gelatine, low salt'.**

**9 Dec, car snack audit carousel built (Luke's spec): `motion/carousel-car-snack/` (carousel.html, render.js, out/slide-01..07.png at 2160 x 2700, contact sheet + 3:4 grid crop). 5 snacks ranked: Fulfil (15.9 g carbs, 13.2 g polyols) last, TREK flapjack, banana, SiS GO gel, Rice Krispies Square + 6 jelly babies first; slide 7 = the 60-min spec + Batch 5 founder card. Changes from the spec, flagged to Luke: no em dashes, clearing times marked (est.), TREK 'palm oils' -> 'vegetable oil' (unverified) and its takeaway softened, jelly babies 'trace salt', sea salt line without 'speeds glucose absorption' (health claim), 'test the final batch' -> 'test Batch 5'. Luke to confirm '40+ wrappers' and '6 months'.**

**9 Dec, batch 3 v2 (P285, Luke's brief; publishing on hold until he OKs): `02-hyrox-run-5-v2` 26.6 s (opens "You exit Station 4..."), `03-parkrun-4k-v2` 25.7 s (opens "You rock up..."), `01-5aside-first-touch-v2` 33.9 s ("Because what happens" cut); covers `*-cover-v2.png`; pills 799 px wide at 46/34 px; frame-one Pexels photos full-height (astro 5-a-side, winter-park runners, push-up on a gym floor); card fixes (no "muscles run on fat", 3 to 4x, 25 to 30g, white bagel + honey + banana, unbranded orange drink); captions on a .72 dark pill below the chin (y 1540, parkrun 1590); takes down 50 px (parkrun 115). Sent in chat.**

**9 Dec, P284 (Luke): constant motion + lower captions. b3-01..03 re-rendered with `"motion": true` (dark animated-texture panel behind the card, darker shadow, float/wobble, 3.5% zoom-in that snaps back every 5 s, pill drawn above the card) and captions at y 1520 (03: 1560), below the chin; sent in chat.**

**9 Dec, 3 car reels edited (template v4: card 880 x 277 at y 248, blue main pill + charcoal sub-pill y 540 to 695, captions y ~1392; config b3-01..03 in `motion/wa/reels_wa.json`): 01 5-a-side first touch 34 s, 02 HYROX Run 5 32 s, 03 Parkrun 4K 31 s (take moved down 65 px under the beanie); clean covers from the raw frame (face + card + pills, no captions); caption fixes via `wordfix`. Flagged to Luke: 'lungs burn fat' in the 01 audio (card says muscles), the '3 to 4x faster' sled claim softened on the 02 card, no real night 5-a-side astro photo found (floodlit GAA training used), 01 runs 34 s.**

**8 Dec, Dead Legs EP3 rebuilt for Wed 9 Dec (P282, P278 applied to the podcast):** cue card `motion/dead-legs/ep3/ep3-cue-card.png` (no syllabus rules, asks-each-other inside the race, 2 clips, the 9pm kitchen Batch 5 segment, Founding Tasting Panel CTA); packaging `podcast/2026-12-08-youtube-ep3-package.md` (3-way title + thumbnail test). Course fixed: the 28:05 came after the Roebuck climb; the finish is Mount Street, not Merrion Square. **Waiting on Luke: the live Klaviyo attribution URL; EP1 and EP2 descriptions still carry `[SIGN-UP LINK]`.**
**8 Dec, WA batch 1 trial results logged (`ideas/2026-12-08-wa-batch1-trial-review.md`, PLAN-winners): #01 calf cramp 1,879 / 38.0% / 15 s / 9 saves (winner); #04 6am 1,296 / 33.5% best skip; #03 662 / 45.4%; #02 580 / 36.6% (dropped at 'In one study'); #05 144 / 65.9% (Fulfil wrapper + packshot in frame one read as an ad; also the 15.9/13.1 label is Peanut & Caramel, the card showed Salted Caramel). P283 / OS section 7: no brand in frame one (props from 7 s), 80 to 105 words in 4 beats, proven open-loop OSTs, keyword caption + pinned comment every script; `gate/wa_check.py` checks all four. Batch 2 written for 9 Dec: `ideas/working-athlete/2026-12-09-wa2-0[1-5]-*.md`, teleprompter `2026-12-09-teleprompter-wa2.md` (HYROX wall-ball cramp, 10am match, gel sickness, 7pm fade A/B of #05, nerves).**

**8 Dec, WA reels v3 (P281, Luke's notes on 02/03/04 applied to all 5; sent in chat): 02 42 s, 03 39 s (ends on the question), 04 47 s, 01 50 s, 05 54 s. Cuts keep 0.15 s tails (cuts.py report clean); top card y 245 to 550, pill y 568 to 695; white cards only (02 before/after compare, 03 timeline + duo, 04 gauge + duo + desk); new real photos (Tesco meal-deal wrap on a desk, floodlit hurlers, streetlamp runner, Garmin 8.41 km at 5:09/km, desk + coffee); concrete-legs image retired; 04 exposure -0.25; takes moved up with a mirrored fill. #04 SQUARES already read forward (frame sent), so it keeps the flip.**

**8 Dec, the 5 Working Athlete car reels edited (P280 v2, `motion/wa/`, MP4s sent in chat, not committed): 05 protein bar 49 s, 01 calf cramp 47 s, 02 pints 39 s, 03 unfit at 7pm 38 s, 04 6am run 43 s (Luke filmed the run version). Selfie takes hflipped; top proof card y 210 to 590 synced to the words; persistent blue pill with Luke's Ogilvy OSTs; captions on the chest under the chin (his y 1340 to 1440 would cover his mouth in these takes); follow outro cut; -14 LUFS. Waiting on Luke's notes. Next post rule P276: IG trial reels first.**

**7 Dec, 6 P278 scripts written (Luke's open-loop OSTs, added to P278 section 5): `ideas/working-athlete/2026-12-08-wa-01..06-*.md`, teleprompter `2026-12-08-teleprompter-wa-6.md`: (1) Where 70-minute calf cramp actually starts, A, 142 words; (2) How to have Sunday pints without Monday legs, A, 145; (3) Why you feel unfit at 7pm training, A, 130 (the sad wrap, no protein bar); (4) Where your 6am session actually goes wrong, A, 145; (5) Why your 5pm protein bar kills 7pm legs, B, 164; (6) Can't face another gel at 28km?, C, two [LUKE] slots (what went wrong in batches 1 to 4; tasting packs or first access). wa_check clean on 1 to 5.**

**7 Dec: the Working Athlete Cashvertising OS adopted (P278, `rules/working-athlete-cashvertising-os.md`); the audit behind it is `ideas/2026-12-07-content-audit-diagnostic.md`. The 33-test gate is retired for new work (hooks skip `ideas/working-athlete/`). First output: 6 concepts, `ideas/working-athlete/2026-12-07-concepts.md`.**

**6 Dec evening review (`ideas/2026-12-06-trial-reels-team-sport-review.md`): team-sport and HYROX trials 150 to 820 views, 8 to 12 s watched (noon v2 820, skip 41.4%, 9 s; HYROX 597, skip 31.9%; Mars 405); runner clock reels 3.8K to 21.7K. Filming 7 Dec (v2, Luke: not marathon-only, P277): `ideas/engine-room-nutrition/2026-12-07-teleprompter-runner-5.md`: 3 running reels not tied to an event (4 runs from a 9-to-5, old pace first run back, pre-run coffee) + 2 team-sport in the oranges shape (DL1 calves lock at 70 minutes, DL4 6 pints); no gels and NYC fuel clock banked for the first week of January; ask on an end card + pinned: comment your goal time, I'll reply with your clock.**

**6 Dec, posting rule (P276): new reels go out as IG trial reels first, several a day allowed (an hour or two apart for replies); TikTok only gets the version that read at 24 h; winners shared to the profile, losers re-edited as new trials; race-week reels skip the test. Today: 05 v2, 04, 08 as trials.**

**6 Dec, Luke's 5 Gemini images in (G2, G7, G8, G10, G11; `motion/dec5/gem/`): 05 noon plate v2 re-edited for the body (take reordered: the 2pm roll and 'you blame your fitness' straight after line one, UEFA moved after the plate as proof, ask = DM or comment kick-off time + weight), 04 and 08 rebuilt; all three sent. Luke takes the old noon-plate trial down and reposts v2 as a trial.**

**6 Dec review (`ideas/2026-12-06-valencia-noon-stretch-review.md`): Valencia sub-3:30 (profile) 4,658 IG, skip 37.9%, 21 s on 88 s, the week's best: keep the pace-card format for every spring race week. Noon plate trial 1,623, skip 39.3% Lower (protein-washing 60.1%): the frame-one fix worked, the body didn't (half gone by 0:05, 10 s, 0 comments). Stretch reel on the profile 2,145, saves 1.3% and shares 0.9% Higher, skip 45.4%: a keeper, not reach. Next: 04 Mars bar trial today; 08 waits for G10/G11.**

**5 Dec, the 5 takes edited (P275: no captions, Luke adds them; WHAT / WHEN / HOW MUCH / WHY and race-time cards in the top band; full-screen pain pictures): `motion/dec5/` (05 noon plate, 08 HYROX, 04 Mars bar mutiny, 02 fuel theatre, Valencia sub-3:30; pipeline base5.py, build5.py, reels5.py, cards5.html; MP4s sent in chat, not committed). Free stock couldn't show the pain moments, so 12 Gemini prompts went to Luke (`motion/dec5/gemini-prompts.md`, G1 to G12 into the Drive folder); stand-ins until then (credits in the README). HYROX: the first 'But the clock,' and 'send me' cut.**

**5 Dec, Valencia sub-3:30 race-eve reel rebuilt in the Dublin pace format (Luke: paces per K, signs, gels): HOW TO RUN A SUB-3:30 / VALENCIA MARATHON / (GELS AN HOUR LATE) (LATE red, Luke's title shape); 0-10K 5:00-5:05, 10-30K 4:45-4:50, the Bioparc 31-34K, 34K home; signs 51:00, 1:39:30, 2:28, 3:16, finish ~3:27; own gels every 30 min from 0:20, course gels kept as spares; 'tomorrow' is 'on Sunday' (G28); other goals in the caption. Earlier v1: RUN 3:30:01 AT THE / VALENCIA MARATHON? / (GEL 1: AN HOUR LATE), `ideas/engine-room-nutrition/2026-12-05-script-valencia-330.md`, card `motion/valencia/valencia-330-*`; check.py PASS after one review (G21 G22 G23 G29 fixed); ERN trial + TikTok today.**

**5 Dec, DEAD LEGS series, 5 scripts gated (P271 to P273; research `research/topic-map/2026-12-05-gemini-team-sport-voc.md`): teleprompter `ideas/engine-room-nutrition/2026-12-05-teleprompter-dead-legs.md`, cards `motion/dead-legs-series/`. DL1 WHY YOUR CALVES / LOCK AT 70 MINUTES / OF A MATCH (NOT SALT) (8/9); DL2 WHY YOUR LEGS DIE / AT 7PM TRAINING / (DON'T BLAME AGE); DL3 HOW TO EAT WHEN / NERVES MAKE YOU SICK / (10AM MATCH); DL4 WHY 6 PINTS AFTER A / MATCH PUT YOUR LEGS / IN BITS ON MONDAY; DL5 HOW NOT TO BLOW AT / YOUR 1ST TRAINING / BACK AFTER XMAS (7/9, needs Luke's yes; post 15 to 20 Dec). One gate review, 18 FAILs fixed and listed. FACTS: the pints (Burke 2003, Parr 2014, about 6 pints' worth), the refuelling amount.**

**4 Dec, rebuilt before the 5 Dec filming (P270, row 35): teleprompter `ideas/engine-room-nutrition/2026-12-05-teleprompter-filming.md`, 5 reels (02 oranges, 03 empty by full time, 04 cutting carbs costs, 05 3pm kick-off lost at noon, 08 HYROX isn't leg day). Titles are the cold reviewer's rewrites (about 8/9) through ost_check; cards in `motion/term-reels/titles/`; line one is theirs; frame one is Luke alone for 3 s. check_term now runs ost_check, T10 and T11. 01 is re-cut with no filming (PROTEIN BARS STARVE...); 06, 07 and 09 are held. Pre-mortem: `ideas/engine-room-nutrition/2026-12-05-premortem-ledger.md`.**

**4 Dec, PROTEIN-WASHING posted (IG trial + ERN TikTok), first read ~3h (`ideas/2026-12-04-protein-washing-trial-review.md`): IG 373 views, 132 viewers, skip 58.3%, 4s, 0 comments; TikTok 172, 6.8s, 1 follow. Half gone by 0:02: busy collage frame one + a title with no lever (rows 22, 27 repeated; new row 35). Verdict: re-cut the same take in 7 days with the frame-one template and a lever title; hold the other 8 term scripts until it reads.** Before that: **4 Dec, reel 01 PROTEIN-WASHING edited and ready to post** (`motion/term-reels/01-protein-washing-final.mp4`, 52 s, Miranda's structure in our house style, P263 to P269): ERN IG trial reel + ERN TikTok + Luke's personal TikTok (the page test from the 3 Dec council). The ask is 'comment your snack, I'll reply with its carbs' (P266): reply to every comment within the first hour. Read at 24h: skip, 3 s hold, comments per 1,000 views.

**1 Dec, batch 1 gated (Luke: "Go"; P252 to P256, SCRIPT-CORE.md): 5 scripts, titles the cold reviewer's 8/9 rewrites, one review each, fixes listed, check.py PASS:** (01) DEAD LEGS ON YOUR / 6PM 10K AFTER WORK? / (THE 4PM FIX), profile; (02) NEVER STRETCH AFTER / YOUR RUNS: GUILTY? / (THE 10-MIN SWAP), trial (strength payoff repeats 22 Nov); (03) DO 2 WEEKS OFF UNDO / YOUR RUNNING? / (12 RUNNERS TESTED), profile, post 15 to 18 Dec, dated calendar card; (04) THE WRONG MEAL DEAL / BEFORE YOUR 7PM / MATCH? (3 SWAPS), trial; (05) TOO NERVOUS TO EAT / BEFORE YOUR 10AM / MATCH? (1-HOUR FIX), trial. Teleprompter `ideas/engine-room-nutrition/2026-12-01-teleprompter-batch1.md`; title cards `motion/batch1/`; workflow `ideas/2026-12-01-batch-workflow.md`. Luke to OK: the stretch routine and its 6-week progression (coaching). Post 04 and 05 at least 7 days apart; 01 replaces the unposted snack ranking.
**Edited 1 Dec from Drive (`motion/batch1/`, `build.py 01|02|03`):** 01 1:22, 02 1:08, 03 1:11; white title band 3 s, top bands per stage, full-screen motion cutaways (anim.html) with Luke's audio underneath, Anton captions, -14 LUFS; sent in chat. Takes differ from the scripts in places: 02 says strength cut injuries "by about a third" (the review: to about a third), so the graphic says 'injuries cut'; 01 says '31g' (confirmed by two other models) and 'the protein bar you typically grab' (no label on camera).

**2 Dec, niche locked (CORE.md: 'pro methods, shrunk to fit a working day', the counter-position, 5 pillars, 4 series: STEAL THE PRO'S, DESK-JOB ATHLETE, MATCH DAY, AGAIN; council `ideas/2026-12-02-council-niche.md`; marketing-council skill installed). Batch 2 gated, teleprompter `ideas/engine-room-nutrition/2026-12-02-teleprompter-batch2.md`:** 06 HOW TO STEAL 4 RUNS / FROM A 9-TO-5 (profile); 07 OLD PACE WRECKS / YOUR 1ST RUN BACK (trial); 08 STEAL THE NYC MARATHON WINNER'S FUEL CLOCK (trial, 7+ days after the next STEAL); 09 EVEN 2 BANANAS WON'T STOP MATCH CRAMP (trial); 10 'NO FOOD LATE' COSTS YOUR LEGS AFTER 10PM TEAM TRAINING (trial). Cards `motion/batch2/`. Cut as repeat payoffs: the pro footballer's plate, the lunch-break 4 x 10, match week, the 66 days, 30 minutes without stopping. Still to source: blowing at 20 minutes, rest-day tiredness, a pro strength session, the 3 stages, the 80/20 week (clashes with 06). Luke to OK: coaching rows in 06, 07, 09; send-us-your-week offer; the 62km diary in his words.

**3 Dec, team-sport batch in Miranda Shanahan's shape (P263), gated with `gate/check_term.py` + one review, fixes listed:** teleprompter `ideas/engine-room-nutrition/2026-12-03-teleprompter-batch3.md`: (01) PROTEIN BAR BEFORE TRAINING? / Protein-washing; (02) HALF-TIME ORANGES ARE / Fuel theatre; (03) SUNDAY LEAGUE PLAYERS HIT / The 75-minute wall; (04) WENGER'S ARSENAL HAD / The Mars bar mutiny; (05) WHAT TO EAT FOR A 3PM KICK-OFF / The noon plate. All ERN IG trial reels + ERN TikTok; 01 also on Luke's personal TikTok (the page test, council `ideas/2026-12-03-council-team-sport-accounts.md`). Carb-check carousel drawn (9 Irish products, `motion/carousel-carbcheck/`). P259 to P263 (why now/us/reply/stop; Life-Force 8 tension; attention literacy; repeats allowed; Miranda's shape).

**3 Dec, next carousel planned, council reviewed (`ideas/engine-room-nutrition/2026-12-03-carousel-10k-fuel.md`): 4-HOUR MARATHONERS / ACTUALLY FUEL / LIKE IT'S A 10K** (ACTUALLY red, the cold reviewer's 8/9 rewrite, 2 rounds), 7 slides, Pugh 2018 (96 Dublin and Liverpool runners, about 24 g an hour) against our clock; built for followers, because 3 of 3 IG carousels never left them (Feed 97% to 99.8%); comment ask on slide 2 (0 comments on 4 carousels, they stop at 2.7 slides); keep card slide 5. Elite carousel final at 8 days: IG 1,020 views, 347 viewers, 8 saves (2.3%); TikTok 587, 2.7/7, 12 saves. **HELD by Luke 3 Dec (P259: no urgency, gel-brand message, no reason to reply); banked for 28 Dec to 4 Jan.** Pre-mortem done and drawn 3 Dec: 6 slides in `motion/carousel-10k/` (number on slide 2, comment 0/1/2, the 1-vs-2 track, keep card, CLOCK + goal time).**

**25 Nov, series entry 2 gated: KIPCHOGE ACTUALLY / STARTS EASY RUNS AT / SUB-4 MARATHON PACE** (ACTUALLY red, 8/9 cold review, Luke to confirm), ERN trial, `ideas/engine-room-nutrition/2026-11-25-script-kipchoge-easy.md`: his easy 10K starts at about 5-6 min/K (Canadian Running 2021) = sub-4 race pace; your 30-minute easy run in 3 paces from Daniels' formula (sub-4 7:00-7:05, 6:30-6:35, never quicker than 6:05); hook 44 ('What if I told you...', Luke's shape), script 296; one review, G22 G29 fixed; P226 passes (a ceiling, not 'slower makes you faster'); scorecard 11/12; frame one title only (the one change from Almgren). Card `motion/kipchoge/`. FACTS 'Kipchoge's easy runs'. **Shelved the same day by Luke (P245): the 5-6 min/K was a reporter's visual estimate of a shakeout's first steps; hooks carry measured numbers only.**

**2 Dec, Dead Legs EP2 edited via the Riverside connector:** recorded 2 Dec (Jamie's four options: backyard, marathon, Hyrox, ATHX; wedding Feb, honeymoon to April). YouTube cut 26:51 1080p (cold open, bumper, 15 cards, 13 chapter tags, punch-ins, vote card) + 6 9:16 clips with corrected captions; package `podcast/2026-12-02-youtube-ep2-package.md`; build `motion/dead-legs/ep2/` (build_yt.py, build_clips.py). Jamie's 'winner went 35 or 36 hours' unverified: card shows the 2025 result (29 laps, 194K). Windsor has no YouTube yet; no Spotify connector.

**1 Dec, Dead Legs EP1 posted (YouTube, Spotify); EP2 cue card v2 (`podcast/2026-12-01-episode-2-outline.md`):** Jamie hasn't switched; he picks his A race in 2 weeks from backyard, ATHX, Hyrox or a marathon. Episode = rate the four out of 10 (suffering, fits a full-time job, bragging rights), 'what even is ATHX?' (Luke asks), how long would you last in a backyard, Jamie's off-season session; listeners vote by comment word; 5 planned clips; rule: say the question back before every answer.

**30 Nov, STOP JUDGING / YOUR RUN BY THE / FIRST 10 MINS posted 7:10pm (profile collab, not the planned trial), first read ~1.25h (`ideas/2026-11-30-stop-judging-first-10-review.md`):** 676 views (426 IG, 250 FB), skip 50.0% Higher, 8s, 0 saves, 0 shares, 0 follows; TikTok 261, 7.8s. Causes: row 26 repeat (the 8 Oct first-10-minutes reel's payoff, so trial-only, but posted to the profile); a title that never cleared the cold review (4, 8 failed by the gate, 5, then my unreviewed 7/9 shortening); line one recorded as 'Why do so many people judge...' (row 30). Edited by Claude from Drive (`motion/first-10/reel/`): the Drive connector takes 10 MB per upload, so videos go back through the chat.

**30 Nov, Dead Legs EP1 YouTube final v2 (Luke's notes: intro pauses, too few cards):** `dead-legs-ep1-youtube-final.mp4` (25:18, 720p, -15.5 LUFS): intro pauses cut, 23 animated full-screen cards, 13 chapter tags, 75 punch-in zooms; package and chapters in `podcast/2026-11-30-youtube-ep1-package.md`; graphics `motion/dead-legs/aon/anim.html` + `render-anim.js`. Spotify: Spotify for Creators, upload the same MP4 as a video episode (audio goes to other apps by RSS). Still open: the sign-up link, burned-in Riverside captions, the Gemini thumbnail.

**30 Nov, podcast clips first read (`ideas/2026-11-30-podcast-clips-review.md`):** 4 Riverside clips, 191 to 239 TikTok views, 3.9 to 5.5s watched except 100K WITH A SCHOOL BAG (14.9s, 7.72% full: the only title with a picture); 2 IG follows in total; small blue caption box (row 33 repeat), auto picks, posted from the new accounts DEAD LEGS POD BY ERN (Instagram + TikTok, near-zero followers, so ~200 views is the start line); Luke: the school bag won because it was specific AND unique. From episode 2: hand-picked clips, a white top-band title through the title-producer, IG trial reels, series line + comment word. Episode 2 (Tue 1 Dec): Jamie's switch from the backyard to another race (to confirm), `podcast/2026-12-01-episode-2-outline.md`. Podcast name in use: Dead Legs (Luke's notes, 28 Nov).

**24 Nov, Almgren trial first read (`ideas/2026-11-24-almgren-trial-review.md`):** 1,877 views, skip 32.9%, 17s, 21 saves (1.1%, best trial save rate), shares 0.2%, 1 follow; on the oranges line. Followers: share this reel to the profile at 24h if 4K+ (or 3K+ climbing, skip under 35%). **25 Nov, ~15h+: 3,777 views, skip 36.9%, 19s, 40 saves (1.7%, equal to the fourth hour), 1 follow; edit 1:49 (20 s over); verdict: Share to everyone.**

**24 Nov, reel gated (the pro's plan scaled, P244): STEAL THE NYC / MARATHON WINNER'S / LONG RUN (FOR SUB-4)** (STEAL red, 8/9 cold review, Luke to confirm), ERN trial reel, `ideas/engine-room-nutrition/2026-11-24-script-almgren-long-run.md`: Almgren's 40K in four faster 10K blocks shrunk to the 4 x 10 (40 minutes; sub-4 6:40-6:45, 5:55-6:00, 5:40-5:45, 5:25-5:30); hook 44, script 329; one review, G22 G29 fixed; check.py PASS; **new SCRIPT-SCORECARD.md (12 markers from our data): 11/12**; council: film it, bank 'the pro's session, scaled' as a series at 2,500+ views. Cards `motion/almgren/` (title, overlay, the 4 x 10 card). FACTS 'Almgren's long runs'. P244 (shortest version; the pro objection answered by 0:15).

**23 Nov, topic map (P243; Luke: stop posting into the abyss):** `research/topic-map/2026-11-23-topic-map.md`, read with the topic bank on every title run. 37 to-camera accounts pulled via Apify (about $10; runner `scripts/apify_run.py`, header auth, key kept outside the repo; outliers `scripts/topic_outliers.py`). Ranked: (1) carbs don't make athletes fat, 7 accounts; (2) what the pros eat against you; (3) match day timing; (4) zone 2 (needs a fuel reason in FACTS); (5) eating after training; (6) the fuel plan explained; (7) don't win the first 5K. Shapes that pull: the experience line, Sorry gurus, 10 tiny habits, Team X or Y, rating 1 to 10, comment the word. Council: #1 first as a trial, #3 second. Facts needed before #1 and #2. **Same day, YouTube (7 channels) and Reddit (7 subreddits, first real pull) added: `research/topic-map/2026-11-23-research-review.md`, the one review to read before ideation** (5 findings: food as permission, easy running and the fear of looking slow, the pros against you, team sport lives on reels not Reddit, identity carries Reddit; 9 topics; the shapes that pull). About $14 spent. Next: Luke reviews, then topics and titles from it.

**22 Nov, life-calendar training app (Luke's idea; `ideas/2026-11-22-life-calendar-training-app.md`):** council verdict: don't build; run it by hand by email to 18 Dec, runners only ('send us your week, we'll slot your runs and when to eat'); pass = 50 requests + 20 week-2 returns, then a web form with no integrations; calendar/Garmin sync last (work Outlook admin consent, Garmin approval, GDPR health data). Waiting on Luke's yes.

**22 Nov, Seth Godin / 1,000 true fans plan (Luke pasted the transcript):** `ideas/2026-11-22-seth-godin-true-fans-plan.md`. Klaviyo: 590 on the list; sign-ups about 7 a day (26 to 31 Oct) down to about 2.6 a day (1 to 21 Nov); the 18K fourth-hour reel didn't move them; 0 to 8 clicks per email, so under 10 true fans. Council verdict: now, the one-sentence audience (3:30 to 4:30 spring marathoners who hit the wall or hate gels), 20 founder fan calls by 13 Dec (the next email asks what they ate before their last long run), and the weekly loop counting true fans (target 100 by 31 Jan); test the email ask back in one reel's body (the CTA move on 12 Nov may explain the drop). Luke's answers the same day: audience yes; the bar is a training bar, before, during slower runs and after, never a gel at race pace (P237); the non-marathon slot stays if it's the same runner on a training run (Sunday league and the broad 'fit again' fail that test); Luke does 10 calls, which double as a podcast segment. Bar status settled 22 Nov (P238): not available, no date, don't ask again.

**20 Nov, TED-Ed cutaway plan for the 3:59 reel (Luke: plan first, no visuals yet):** `ideas/engine-room-nutrition/2026-11-20-teded-visual-plan-3-59.md`. A/B of one take as two IG trial reels: A cuts to full-screen (9:16) cream-paper animation for the bunching, the last 2.2K and your next run (about 48 s, 5 or 6 shots each); B is the gated band-only version. Luke stays on camera for the hook, every ask and the 40K instruction (the clock card animated in the band). Keep A if watch time is 3 s+ longer and retention at 0:45 higher with saves no lower. Waiting on Luke: yes to the A/B, full screen vs band, the recorded audio. Storyboard stills come before any animation. **Luke chose full screen with his audio underneath and killed the stick figures (P229): new rig and 4 style stills in `motion/three-59/teded/` (cast, the 2:59 vs 3:00 columns, the 3:57:40 gantry, the 14:52 watch); later: main runner fair-skinned, ERN logo on every frame, and **4 full-screen cutaways rendered** (`motion/three-59/teded/out/cutaway-[1-4]-*.mp4`, 16 to 21 s each, timed to the script; where each goes: `motion/three-59/teded/README.md`).**

**22 Nov, 'I LET MYSELF GO' at ~5h (`ideas/2026-11-22-let-myself-go-review.md`):** posted as a profile collab, not a trial: 807 views (543 IG), skip 58.9% Higher, 10s on 1:49, 0 follows, Feed top source; two thirds gone by 0:04; TikTok 126, 7.9s. Causes: shown to marathon followers, not restarters (ledger row 34); the before/after not in frame one; 'If you've ever...' a fourth time; too long. Re-cut 22 Nov (Luke: new hook only, body kept, trial reel): hook 'This was me, and you've said it too...' (44 words, gated), frame one = title over BEFORE/NOW photos (motion/again/let-myself-go-frame-one-before-after-9x16.png); first-run-back as a trial only.

**22 Nov, the again series, two reels gated (Luke: "These are super fucking good!"):** (1) **'I LET MYSELF GO' / 10/10 HABITS TO / GET FIT AGAIN** (9/9), `2026-11-22-script-let-myself-go.md`, hook 41, script 325; (2) **STOP DREADING YOUR / FIRST RUN BACK / (10/10 NICHE HABITS)**, `2026-11-22-script-first-run-back.md`, hook 40, script 319; both ERN trial reels, Rory's shape (a marker per item, P240), one review each, fixes listed; FACTS "The restart"; cards `motion/again/`; comment START -> full list + first run by email. Luke's 6 and 5 edits applied 22 Nov (vetted: muscle memory softened, the week-off and calf-soreness claims cut; parkrun = free barcode, P241). P240; check.py: 10/10 lists, `series: again` (up to 10 markers), `moment: training` (food allowed).

**21 Nov, two reels gated (Luke: "Yes write both scripts"):** (1) **'I DON'T NEED GELS' / KILLS 4-HOUR MARATHONS / (THE FIRST 2 HOURS LIE)** (KILLS red, 8/9), ERN trial reel (G32), `2026-11-21-script-no-gel.md`, hook 44, script 296, one review, G22 G29 fixed; card `motion/no-gel/no-gel-clock-16x9.png`. (2) The non-marathon slot (P234): **YOU'RE WASTING YOUR / PRE-RUN COFFEE / (ONE INSTANT? HALF A DOSE)** (WASTING red, 8/9), ERN trial, `2026-11-21-script-coffee.md`, hook 41, script 283, one review, G22 G23 G29 fixed; card `motion/coffee/coffee-dose-card-16x9.png`; FACTS "Caffeine before a run". P233 (no "only we could post it" test, scorecard out of 9, bar 8), P234 (one non-marathon topic in every set), P235 (send line at the end, card by 0:30; G19).

**21 Nov, 3:59 at ~15h + polls (`ideas/2026-11-21-3-59-review.md`):** 6,186 views (3,947 IG, 2,239 FB), skip 37.9% Higher, **24s**, saves 0.5%, shares 0.2%, 1 follow, 0 comments; above the typical line. The send line at ~0:44 lost almost half of who was left (32% to 18%; second time an ask in the body made a step) and the clock card came after it. Proposal for Luke: send line to the end (P204 change). Polls: ERN no gel 82% (9 of 11), personal peak at 30+ 56%. **Today: the no-gel reel as an ERN trial** (G32: the fourth hour was 6 days ago); titles `2026-11-21-titles-no-gel.md`. **Topic bank (P232):** `2026-11-20-titles-30-from-the-greats.md`, read first on every title request, TED-Ed shapes at the front.

**21 Nov reel gated (Lane A, first evergreen trial): WHY SO MANY / MARATHONERS FINISH / AT 3:59** (3:59 red, title only on screen; Luke chose it over the cold reviewer's 3/10, `luke_override: G12`), IG trial from ERN + TikTok, `ideas/engine-room-nutrition/2026-11-21-script-3-59.md`; Allen, Dechow, Pope and Wu 2017 (9.5M finishes, 51.4% more in the minute under 3:00, the speed-up from 40K); hook 44, script 286; one review, G21 G22 G29 fixed (no "felt empty" claims: the study measured times, not feelings); check.py PASS. Keep: the last 4K clock card (`motion/three-59/three-59-clock-card-16x9.png`, 38 to 41K for sub-3 to sub-4:30). **Hook rewritten to Luke's shape (P228, interest beats need off season):** "You'd think so many marathoners finish at 3:59 because they want sub-4, but there's a deeper reason", then 4:00 as the line between winning and losing (the paper's reference point, never "loss aversion"), stage 1 opens on the 50% fact and busts the pacer myth. The YOU WEREN'T EMPTY test is dropped (a race-moment title with no race coming); P227 (a title test changes the title only) stays as the rule for future tests.

**20 Nov, P225 (Luke): most viewers have no race, so evergreen first, specific close to the event.** Two lanes (`ideas/engine-room-nutrition/2026-11-20-evergreen-lane.md`): Lane A evergreen (identity like nerves of steel, or TED-Ed why / how that ends in something they use; trial first), Lane B events close to the date. G5 amended for Lane A; C8 partly settled. **Valencia moves to race week** (from about 30 Nov; the gated script and its 3 titles stay banked). Trial slate: `2026-11-20-titles-evergreen.md`.

**20 Nov reel gated: VALENCIA MARATHON / GELS START AT 16.2K / (AN HOUR TOO LATE)** (TOO LATE red, 7/10 cold review, Luke's yes 19 Nov in `ost_score_ok_by_luke:`), IG trial from ERN + TikTok, `ideas/engine-room-nutrition/2026-11-20-script-valencia-gels.md`; hook 42, script 314; one review, G21 G22 G29 fixed; check.py PASS. Cards `motion/valencia/` (title card, 9:16 overlay, the Valencia clock card from the stage 1 save line). check.py G10 now takes `ost_score_ok_by_luke:` for a title under 9 that Luke said yes to.

**Gut carousel posted 19 Nov 9:41am, first read (Windsor):** 429 views, reach 158, 1 like, 2 saves, 0 shares, 2.7 views a person; reach stalled (heavier carousel 1,380); 8.7h screenshots: 633 views (455 IG), 171 viewers, Feed 99.8% (never left followers), collab confirmed, 3.7 views a viewer; causes: it reads as an ad, a repeat topic; next carousel back to the plain white look (`ideas/2026-11-20-gut-carousel-review.md`).

**19 Nov, carousel drawn, waiting on Luke's OK for the repeat:** 'GELS MAKE ME SICK'? / 2 WEEKS CUT IT 60% / (YOUR MARATHON GUT PLAN) (SICK red, 8/10 cold review), 9 slides in ERN colours, `motion/carousel-gut/` (`ideas/engine-room-nutrition/2026-11-19-carousel-gut.md`); Costa 2017 and Miall 2018 in FACTS (Gut training). The watch carousel was killed by the reviewer (posted 5 times since 14 Oct). Last carousel (heavier): reach 1,362, saves 0.6%, about 2 views a person (aha at slide 6, the numbers only in the caption, 19 slides). ost_check: % now counts as a unit.

**19 Nov, saves deep dive (Luke: "look deeper on the saves"; `ideas/2026-11-19-saves-deep-dive.md`):** across 22 reels every one at 1.6%+ saves handed over numbers per goal time to carry into the race (hand plan 2.7%, wrist numbers 2.6%, NYC 2.6%, gel clock 2.0%); rules, rankings and stories 0.3% to 0.8%. **P224 / G34:** a `Keep:` field with 4+ numbers on screen per goal time, the save line names the act. **P223:** no medical-tent lines (G18 flags them).

**19 Nov, 30K reel at 16h (profile collab + FB, not a trial; Luke's screenshots):** 7,239 views (4,678 IG, 2,561 FB), **skip 29.5% Lower, 23s, 4 follows**, saves 0.6% and shares 0.1% Lower; second-best profile reel of November; half gone by 0:08, body held (no 0:45 step); saves low because the takeaway is short enough to remember (row 18), shares because the send line pointed at a friend's weakness. Next script: a clock or table to keep on screen, a send line that flatters the friend, a myth killed in line one. P222 (Luke): captions are barely read, never the diagnosis; read the post type off the insights before comparing (`ideas/2026-11-19-brain-30k-trial-review.md`). Oranges at ~40h: 2,468, skip 33.4%, 17.1s (missed the 2.8K to 3.6K forecast).

**18 Nov: YOUR BRAIN QUITS AT / 30K OF A MARATHON / (IT'S NOT WEAKNESS) gated** (`ideas/engine-room-nutrition/2026-11-18-script-brain-30k.md`, posted 18 Nov as a profile collab + FB, not a trial). Nybo 2003 read into FACTS ("The brain at 30K": 6 men, 5.2 to 2.9 mmol/L, effort felt harder; no "apathy" in the abstract); the 10 minutes is a decision rule, not a lab number. check.py: hook 40 to 45 words (P218) and captions 2,200 characters or fewer from 18 Nov. Graphics `motion/brain-30k/` (white card, 9:16 overlay, text-only cover). **Retitled before posting (Luke, 18 Nov, P220/P221): NEVER DECIDE TO WALK / AT 30K OF A MARATHON / (WAIT 10 MINUTES)**, NEVER red, the ost-reviewer's first pick of 14 (`2026-11-18-titles-brain-30k-v2*.md`); cards `motion/brain-30k/brain-30k-v2-*`; then rewritten for it (Luke: "go ahead and produce the script", his own 30K voice lines): line one says the title back, the turn by ~0:10, Cian's "3 things, each harder" from ~0:15 (1 OF 3 to 3 OF 3 (THE HARDEST) on screen); hook 43 words, script 302; one gate review, G22 (pace now matches the wall reel: 15 to 20 s/K slower) and G23 (no decision before 3:00 off the race time) fixed; check.py PASS. **Body pictures (18 Nov):** `motion/brain-30k/brain-30k-scene-[0-4]-*-16x9.png` (page `motion/brain-30k/scenes.html`, `?s=0..4`): the hill at the 30K sign, the 3 voice lines + fuel gauge (1 OF 3), the 2:50 gel (2 OF 3), 10 MIN no decision before 3:00 (3 OF 3 (THE HARDEST)), passing a walker at 38K with the 3:20 gel; cover `brain-30k-v2-cover-16x9.png` (text only).

**Tue 17 Nov, two reels gated (ideas chat, Luke: "the two posts for today and the scripts"):** (1) The walk reel is **killed** (Luke: "walk at 2.5K of what?"; he runs from the start, he doesn't walk). (2) Match reel repackaged after Luke's "last 15 of what? pros in what sport?": **SUNDAY LEAGUE LEGS DIE / AT 75 MINUTES / (EVEN IN THE PREMIER LEAGUE)** (10/10, DIE red; the bracket needs Luke's yes; Bradley 2009 Premier League fade in FACTS; new must-pass on the scorecard: every of what / in what / who answered on screen), IG trial reel from ERN only, `ideas/engine-room-nutrition/2026-11-17-script-match-last-15.md`, one review, 4 fixed; FACTS "Match day fuel, soccer" added (UEFA 2021 read from the full text; the Premier League under-eating line cut). Mockups `ideas/engine-room-nutrition/mockups/2026-11-17-*-frame-one.png`. Later 17 Nov (Luke: "the exact leagues"): the audio names the Danish fourth division (Krustrup) and the Premier League (Bradley 2009: about 20% less in every one of 5 positions, read from the abstract); only the fade was measured in the Premier League, not the empty fibres or the fixes; per-stage source tags on screen; frame one = the fourth-hour title card (no photo row); the graphics prompt for the gate chat is in chat. Then Luke picked the titles: **ORANGES WON'T SAVE / YOUR LEGS AT 75 MINS / (SUNDAY LEAGUE)** (WON'T red, 9/10) with **SUNDAY LEAGUE LEGS, / PREMIER LEAGUE FUEL / (STILL FLYING AT 85)** (FUEL red) as the second trial reel; white covers asked of the gate chat; stage cards unchanged. Final (Luke: no second opening, pick one): **A**, after the pre-mortem and council; send line 'whoever brings the oranges at half-time', pinned 'What does your team eat at half-time?'; B banked as a series name. Stage pictures (17 Nov, ideas chat, Luke asked): motion/match/match-scene-[0-4]-*-16x9.png (page motion/match/scenes.html): the empty 15, half the plate, 3-4H before kick-off, oranges crossed out for 30G, first to the ball at 85'; the text-only cover is match-a-title-16x9.png. **Posted as an IG trial 17 Nov 6:04pm; at ~2h 613 views, skip 27.8%, 14.2s, 3 shares, 1 save; the caption was cut at Instagram's 2,200 characters (the plan missing), rewritten at 1,774 for Luke to edit in; gate chat: add a caption-length check.** **At 12.5h (18 Nov): 2,308 views, skip 31.3%, 16s, 10 saves, 4 follows; half gone by 0:05, a step at ~0:45; Luke wrote his own opening; forecast 2.8K to 3.6K at 24h (`ideas/2026-11-18-oranges-trial-review.md`). Next: the 30K brain reel as a trial today, script prompt for the gate chat given in chat.** **18 Nov, P219 (Luke): one chat end to end; built `gate/ost_check.py` (fails every title Luke killed this week, passes the oranges and the fourth hour), the `ost-reviewer` agent, the `title-producer` skill and `motion/title-cards/make_title.js` (30K cards in `motion/brain-30k/`); the weekly loop needs Luke's OK to schedule.**

**17 Nov, YouTube long-form chat set up:** `youtube/README.md` (monthly calendar, links to podcast and emails); brief `youtube/2027-framework-brief.md`: OUR 2027 FRAMEWORK, Sun 3 Jan, 18 min, built on the tank (about 500 g runs short at about 3 hours): fill it (8 to 10 g/kg), spend it slower (first 10K), top it up (30 g every 30), check it (10K signs); cold open the 4:02 sub-4 finish; email reason a race page with their four numbers; waiting on Luke's 6 answers. Later 17 Nov: the Art O'Neill documentary (race Fri 15 Jan) takes February's slot, out Sun 31 Jan; shot list in the README; title rewritten without the job line (voice.md); Seville guide moved to reels. Then (P214, P215): documentary title 8 WEEKS TO BEAT 10:35 (A 62KM NIGHT RACE, WITH A FULL-TIME JOB): the goal is top 10 in his class (10:35:37 last year), never "top 10" alone; chapter 1 is the bet from podcast ep 1 (Fri 20 Nov) plus the Sat 21 Nov benchmark. P216: no crew, phone only and optional; the documentary is 10 to 12 min, mostly the podcast's bet and result episodes plus 4 phone clips; Jamie an equal co-host (framework: two parts each); Luke's questions cut to 3. Podcast every Sunday from 22 Nov, so long-form moves to Saturdays: framework Sat 2 Jan, documentary Sat 30 Jan, built on the episode 1 predictions replayed against the result episode (Sun 17 Jan). Podcast name: see the podcast plan (DEAD LEGS, poll vs ON FUMES, locked Fri 20 Nov); the bar is out of the framework video (an implied claim next to "faster than you deserve").

**Podcast name (18 Nov, council, plan 0.12): DEAD LEGS, running, sport and fuel, by Engine Room; story poll vs ON FUMES Wed to Thu (On Fumes only at 6 in 10+), lock Fri; segment Dead Leg of the Week** (earlier: On Fumes; The Race Plan rejected by Luke as generic, P217; FTYD kept as the Jan video title; "The Engine Room" is an existing endurance podcast). **Master podcast plan + episode template: Claude doc https://claude.ai/artifact/6LftEYohSrQKg6iTE96QpG.** **Fri 20 Nov: record podcast episode 1, THE BETS (v2, P216: equal co-hosts, both bets in the open, a one-page cue card, no crew; Luke Art O'Neill top 10 in class 10:35, Jamie Western Yards top 10; title 8 WEEKS OR 28; v3: four rounds (on the record, why you won't make it, 8 weeks or 28, myth or fact for points), listener-picked forfeit, season scoreboard)** (`podcast/2026-11-20-episode-1-run-of-show.md`); **out Sunday 22 Nov, then weekly on Sundays; the result episode Sun 17 Jan.** Art O'Neill 62km, Fri 15 Jan, target settled: top 10 in the Ultra - Male class, 10:35:37 last year (say "in my class"); Jamie's copy of the run of show is a Claude doc (https://claude.ai/artifact/EW9WBoUzRLxujMCSU7U9a4); Norn Iron 100 29 to 30 May (~106 miles); Western Yards listed 5 June (to confirm). P214 look it up yourself; P215 jobs fine, no "better at work". **17 Nov, podcast challenge (dates, plan 0.8):** season 1 TOP 10 BY 15 JANUARY, Luke's Art O'Neill (Fri 15 Jan 2027, ranked), 8 episodes 9 Dec to the result 20 Jan; season 2 MAY HEAD TO HEAD, Luke's Norn Iron 100 and Jamie's Western Yards Backyard; record Luke's bet + a benchmark run this week; need last year's 10th-place time; your race is the story, their marathon the lesson (plan 0.7; race facts unconfirmed in FACTS). Chats (Luke, 17 Nov): "Podcast - Riverside" does `podcast/`; a new "YouTube long-form" chat does `youtube/` (monthly videos, first the 2027 framework); reels chats unchanged (`podcast/README.md`). P213: do it, don't tell Luke how. **17 Nov, podcast v2 (P212, Luke: a show we enjoy; long-form separate):** plan section 0: 25 to 30 minutes, fixed first minute, loose chat under chapters, quick-fire clip section, Luke vs Jamie spring rivalry; long-form monthly from early Jan, first the 2027 FRAMEWORK video, uncut, own email reason. v1: `podcast/2026-11-17-podcast-plan.md`. 20 to 25 minutes, one searchable question, 7 fixed parts starting from a real runner in the inbox (the ~200 plans are the authority, not our times); Luke the numbers, Jamie the listener's voice; season 1 ROAD TO SPRING, 10 episodes from Wed 9 Dec (3 at once) to Seville; it is the long-form YouTube for season 1; clips to TikTok, Shorts and IG trial reels, the best rewritten as a gated profile reel; the bar from January via the Lab, within UK/EU claims rules; episode 0 unpublished the week of 23 Nov. Waiting on Luke's 6 answers (rooms, spring races, Jamie, samples, email day, was the Dublin episode recorded).

**16 Nov, match reel brief: SUNDAY LEAGUE LEGS DIE / IN THE LAST 15 / (SO DO THE PROS)** (10/10, DIE in red; soccer only; A/B YOUR LEGS AREN'T GONE / IN THE LAST 15. / THEY'RE EMPTY., 9/10; Mohr 2003, Krustrup 2006, Balsom 1999, Harper 2017, Anderson 2017, Wenger's Mars bars; IG trial Sat 21 Nov 7am; needs Luke's yes and the grams in FACTS; `ideas/engine-room-nutrition/2026-11-16-brief-match-last-15.md`). **17 Nov: match reel graphics** (SUNDAY LEAGUE LEGS DIE / AT 75 MINUTES / (EVEN IN THE PREMIER LEAGUE)): title cards white and navy, 2 and 3 lines, 9:16 overlays, cover (drawn pitch scene), stage cards with source lines, all in `motion/match/`.

**16 Nov: the heavier carousel posted.** **Tue 17 Nov: ULTRARUNNERS WALK / ON PURPOSE. / MARATHONERS WALK AT 32K** (10/10, AT 32K in red; Hottenrott 2016 run/walk study; `ideas/engine-room-nutrition/2026-11-16-brief-walk-on-purpose.md`). Luke: post something tomorrow; the shoes script stays unposted. Three ideas killed on 16 Nov: the water reel (contradicts our gel-with-water advice), FINISHER → RACER → HUNTER (sorts and blames the viewer), £250 SHOES MAKE SOME... (a known debate; SOME lets everyone out; the study measured economy, not race times; the payoff blames pacing, not shoes). The five levers under every winner and the tightened scorecard: `ideas/engine-room-nutrition/2026-11-16-premortem-psychology.md`. Next filmed reel Wed or Thu, built from the levers first. 5 TACTICS to April.

**Posted 15 Nov 7:43pm: 4-HOUR MARATHONS DIE / IN HOUR 4 / (EVEN THE FIT ONES).** **Day 2 via Windsor (17 Nov, IG only): 18,023 views, skip 26.9%, 31.6s, 277 saves, 75 shares.** Windsor.ai for Social Media is connected (ERN Instagram only; TikTok not being added for now, Luke 17 Nov, so TikTok numbers stay as screenshots): Claude pulls per-reel views, reach, skip, watch time, saves, shares; the curve, sources and follows still need screenshots. At ~12h: IG + FB **14,995 (8,724 IG, 6,271 FB), skip 27.0%, 29s, saves 1.7%, shares 0.4%, likes 1.5%**, still climbing; TikTok 3,812, 14.9s, **8 follows**. Our best since September. Frame one on the brief for the first time in five posts (white title card full width, DIE in red, Luke alone, eyes on the lens): skip 60.5% (wall) to 27.0% in the same week. Luke's line one killed the 90-minute myth with proof. The evening rule was wrong (P144 already said time doesn't predict views). Template: this frame one; the myth killed first; the fuel lane with new twists. `ideas/2026-11-16-fourth-hour-review.md`.

**Posted 13 Nov 6:20pm (not Fri 7am): THE MARATHON WALL / HITS YOU IN 5 STAGES / (EACH ONE MORE BRUTAL).** At ~43h: IG + FB **2,002 (1,278 IG, 724 FB), skip 60.5% (our worst ever), 15s, saves 1.1% (best since 6 Nov), shares 0, 0 follows**; body flat at ~20% from 0:10 to 1:20; TikTok 954, 11.9s, 2 follows. Frame one: the title squeezed into the left half of a dark 16:9 card beside a finish-line photo (rows 33, 22, 4 repeated two days after row 33; fourth post running off the brief). Fixes: frame one delivered as a finished 9:16 overlay PNG; no post without the 0:00 screenshot matched; 7am; the wall off the profile until January (trial reels only). `ideas/2026-11-15-wall-5-stages-review.md`.

**Posted 11 Nov 8:47pm: THE 10% MILEAGE RULE / FAILED ITS ONLY TRIAL.** ERN TikTok at ~14h: 489 views, **13.6s, 3.05% full, 3 follows** (the body beat our last four), 2 saves, 0 shares, **most left at 0:01**. Frame one: a small mid-blue title on Luke's chest plus a cartoon runner from 0:00 (row 22, third post running); the title had no "you" and no feeling word. IG + FB at ~13.5h: **7,238 views (2,260 IG, 4,978 FB), skip 41.1% Lower (best of the last four), 16s, saves 0.4%, shares 0.1%, 0 follows, Reels tab top source**; flat overnight after 2h (evening posts 2 for 2); a step down at 0:38 to 0:45 at the CTA (row 9 repeat); the send line at 1:26 reached ~3%. Forecast 9K to 12K. Fixes: CTA to the end or the pinned comment, send line after the worked example, save after the first keepable number, 7am (`ideas/2026-11-12-10-percent-rule-review.md`). New title spec and feeling devices: `ideas/engine-room-nutrition/2026-11-12-feel-something-osts.md`. Fri: THE 5 STAGES OF THE / MARATHON WALL / (EACH ONE MORE BRUTAL). New ledger cause for the gate chat: a title you can't read in one second.

**16 Nov: £250 SHOES MAKE SOME / 4-HOUR RUNNERS SLOWER / (I PASSED THEM IN DUBLIN) ready to film** (`ideas/engine-room-nutrition/2026-11-16-script-super-shoes.md`, Tue 17 Nov 7am). One review: G21, G22, G23, G29 fixed. Joubert 2023 confirmed (a third used more energy at 10 km/h); a newer study the brief didn't have (Bolliger 2026) found about 2.4% saved at 10.5 km/h, so the audio says both. Luke to OK: what he wore in Dublin, £250, the returns line. Title card `ideas/engine-room-nutrition/overlays/2026-11-17-super-shoes-title-16x9.jpg` (template page `motion/title-cards/title-16x9.html`). FINISHER → RACER → HUNTER is dead.

**16 Nov: heavier carousel drawn** (`ideas/engine-room-nutrition/2026-11-16-carousel-heavier.md`): GAIN 1.5KG BEFORE / YOUR MARATHON / (OR RUN SLOWER) (cover v3, 10/10; v1 answered the quiz, v2 scored 7), weights 70kg to 71.5kg, 19 slides, waist-up close-ups, `motion/carousel-heavier/tiktok-3x4/` (TikTok tonight) and `instagram-4x5/` (Wed or Thu if over half the photos are viewed); caption, pinned comment, FACTS "Carb loading and the scales"; P211 (carousels: one beat a slide, the look). Fourth hour at 12h: 15K, skip 27.0%, 29s; its frame one is the template.

**16:9 rule for graphics (Luke 13 Nov):** every cover, card and picture Luke pastes above the video is 1920 x 1080 (YouTube thumbnail shape): `motion/covers/*-cover-16x9.png`, `motion/wall-cards/16x9/`, `motion/hour4-cards/16x9/`; scenes are already 16:9.

**Fourth hour graphics (13 Nov):** text cards `motion/hour4-cards/hour4-card-*.png` (DIE in red), scenes `motion/hour4-cards/hour4-[0-5]-*.png` (page `motion/hour4-scenes.html`), cover `motion/covers/hour4-cover.png` (empty fuel gauge over a runner); web image links in chat.

**12 Nov: THE MARATHON WALL / HITS YOU IN 5 STAGES / (EACH ONE MORE BRUTAL) ready to film** (13 Nov: BRUTAL in red on the title card; cover `motion/covers/wall-cover.png`, a runner face-first into a brick wall under the title; web image links given in chat) (OST changed by Luke the same day; text cards in the style Luke sent, `motion/wall-cards/wall-card-*.png`, and an illustrated scene per stage, `motion/wall-cards/wall-[1-5]-*.png`, page `motion/wall-scenes.html`) (`ideas/engine-room-nutrition/2026-11-12-script-5-stages-wall.md`, post Fri 14 Nov 7am). 0 FAIL after the one review (G21, G22, G23 fixed; G29 Luke's rehook). New from the 10% data: P204 (save after stage 1, send after stage 2, email ask pinned only; G19), P205 (title in the top band, black on white: `shoot_frame.js "spec=white&fit=line..."`), ledger row 33. Frames `motion/plan-frames/wall-*.png`.

**Posted 10 Nov ~1:16pm: 8 SPRING MARATHONS: / 1 CHANGE FOR YOUR PB** (profile collab + FB + ERN TikTok). At ~5h: 1,406 views (1,065 IG, 341 FB), **skip 48.0% Lower, 17s, shares 0.2% Higher, saves 0.5% Lower, 0 follows**; TikTok 700, 9.7s, most left at 0:02 (`ideas/2026-11-10-spring-ranking-review.md`). Frame one was the busy tier board, not the planned title-only frame (row 22 repeat; second post running). Next: THE 5 STAGES OF THE / MARATHON WALL, Fri 7am (brief `ideas/engine-room-nutrition/2026-11-10-brief-5-stages-wall.md`, needs Luke's stage names); frame one screenshot checked before posting.

**Posted 9 Nov 8:30pm: HOW TO RUN A SUB-4:30 / MARATHON (SECRETLY)** (profile collab + FB + ERN TikTok). At ~10h: 3,616 views (793 IG, 2,823 FB), **skip 51.3% Higher, 10s, saves 1.0%, shares 0, 0 follows**; Feed top source (it stopped at followers); TikTok 787, 10.1s, 1.5% full (`ideas/2026-11-10-sub-430-secretly-review.md`). The one-change test answer: the same title, line one and method don't carry a second goal 3 days later on the profile. No third (SECRETLY) reel; the 3:45 row goes in a caption or story. New ledger cause for the gate chat: a sequel to the same followers within days.

**9 Nov:** SUB-4:30 (SECRETLY) v2 ready to film (0 BLOCK; known risks G5, G13, G17; Luke allowed the 20 Oct repeat; frames `motion/plan-frames/s430-*.png`); its follow line promises sub-3:45 next. P194 the turn (G31) added. Spring ranking v2 blocked after 2 rounds (`gate/runs/2026-11-09-spring-ranking.md`): G8 needs Luke (the start-slow payoff repeats 1 Nov), G16 and G31 follow from it. Spring 2027 dates, entry routes and course facts in FACTS.

**Parkrun posted 7 Nov (blocked on G8 in the gate): 8,267 views, skip 44.9%, 14s, saves 0.2%, shares 0.1%, 0 follows (`ideas/2026-11-08-parkrun-25-review.md`); front held, body didn't (known advice). Sub-4 (secretly) at 3 days: 10.4K, 15 shares. Next: Monday the gated 4:30 sequel; this week IF YOUR SPLITS LOOK / LIKE THIS, DO THIS (needs Luke's 3 shapes); `ideas/engine-room-nutrition/2026-11-08-ideas-watch-time.md`.**

**14h read (6 Nov 21:10): 7,199 views (3,818 IG), skip 44.5% (Lower; the 1h 18.5% was mostly followers), 23s, saves 2.3% and shares 0.4% Higher, 0 follows. Next: HOW TO RUN A SUB-4:30 / MARATHON (SECRETLY); Valencia from 15 Nov as VALENCIA MARATHON / SUB-4 (THE 31K TRAP); parkrun blocked on Luke.**

**Posted 6 Nov 7:13am: HOW TO RUN A SUB-4 / MARATHON (SECRETLY)** (the just-to-finish script, profile collab + FB, not a trial; `ideas/2026-11-06-sub-4-secretly-review.md`). At ~1h: IG 1,034 views (731 IG), **skip 18.5% (our best ever), 21s, saves 2.3% Higher**, shares 0, follows 0; TikTok 293, 18.2s, 5.5% full. Formula: HOW TO [outcome + number] / [EVENT] ([TWIST]). Next topics: `ideas/engine-room-nutrition/2026-11-06-ideas-formula.md` (parkrun #1 for Saturday, needs Luke's 5K numbers).

**GATE.md built (4 Nov, P190).** 30 tests, the 4-line first-3-seconds gate
(P189) on top, every principle mapped (end of GATE.md). Checker
`gate/check.py`, hooks in `.claude/settings.json` and `.githooks/`, reviewer
`.claude/agents/gate-reviewer.md`, phone-size frame tool `gate/shoot_frame.js`.
**Waiting on Luke: the 24 contradictions (`gate/contradictions.md`).** Then
GATE.md goes to v1 and the [C#] lines change to his answers.

**First gate run: the 16 results refilm. Verdict: don't film it**
(`gate/runs/2026-11-04-16-results-refilm.md`, reviews in `gate/reviews/`).
v1 (the review's plan: refilm 15 seconds, keep the body) failed 17 tests; v2
(a full rebuild) failed 10. What's left is the topic: the 10-word test was the
payoff of 3 reels (G8, C21), no race inside 4 weeks (G5), the title names no
event (G11), and "every good result with splits" isn't a real count (G22).
The hook wouldn't commit the failing script, so it's kept as a record and its
teleprompter was removed. Recommendation: put the filming time into Valencia.

**Gate run 2: Valencia (5 Nov). Not ready to film** (`gate/runs/2026-11-05-valencia.md`).
v1 to v3 failed the reviewer on 11, 9 and 10 tests. Blocked on Luke's C22 (gels:
the clock vs 100m before a station, which never line up on this course), C23
(is a map fact enough for a course video's line one) and C24 (watch pace vs
clock time). The official 2026 map is in `research/`; Valencia facts in FACTS.md.
Post window stays 15 to 22 Nov. Today's post: the weekly winner repost (no filming).

**Gate run 3: "Just to finish". Ready to film** (`ideas/engine-room-nutrition/2026-11-05-script-just-to-finish.md`).
SAID JUST TO FINISH. / WANT SUB-4 MARATHON? Luke's "just write the script" covered
the repeat (C21), the premise and no deadline. Under P192's two tiers: 0 BLOCK
fails; known risks G17 (guessable for anyone who saw 14 Oct) and G18 (dream shape
near long run v4), in the file's box. IG trial from ERN + ERN TikTok. **Top-band frames (5 Nov):** `motion/plan-frames/jtf-*.png` (5 frames, 16:9, the hand plan fills in per stage). **Covers (5 Nov):** `motion/covers/just-to-finish-cover-watch.png` (FINISH 4:02 on a watch, recommended) and `-cover-hand.png` (the hand plan, 4 blanks).

**10% rule character motion (11 Nov, Luke: "actual characters... start to finish"):** `motion/ten-percent-characters.html`, one 1:33 cut (6 scenes), sent in chat.  `motion/ten-percent/` (3 MP4 scenes, one per stage, 16:9, plus stills of each last frame; page `motion/ten-percent.html`).

**Spring ranking top-band frames (9 Nov):** `motion/plan-frames/spring-*.png` (6 frames, 16:9; the tier board fills in D to S, unranked courses face down). The script is still blocked (`gate/runs/2026-11-09-spring-ranking.md`).

**Parkrun 25 top-band frames (6 Nov):** `motion/plan-frames/pr25-*.png` (5 frames, 16:9; the 3 ranges card fills in per stage). The script is still blocked on Luke (G8, G9, G16; `gate/runs/2026-11-06-parkrun-25-v3-full-file.txt`).

**P192 (Luke 5 Nov, "too strict"):** BLOCK tests must pass; RISK fails get one round,
then a Known risks box Luke sees before filming; 2 reviewer rounds at most;
reviews check the box before naming a cause. Reviews use one packet (~2 min).

**Two chats (Luke, 5 Nov, P191; RETIRED 18 Nov by P219: one chat does everything):** this chat writes scripts and owns GATE.md
and gate/; a second chat does ideas, topics and OST from `gate/prompts/ideas-chat.md`
and touches only ideas/. C22 to C24 settled (gels on the clock, grab water when
passing a station; the clock at every 10K sign).

**Live and waiting on Luke:**
- 16 results: is Luke's own 3:44:13 one of the 16? How many results came
  with splits, and how many held the second half? Read the first trial
  (459 views, 44.4% skip at 1h) at 24h.
- Cover v2 for the results video: one real runner's line ("about 10 minutes
  quicker than planned"), needs her OK; under C9 it's the grid cover or a
  0:03+ frame, never frame one. Fallback: a licensed photo of one runner
  checking their watch late in a race.
- **Valencia** (6 Dec): brief `ideas/engine-room-nutrition/2026-11-04-brief-valencia.md`;
  WHERE THE VALENCIA / MARATHON IS LOST; check the official 2026 map full size
  before scripting; post 15 to 22 Nov as a trial reel; race-week reposts
  (7 days, carb load, 24 hours) from 26 Nov.
- **Black Friday (27 Nov):** £250 SHOES FOR A / 4-HOUR MARATHON? vs DO YOU
  ACTUALLY NEED / SUPER SHOES? as a trial A/B; Luke's 3:44:13 and passing
  people in super shoes is line one; price to check; post by 25 Nov.
- **The 4:20:51 runner** (SHE PLANNED 4:30. / SHE RAN 4:20:51): only with
  her OK, name hidden.
- **Team sport:** the match trial's 24h read (242 views, 26.2% skip at 2h);
  if under 2K, rerun as one sport (Sunday league soccer, 90-minute clock).
  In or out is C8.
- **Weekly winner repost** as a trial (next: how hard at every 10K, cramp,
  what marathon time you're in shape for).
- Sign-ups per day since 1 Nov (Klaviyo counts only, P154).

**Base rates for forecasts (P171):** IG trial reels since 2 Nov: the wall
repost 3,537 views, 33.3% skip (about a day); the long run 290, 55.5% (10h);
the match 242, 26.2% (2h); 16 results 459, 44.4% (1h). November profile
reels: 2K to 6K at 5h (11 in a row). The calendar sets the ceiling until the
spring blocks start (late Dec, Jan).

**Rules added this month that live in the gate now:** P174 (trial first),
P175 (novelty), P176 to P189 (the gap, visceral, two of five, the
4-week deadline, "in what?", evergreen stake, gate table, premises, CCN,
exact numbers, the stack built new, the denominator, layers, first 3
seconds).

**Tools:** `motion/scoreboard/` (16 / 10 / 2 frames), `motion/plan-frames/`
(per-goal pace frames), `motion/nyc-maps/tools/` (course breakdowns),
`gate/shoot_frame.js` (frame one at phone size).

# 17 Dec + 20 Dec campaigns, Founding Insider tags, welcome flow v2 templates

Built 16 Dec 2026 from Luke's 4-task brief (copy is Luke's, word for word). Everything is a draft or a saved template. Nothing is scheduled or live.

## Task 1: tags and segments

- 18 existing subscribed profiles on Email List updated with Founding_Insider, Tasting_Panel, Calendar_2027, Pain_Window, Current_Fuel and Race_Notes. No profiles were created and no one was subscribed.
- Segment `UYn29b` "ERN - Founding Insiders" (Founding_Insider = true): **18**.
- Segment `SDT8vY` "ERN - Batch 5 Tasting Panel" (Tasting_Panel = true): **16** (izzy and sgilgunn are false).

## Task 2: Thursday 17 Dec

- Campaign `01MA044DS5H1B4PGW8WGF4MKM5`, message `01MA044DWS65NENKZFXCQV30XD`, source template `RXy5C9`. Klaviyo copies the template into each variation: A uses `Y2t2X6`, B uses `S2ajP2`. Edit those, not the source, to change what sends.
- Audience: Email List (575) minus Founding Insiders (18) and VnJGXX (5). The estimate is **547 recipients**, which is 28 below the list count. That gap is the two exclusions plus unsubscribed or suppressed profiles still on the list.
- A/B test: 50/50 (winner_percentage 0). Variation A: "why half a bagel sits like a brick at 7pm". Variation B: "9 tasting packs left (and the 5pm peanut butter trap)". Both share one preview text.
- Send time Thu 17 Dec 20:45 Dublin (20:45 UTC). Smart Sending is off, opens are tracked, clicks are not, no UTM. From and reply-to are Luke's address, with the sender name "Luke and Jamie".

## Task 3: Sunday 20 Dec

- Campaign `01MA044FE1ZG7NA8NZ1N6T6842`, message `01MA044FFXBJX7DNKVVSBC7VGH`, source template `YhLy7r`; the variation's own copy is `XiNHZ5`.
- Audience: Founding Insiders, an estimated **18**. Send time Sun 20 Dec 19:30 Dublin. Smart Sending is off, opens are tracked, clicks are not.

## Task 4: welcome flow v2 (templates only; flow XASr57 untouched)

| Step | Template | Intended subject | Intended preview |
|---|---|---|---|
| Email 2 (Day 2) | `XEKvuN` | Day jobs in tax (and 4 binned batches) (was "10 years of tax returns", which no longer matches the body) | Who's actually behind Engine Room, and why 5pm protein bars wreck 7pm runs. |
| Email 3 (Day 4) | `X3JsSb` | Where the 32K wall actually gets built | Two mistakes in the first 30 minutes that ruin the last 10K. |
| Email 4 (Day 7) | `WqHqfy` | quick 10-second check-in (3 letters) | Reply with 3 letters and I'll send back a shop-food tweak for your worst fuel window. |

Klaviyo templates do not store a subject or preview, so set both when you swap each template into its flow step.

## HTML rules (all 5 templates)

- `<title></title>` is empty.
- Paragraphs are separated by `<br><br>`, with `<br>` inside a block. There are no `<p>` margins.
- White background, dark left-aligned 16px Arial text, no masthead, no buttons. The footer is grey 13px text in its own table row.
- Every template has a plain-text part.

Sources: the `.txt` and `.html` files next to this note, plus `flows/welcome-v2/`.

## Problems to fix before sending (mentor notes)

1. **The gel timing contradicts the brand numbers.** Both the 17 Dec email and welcome Email 3 say to "save gels for the second half", with only a square or jelly babies before the start and at 30 minutes. The brand rule, repeated in every video and email since October, is a first gel at 20 minutes, then a gel every 20 to 30 minutes (about 60 g an hour). One square at 30 minutes is about 20 g in the first 90 minutes, which leaves a large carb gap in the first half. That gap is the cause of the 28K wall the email is trying to fix. Email 3 sits in an evergreen flow, so the contradiction would reach every new subscriber. The fix is to keep the real-food idea but put it on the brand clock. For example: "Take something light at 20 minutes (half a Rice Krispies Square or 3 Jelly Babies) and a gel or the same again every 20 to 30 minutes after that."
2. **The pack count is wrong.** Tasting_Panel is true for 16 profiles, so 16 packs are claimed and 9 remain, not 17 and 8. The 17 only works if graham, who is not in Klaviyo, holds a pack. If so, say "17 claimed", but the 8 left has to match your own sheet.
3. **"11 out of 17" for the 28K gel window.** The tags show 10 of the 17 survey respondents chose 2A, including graham. Change it to 10 or check your sheet.
4. **Em dashes and one mocking line.** There are em dashes throughout, plus "jobless 22-year-old influencer" in Email 2. Both break the humaniser and no-mockery rules. The influencer line is the bigger risk, because it sneers at someone to make you look good.
5. **New claims to confirm.** These are "food scientists in Galway", "four food scientists", "10 years filing tax returns" for both of you, and "GPS reads ~1% long".
6. **Sunday's audience misses Thursday's replies.** People who reply to Thursday's email won't receive Sunday's "you're locked in" note unless you set Founding_Insider = true on them before 19:30 Sunday. Tell me the emails and I'll tag them.
7. **Email 4 promises tagging.** It says "We'll tag you as a Founding Insider". Someone has to tag every reply by hand each week, or the promise breaks (P259).
8. **Tasting packs and shipping.** Food registration, allergen labelling and UK customs are still open (P259). Don't ask for shipping addresses on Sunday until these are settled.

## Fix pass, 16 Dec (Luke approved fixes 1 to 4)

All applied in Klaviyo and in the files here. Both campaigns are still **draft** (checked after the edits). Flow XASr57 is untouched.

- **Gel timing (1):** both the 17 Dec email and Email 3 now say: "take something light at 20 minutes (half a Rice Krispies Square or 3 Jelly Babies), then a gel or the same again every 20 to 30 minutes. That keeps you at about 60g of carbs an hour." The line "save gels for the second half" is gone.
- **28K count (2):** now "10 out of 17".
- **Pack count (3):** 16 claimed and 9 left, to match the 16 profiles tagged Tasting_Panel. If graham is confirmed as the 17th, change it to 17 claimed and 8 left in `Y2t2X6`, `S2ajP2` and the B subject.
- **Em dashes and mockery (4):** no em dashes remain in the copy or previews. Email 2's influencer line is now: "two working athletes with day jobs, fitting training around work like you."
- **Thursday:** the B subject is now "9 tasting packs left (and the 5pm peanut butter trap)". The preview for A and B is "Two shop-food fixes from this week's replies, plus the last 9 Batch #5 packs." The campaign is renamed "...Last 9 Tasting Packs (Plain Text)".
- **Sunday:** the preview is now "Tasting list locked. Here's what Food Scientist #5 is running next."
- Templates updated: `RXy5C9`, `Y2t2X6`, `S2ajP2` (17 Dec); `YhLy7r`, `XiNHZ5` (20 Dec); `XEKvuN`, `X3JsSb`, `WqHqfy` (welcome v2). Every one has an empty title and uses `<br><br>` between paragraphs.

Points 5 to 8 above are still open. A new one: Email 4 says "4 quick letters" but asks 3 questions.

## Final cleanup, 16 Dec evening (Luke)

The pack count stays at 16 claimed and 9 left. Graham has not opted in, so 16 matches segment SDT8vY.

Updated in both the campaign copies (`Y2t2X6`, `S2ajP2`, `XiNHZ5`) and the master templates (`RXy5C9`, `YhLy7r`), plus the welcome templates `XEKvuN`, `X3JsSb` and `WqHqfy`:
- **Thursday:** now reads "Jamie and I binned four batches and are now finalising Batch #5 with our food technologist in Galway." The "four food scientists" and "Food Scientist #5" lines are gone.
- **Sunday:**
  - "the final Batch #5 texture trial in Galway".
  - The shipping line now reads "Once our Galway lab trial and food-safety paperwork are signed off, I'll email you directly to sort delivery for your pack along with a 3-question brutal-honesty scorecard."
  - The preview is now "Tasting list locked. Here's where Batch #5 is at in Galway."
- **Email 2:**
  - "Jamie and I both work full-time in tax here in Ireland." This drops the 10-year claim.
  - "a food lab in Galway".
  - "we binned four batches and are finalising Batch #5 in Galway".
- **Email 3:** now reads "GPS watch, which often reads a little long in big city races."
- **Email 4:** now "3 quick letters", and the template is renamed "3-Letter Fuel Fix". The intended subject is "quick 10-second check-in (3 letters)" and the preview is "Reply with 3 letters and I'll send back a shop-food tweak for your worst fuel window."

Points 1 to 5 and 8 above are closed. Still open: tagging Thursday's repliers before Sunday 19:30 (6), and Email 4's manual tagging promise (7).

# Klaviyo audit export: Engine Room Nutrition

Pulled from the Klaviyo API on 9 December 2026. Rates are as Klaviyo reports them: open rate = unique opens / delivered, click rate = unique clicks / delivered, unsubscribe rate = unsubscribes / delivered. Apple Mail Privacy Protection inflates opens. Replies to the reply buttons are not counted as clicks.

---

## 1. List and growth overview (last 90 days)

### Lists and segments (current counts)

| Name | Type | Profiles | Notes |
|---|---|---|---|
| Email List | List | 575 | Main list. Single opt-in. Created 1 Jun 2025. Triggers the Email Welcome Series. |
| SMS List | List | 0 | Unused |
| Preview List | List | 1 | Internal test list |
| ERN - Opened Email 1 (Where your marathon starts) | Segment | 278 | Opened the 18 Nov campaign |
| ERN - Joined in last 14 days (in welcome flow) | Segment | 8 | Rolling 14-day joiners, used as a campaign exclusion |

**Total active profiles:** the API doesn't return an account-wide "active profiles" figure. Email List = 575 is the closest number. ⚠️ Screenshot the account total from Klaviyo > Audience > Profiles if you need it.

### Weekly sign-ups ("Subscribed to List" events, weeks starting Monday, Europe/Dublin)

| Week starting | Sign-ups |
|---|---|
| 7 Sep 2026 (from 10 Sep) | 4 |
| 14 Sep | 4 |
| 21 Sep | 11 |
| 28 Sep | 16 |
| 5 Oct | 16 |
| 12 Oct | 210 |
| 19 Oct | 152 |
| 26 Oct | 48 |
| 2 Nov | 22 |
| 9 Nov | 19 |
| 16 Nov | 9 |
| 23 Nov | 4 |
| 30 Nov | 3 |
| 7 Dec (to 9 Dec) | 1 |
| **Total, 10 Sep to 9 Dec** | **519** |

**Velocity:**
- Average 37 a week over 90 days.
- Peak 210 in the week of 12 October.
- Last 4 weeks: 17 in total, about 4 a week.

---

## 2. Sign-up forms

| Form | Status | Type | Views (90d) | Unique views | Submits (90d) | Submit rate |
|---|---|---|---|---|---|---|
| SIGN UP ERN FINAL | Live | Embed | 8 | 5 | 0 | 0.0% |
| Collect name and email | Draft | Not returned | Not returned | Not returned | Not returned | Not returned |
| Grow your email and SMS list | Draft | Not returned | Not returned | Not returned | Not returned | Not returned |
| WhatsApp Multi-step | Draft | Not returned | Not returned | Not returned | Not returned | Not returned |
| Landing Page - ERN | Draft | Not returned | Not returned | Not returned | Not returned | Not returned |

**Copy on the live form (SIGN UP ERN FINAL, version 29186953, embed, adds to Email List):**
- Step 1 headline: "Sign up for our newsletter"
- Email field placeholder: "Enter your email"
- Button: "Sign me up" (source tag: SIGN UP ERN FINAL)
- Step 2 (success): "You’re in ✓" / "Check your email for a confirmation message."

⚠️ **Flags:**
- The draft forms' copy wasn't pulled. Screenshot them if they matter.
- The live form has 0 submits in 90 days, so the 519 sign-ups came from somewhere else: the site's plan builder or another Klaviyo-connected source. Screenshot Klaviyo > Sign-up forms, and the sign-up source breakdown on Email List, to confirm where.
- The success message says "Check your email for a confirmation message", but the list is single opt-in, so no confirmation email is sent.

---

## 3. Flows

### Email Welcome Series (live)
- **Trigger:** Added to List (Email List)
- **Flow totals, last 90 days:**
  - 711 recipients, 707 delivered
  - Open rate 71.2%
  - Click rate 18.8%
  - Unsubscribe rate 0.71% (5 unsubscribes)
- No other live flows.

**Order and delays:** Email 1 (A/B test, completed; winning variation live) → wait 2 days → Email 2 → wait 2 days → Email 3 → wait 3 days → Email 4 → "Copy of Marathon Splits" (draft, not sending) → wait 1 day → end.

| # | Email (Klaviyo name) | Delay before it | Sender | Subject | Preview text | Delivered | Open rate | Click rate | Unsub rate |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Email 1 - Guide Delivery | Immediately on sign-up | Luke | Your marathon, sorted | A free, personalised plan designed for you | 495 | 65.7% | 25.9% | 0.40% (2) |
| 2 | Email 2 - Your Block Start | 2 days | Luke and Jamie (CC Jamie) | London 2027? Start training 4 Jan | Manchester 28 Dec. Belfast and Limerick 11 Jan. Cork 15 Feb. Find yours inside. | 73 | 86.3% | 5.5% | 1.37% (1) |
| 3 | The K that decides it | 2 days | Luke and Jamie (CC Jamie) | Sub-4? First 10K at 5:45 to 5:50 | 3:45 is 5:25 to 5:30 a K. Every goal from 3:30 to 4:30 inside, in km and miles. | 72 | 79.2% | 0.0% | 2.78% (2) |
| 4 | Marathon Splits | 3 days | Luke and Jamie (CC Jamie) | Your marathon splits, for 1 reply | Fire over your race, date and goal time. I’ll send back your pace, 10K clock times and gel times. | 67 | 86.6% | 1.5% | 0.00% (0) |
| – | Copy of Marathon Splits | – | Luke and Jamie | Your marathon splits, for 1 reply | (same) | Draft | – | – | – |

⚠️ **Flags:**
- The A/B test on Email 1 is finished, but the API didn't return the losing variation's subject line. Screenshot it if you need it.
- The preview text Klaviyo shows for Email 4 ("Fire over your race...") differs from the hidden preheader inside the HTML ("Send your race, date and goal time..."). Inboxes show the Klaviyo one.

#### Email 1 - Guide Delivery: plain-text body
```text
ENGINE ROOM NUTRITION | Free race plan
YOUR MARATHON, SORTED
FOUR RULES AND ONE PLAN
The four rules from our videos, a full plan built from them, and where to get yours for your own goal time.
Start | 10K | 20K | 30K | Finish
Luke at The Engine Room · 3 min read

Hi {{ first_name|default:'there' }},
Thanks for signing up. Most of what we cover in our videos comes down to two questions: how fast to go in a marathon, and when to eat.
Below are four rules from those videos that work for most runners. Under them is a full plan built from those rules for someone aiming to finish under four hours. For your own race, our site builds the same plan for your goal time in 30 seconds.
All it needs is your race and your goal time.
[Button: Get my free plan → https://engineroomnutrition.com/?utm_source=klaviyo&utm_medium=email&utm_campaign=welcome#get-plan]
Already made yours on the site? Screenshot it and you're set. No goal yet? Reply with your last half marathon time and I'll help you pick one.

FROM OUR MARATHON VIDEOS
FOUR RULES FOR YOUR MARATHON
1. START SLOWER THAN YOUR GOAL PACE
Run the first 10K 5 to 10 seconds per K slower than the pace your goal time needs. You'll be up to a minute behind at halfway, and that's exactly how it should feel.
2. 60G OF CARBS AN HOUR, FROM MINUTE 20
Take your first gel at minute 20, before you feel you need it. With 30g gels, take one every 30 minutes after that (every 40 with 40g gels, every 20 with 20 to 25g gels), each with 3 or 4 sips of water. Use gels you've already used on your long runs. If you have a fuelling routine that works in training, keep it on race day.
3. CHECK YOUR EFFORT WITH TEN WORDS
Say "I am running a marathon today and I feel good" out loud. At 10K you should get all ten words out in one breath. At 20K you still get ten words, but you sound breathy. At 30K you manage about five, and at 40K two or three.
4. WHEN IT HURTS, SHORTEN YOUR STEPS
Take shorter, quicker steps. Then run one K at a time, or one lamppost at a time.

THE FOUR RULES AS ONE PLAN | SAMPLE
GOAL: UNDER FOUR HOURS
For a runner aiming to finish under four hours. Three numbers at every 10K sign: the pace to hold on your watch for the 10K before it, your race clock as you pass it, and how many words you can say in one breath.
Sign | Pace /K | Race clock | Talk test
10K | 5:42 | 57:30 | 10 words, 1 breath
20K | 5:35 | 1:54 | 10 words, breathy
30K | 5:35 | 2:50 | About 5 words
40K | 5:35 | 3:47 | 2 or 3 words
Finish | 5:25 | 3:59 | 1 or 2 words
FUEL A 30g gel at minute 20, then every 30 minutes, each with 3 or 4 sips of water. None in the last 20 minutes. Carry 8, one of them a spare.
The pace is what your watch should show. The first 10K is a few seconds a K slower than the rest, so you're a little behind at halfway on purpose. The finish pace is for the last 2K. Watches read about 1% long in a race, so if your watch and the sign disagree, trust the sign.

YOUR OWN PLAN
GET YOURS IN 30 SECONDS
The plan above is for under four hours. Our site builds the same thing for your goal time:
1. Drag the clock to your goal time
2. Pick your race
3. Your plan shows on screen
Your watch pace in km and miles, your race clock at every 10K sign, and when to take each gel.
[Button: Get my free plan → same link]
No goal yet? Reply with your last half marathon time, or your longest run and how long it took, and I'll help you pick one.

RACE IN THE NEXT SEVEN DAYS?
Don't wait on an email. Your plan takes 30 seconds on our site. Got a question about it after? Put RACE WEEK at the top of a reply and I'll answer yours first.
[Button: Get my free plan → same link]
Works on your phone. Your plan shows on screen, ready to save.

Good luck with the training.
Luke
Engine Room Nutrition

P.S. Jamie and I are building a carb bar for marathon runners: 30g of carbs in a rice crisp square, for race morning. It's not out yet. Want to hear first? Join the waitlist (https://engineroomnutrition.com/pages/the-bar).
P.P.S. You also get our Ultimate Endurance Guide, free. Download it here (https://cdn.shopify.com/s/files/1/0935/2636/0394/files/The_Ultimate_Endurance_Guide.pdf?v=1776690435).

You're getting this because you signed up at engineroomnutrition.com.
{{ organization.name }}
Unsubscribe · View in browser · engineroomnutrition.com
```
Hidden preheader in the HTML: "The four rules our pace plans are built on, plus a full example for race day."

#### Email 2 - Your Block Start: plain-text body
```text
ENGINE ROOM NUTRITION | Spring marathons
YOUR BLOCK STARTS SOONER
THE RACE STARTS BEFORE THE GUN
Find your spring race below and the Monday your 16-week training block starts.
Luke at The Engine Room · 2 min read

Hi {{ first_name|default:'there' }},
If you're running a spring marathon, your training starts about four months before the gun. For London in April, that's the first week of January.
Reply with your race and goal time, and I'll send you back your plan: the pace you're training for, from week one.
[Button: Reply with my race → opens a reply email, subject "My marathon"]
Or just press reply. It comes straight to me.

SPRING 2027
WHEN YOUR BLOCK STARTS
Each block is 16 weeks, starting on a Monday and ending on race day.
Race | Race day | Block starts
Manchester | Sun 18 Apr | Mon 28 Dec
London | 24 or 25 Apr | Mon 4 Jan
Belfast | Sun 2 May | Mon 11 Jan
Limerick | Sun 2 May | Mon 11 Jan
Edinburgh | Sun 30 May | Mon 8 Feb
Cork | Sun 6 Jun | Mon 15 Feb
London runs over two days in 2027: Saturday 24 and Sunday 25 April. Your race not here? Count back 16 weeks from race day to the Monday.
Want your plan on screen now? Build it here (https://engineroomnutrition.com/#get-plan).

WHAT'S YOUR RACE?
Reply with the race, the date and your goal time. One line is plenty, like "Manchester, 18 April, 3:45".
[Button: Reply with my race → opens a reply email]
I read every reply myself.

Pick your Monday and put it in the calendar.
Luke
Engine Room Nutrition

P.S. The bar Jamie and I are making is for the 30 minutes before your spring race. Join the list (https://engineroomnutrition.com/pages/the-bar#join) and you'll hear first.

You are getting this because you signed up at engineroomnutrition.com.
{{ organization.name }}
Unsubscribe · View in browser · engineroomnutrition.com
```

#### Email 3 - The K that decides it: plain-text body
```text
ENGINE ROOM NUTRITION | First 10K
THE K THAT DECIDES IT
WHERE THE WALL REALLY STARTS
Your first 10K pace for every goal from 3:30 to 4:30, in km and miles.
Start | 10K | 20K | 30K | Finish
Luke at The Engine Room · 2 min read

Hi {{ first_name|default:'there' }},
The wall you hit at 32K gets built in the first 10K. You feel great, the crowd's loud, and you run 10 or 15 seconds a K too fast. You pay for it two hours later.
So run the first 10K 5 to 10 seconds a K slower than your goal pace. You'll be up to a minute behind at halfway, and that's your race going to plan.
[Button: Reply with my goal time → opens a reply email, subject "My first 10K"]
Tell me your race and goal and I'll send your exact numbers. Or just press reply.

FIND YOUR GOAL
YOUR FIRST 10K PACE
Trust the race clock at the 10K sign over your watch, which reads about 1% long in a race.
Goal | Per km | Per mile | 10K sign
3:30 | 5:05-5:10 | 8:10-8:20 | 50:50-51:40
3:45 | 5:25-5:30 | 8:45-8:50 | 54:10-55:00
4:00 | 5:45-5:50 | 9:15-9:25 | 57:30-58:20
4:15 | 6:05-6:10 | 9:45-9:55 | 60:50-61:40
4:30 | 6:30-6:35 | 10:30-10:35 | 65:00-65:50
Between two goals? Use the slower one.

HOW TO HOLD IT
THREE CHECKS IN THE FIRST 10K
1. TEN WORDS, ONE BREATH
Say "I am running a marathon today and I feel good". At 10K you should get all ten words out in one breath.
2. THE SIGN, NOT THE WATCH
Check the race clock as you pass the 10K sign. Within the range above means you're on plan.
3. FIRST GEL AT 20 MINUTES
Before you feel you need it, with 3 or 4 sips of water just before a station.

WANT YOUR EXACT NUMBERS?
Reply with your race and goal time and I'll send your plan: every 10K sign and your gel times.
[Button: Reply with my goal time → opens a reply email]
Or build it yourself here (https://engineroomnutrition.com/#get-plan).

Hold back for 10K and you'll still have it at 32K.
Luke
Engine Room Nutrition

P.S. Jamie and I are making a 30g carb bar for the 30 minutes before the gun. It isn't out yet. Join the list (https://engineroomnutrition.com/pages/the-bar#join) to hear when it is.

You are getting this because you signed up at engineroomnutrition.com.
{{ organization.name }}
Unsubscribe · View in browser · engineroomnutrition.com
```

#### Email 4 - Marathon Splits: plain-text body
```text
ENGINE ROOM NUTRITION | One question
WHAT'S YOUR NEXT MARATHON?
REPLY IN ONE LINE
Race, date and goal time. That's all I need to send you your plan.
Luke at The Engine Room · 1 min read

Hi {{ first_name|default:'there' }},
Hit reply with the race, the date and the time you're after. One line is plenty, like "Manchester, 18 April, 3:45". I read every reply myself, and I'll send you back your plan.
[Button: Reply with my race → opens a reply email, subject "My marathon"]
Or just press reply in your email app.

WHAT YOU GET BACK
HERE'S WHAT A 3:45 RUNNER GETS
1. YOUR FIRST 10K PACE
In km and miles, 5 to 10 seconds a K slower than goal pace. For a 3:45 goal that's 5:25 to 5:30 a K, or 8:45 to 8:50 a mile.
2. THE CLOCK AT EVERY 10K SIGN
For 3:45, the clock at the 10K sign should read 54:10 to 55:00. Your watch reads about 1% long in a race, so trust the signs.
3. WHEN TO TAKE EACH GEL
About 60g of carbs an hour: first gel at 20 minutes, then a 30g gel every 30 minutes, each with 3 or 4 sips of water just before a station.

One line is plenty.
Luke
Engine Room Nutrition

P.S. We're building a 30g carb bar for the half hour before the start. Get on the list (https://engineroomnutrition.com/pages/the-bar#join).

You are getting this because you signed up at engineroomnutrition.com.
{{ organization.name }}
Unsubscribe · View in browser · engineroomnutrition.com
```

---

## 4. Recent campaigns (last 15 sent)

All went to Email List unless noted. Sent from Luke unless noted. A/B campaigns are shown by variation where Klaviyo split the stats.

| # | Send date (UTC) | Campaign (Klaviyo name) | Audience | Variation / sender | Subject | Preview text | Delivered | Open rate | Click rate | Unsub rate |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 Dec 2026, 12:44 | ERN 3 Dec - Confessions (A/B plain vs branded) | Email List | PLAIN | Stopped your watch at a red light? | Eight things runners do and never admit. Send me your letters and I'll send back your race-day gel clock. | 285 | 67.4% | 0.0% | 1.40% (4) |
| 1 | 3 Dec 2026, 12:44 | (same) | Email List | BRANDED | Stopped your watch at a red light? | (same) | 287 | 57.1% | 0.0% | 1.39% (4) |
| 2 | 1 Dec 2026, 17:21 | ERN 2 Dec - Where will I finish? (Dead Legs) | Email List | – | Where will I finish? Jamie says 8th | 62K over the Wicklow mountains at night, and I'm not fit enough yet. Reply with one number. | 577 | 47.3% | 0.17% | 0.87% (5) |
| 3 | 25 Nov 2026, 08:00 | ERN 25 Nov - The 2:06 long run, at your pace | Email List minus "Joined in last 14 days" | – | The 2:06 long run, at your pace | The New York winner's long run in 40 minutes. Sub-4 paces: 6:41, 5:59, 5:41, 5:25. Plus one question. | 551 | 61.0% | 0.0% | 1.09% (6) |
| 4 | 18 Nov 2026, 08:00 | ERN 18 Nov - Email 1 - Where your marathon starts | Email List minus "Joined in last 14 days" | – | Where your marathon actually starts | London's starts Monday 4 January, in the dark. Find your Monday, then reply by 13 December for your plan. | 542 | 51.3% | 0.74% | 0.92% (5) |
| 5 | 3 Nov 2026, 12:30 | Campaign Oct 24, 2026, 11:16 AM (clone) | Email List | A, Luke and Jamie | Your spring marathon splits | 3:30 to 4:30, in km and miles. Reply with your race and I’ll send your exact ones. | 280 | 77.9% | 1.43% | 1.43% (4) |
| 5 | 3 Nov 2026, 12:30 | (same) | Email List | B, Luke | Sub-4 in spring? Your splits inside | (same) | 273 | 68.5% | 1.47% | 1.83% (5), 1 spam complaint |
| 6 | 24 Oct 2026, 11:16 | Campaign Oct 24, 2026, 11:16 AM | Email List | – | Your splits for tomorrow’s marathon | Find your goal time: the pace to run and the time to see at halfway and 30K. Plus tonight’s dinner. | 484 | 76.2% | 0.41% | 1.65% (8) |
| 7 | 22 Oct 2026, 08:28 | 3 Days before Marathon | Email List | – | What to do each day before your marathon | Thursday to race morning, one job for each day. Racing Sunday? Reply by Friday evening for your own plan. | 465 | 71.0% | 0.22% | 0.43% (2) |
| 8 | 16 Oct 2026, 19:19 | Campaign Oct 16, 2026, 5:03 PM | Email List | A | your free marathon pace plan | Reply with your race and goal time, and I will send back your pace and fuel for every 10K. | 125 | 28.0% | 0.0% | 0.00% (0) |
| 8 | 16 Oct 2026, 19:19 | (same) | Email List | B | {{ first_name }}, get your personalized pace plan now! | (same) | 132 | 25.0% | 0.0% | 0.76% (1) |
| 9 | 10 Aug 2026, 12:09 | Campaign Jul 22, 2026, 6:53 AM (clone) (clone) | Email List | A/B, sender ERN | A: 111 extra minutes. 0.7 seconds faster / B: You slept five hours to look "busy" | A: Stanford tested it on 11 athletes / B: Your run after work feels the effects | 118 | 60.2% | 0.0% | 0.00% (0) |
| 10 | 10 Aug 2026, 11:30 | Campaign Jul 22, 2026, 6:53 AM (clone) | Email List | A/B, sender ERN | A: 111 extra minutes. 0.7 seconds faster / B: You slept five hours to look "busy" | A: Stanford tested it on 11 athletes / B: Your run after work feels the effects | ⚠️ not returned | ⚠️ | ⚠️ | ⚠️ |
| 11 | 22 Jul 2026, 11:30 | Campaign Jul 22, 2026, 6:53 AM | Email List | A/B, sender ERN | A: 111 extra minutes. 0.7 seconds faster / B: You slept five hours to look "busy" | A: Stanford tested it on 11 athletes / B: Your late evening run collects on it | ⚠️ not returned | ⚠️ | ⚠️ | ⚠️ |
| 12 | 10 Jun 2026, 13:00 | I think training just got me promoted | Email List | A/B, sender ERN | A: I think endurance training just got me promoted / B: how endurance training can get you promoted | A: 100K to Director. / B: races on your cv | 110 | 50.0% | 0.0% | 0.91% (1) |
| 13 | 21 May 2026, 13:00 | Campaign May 20, 2026, 8:22 PM | Email List | A/B, sender ERN | A: you "don't" have time to train / B: apparently you're too busy to train | A: the person getting promoted does / B: the person ahead of you does | 104 | 52.9% | 0.0% | 0.00% (0) |
| 14 | 15 May 2026, 12:00 | Campaign May 14, 2026, 6:01 PM | Email List | A/B, sender ERN | A: how endurance training makes you more money / B: ultras as part of the training contract | A: tax deadlines are tough / B: how training can get you a promotion | 103 | 58.3% | 0.0% | 0.97% (1) |
| 15 | 6 May 2026, 13:00 | Campaign May 5, 2026, 5:48 PM | Email List | A/B, sender Jamie @ The Engine Room | A: why your hard work weeks wreck your sessions / B: interval 4 felt nothing like interval 1 | A: it's not your fitness. it's what you did at 9am. / B: one thing changed in the 20 mins before i started. | 97 | 51.5% | 0.0% | 0.00% (0) |

⚠️ **Flags:**
- Klaviyo's report didn't return stats for campaigns 10 and 11. Screenshot them from Klaviyo > Campaigns.
- For campaigns 9 and 12 to 15, the stats come back as one row per campaign, not split by A/B variation.

### Full plain-text body: the 3 most recent campaigns
Taken from the exact HTML uploaded to Klaviyo (repo files `2026-12-03-confessions-plain.html` / `-themed.html`, `2026-12-02-guess-my-finish.html`, `2026-11-25-long-run-campaign.html`).

#### 1a. 3 Dec: "Stopped your watch at a red light?" (PLAIN variation)
```text
Hi {{ first_name|default:'there' }},
I'll go first. I once ran a 100K ultra with a school bag on my back.
Your turn. Which of these have you done? Be honest. Nobody sees your answer but me.
A. Stopped your watch at a red light so the pace looked better
B. Ran an extra lap of the estate to finish on a round number
C. Sped up when you ran past a café or someone you know
D. Walked, then started running again when a car came round the corner
E. Didn't upload a run because the pace was too slow
F. Told everyone your goal time, then quietly changed it
G. Went off too fast because someone in nicer kit passed you
H. Bought the kit before you could run the distance
Hit reply with your letters and your goal time, and I'll send you back your race-day gel clock: the minute for every gel, from the start line to the finish. "A, C and E, 4:15" is a perfect reply.
Here's why I'm asking. C, D and E all come from the same place: not wanting to look slow. The most-discussed post on Reddit's biggest running forum this year was about exactly that, and it's why so many easy runs end up too fast.
An easy run is meant to look slow. If you can say "I am running a marathon today and I feel good" in one breath, you're at the right pace, café or no café.
Luke
P.S. Got a worse one? Send me the story. The best one gets read out on Dead Legs, our podcast, with no names, and wins a 20-minute call with Jamie and me to plan your next race.
You are getting this because you signed up at engineroomnutrition.com.
{{ organization.name }}
Unsubscribe
```

#### 1b. 3 Dec: "Stopped your watch at a red light?" (BRANDED variation)
```text
ENGINE ROOM NUTRITION
Be honest
Which of these have you done?
Hi {{ first_name|default:'there' }},
I'll go first. I once ran a 100K ultra with a school bag on my back.
Your turn. Which of these have you done? Be honest. Nobody sees your answer but me.
A
Stopped your watch at a red light so the pace looked better
B
Ran an extra lap of the estate to finish on a round number
C
Sped up when you ran past a café or someone you know
D
Walked, then started running again when a car came round the corner
E
Didn't upload a run because the pace was too slow
F
Told everyone your goal time, then quietly changed it
G
Went off too fast because someone in nicer kit passed you
H
Bought the kit before you could run the distance
Hit reply with your letters and your goal time, and I'll send you back your race-day gel clock: the minute for every gel, from the start line to the finish. "A, C and E, 4:15" is a perfect reply.
[Button: Reply with my letters → opens a reply email]
Here's why I'm asking. C, D and E all come from the same place: not wanting to look slow. The most-discussed post on Reddit's biggest running forum this year was about exactly that, and it's why so many easy runs end up too fast.
An easy run is meant to look slow. If you can say "I am running a marathon today and I feel good" in one breath, you're at the right pace, café or no café.
Luke
P.S. Got a worse one? Send me the story. The best one gets read out on Dead Legs, our podcast, with no names, and wins a 20-minute call with Jamie and me to plan your next race.
You are getting this because you signed up at engineroomnutrition.com.
{{ organization.name }}
Unsubscribe
```

#### 2. 1 Dec: "Where will I finish? Jamie says 8th"
```text
ENGINE ROOM NUTRITION
Dead Legs
Higher or
lower than 8th?
Guess where I finish
Hi {{ first_name|default:'there' }},
I've made a bet I might lose. On Friday 15 January I'm running the Art O'Neill, 62K from Dublin Castle over the Wicklow mountains to Glenmalure, through the night. I've bet I'll finish top 10 in my class.
Six weeks out, I'm not fit enough yet. Jamie reckons I'll finish 8th. He said it on our new podcast, so he can't take it back.
Where do you think I'll finish in my class? Hit reply and send me a number.
[Button: Reply with a number → opens a reply email]
One line is plenty. "14th, you're dreaming" counts. It comes straight to me, and I read every one.
What you're guessing against
10th in my class last year | 10:35:37
Men who finished in my class | 56
Jamie's guess | 8th
The three closest guesses get a 20-minute call with Jamie and me to plan your spring race, with the paces and fuel for your goal time. We'll read your names out on the result episode on Sunday 17 January.
Guesses close at midnight on Thursday 14 January. If two of you pick the same number, the first reply wins. Jamie or I will write back to every one of you.
For your marathon: eat by the clock
At 3am on the mountain I won't feel hungry, because adrenaline kills your appetite. It's the same at 30K of a marathon. Our rule is about 60g of carbs an hour, starting early, whether you feel like it or not.
Go on. Higher or lower than 8th?
Luke
Engine Room Nutrition
P.S. You can hear Jamie make his call at 22:19 of episode 1 of Dead Legs, "I'm Not Fit Enough for This 62K Night Race", on Spotify (https://open.spotify.com/episode/7y2lsAZZbdVBPVLd3cHqXj) or YouTube (https://www.youtube.com/@LukeMorrison-ERN).
ENGINE ROOM NUTRITION
You are getting this because you signed up at engineroomnutrition.com.
{{ organization.name }}
Unsubscribe
·
View in browser
```

#### 3. 25 Nov: "The 2:06 long run, at your pace"
```text
ENGINE ROOM NUTRITION
The 4 x 10
The 2:06
long run
At your pace, in 40 minutes
The long run behind this year's New York Marathon win, scaled to your goal time, and one question about what you eat before yours.
ER
Luke at The Engine Room
2 min read
Hi {{ first_name|default:'there' }},
A lot of Sunday long runs end the same way. The first hour's fine, the last few K turn into a shuffle home, and you put it down to fitness.
Andreas Almgren's went the other way. He won the New York Marathon on 1 November in 2:06, on his debut. One of his long runs was 40K in four 10K blocks, each faster than the last, and the final block was quicker than the pace he won at.
You can keep his shape at your own speed, and it fits into 40 minutes: four blocks of 10 minutes, easy, steady, race pace, then a bit faster. Your four paces are below.
Then tell me one thing: what did you eat in the two hours before your last long run?
[Button: Tell Luke what I ate → opens a reply email]
Or just hit Reply. A photo or one line is plenty, and it comes straight to me.
Screenshot this
Your 4 x 10
10 minutes at each pace, straight through, no stops. Pace a K, with miles underneath.
Goal | Easy | Steady | Race | Faster
3:30 | 5:51
9:25
5:14
8:26
4:59
8:01
4:44
7:38
3:45 | 6:16
10:06
5:37
9:02
5:20
8:35
5:05
8:10
4:00 | 6:41
10:46
5:59
9:38
5:41
9:09
5:25
8:43
4:15 | 7:07
11:27
6:22
10:14
6:03
9:44
5:45
9:16
4:30 | 7:32
12:07
6:44
10:50
6:24
10:18
6:06
9:48
Going for 3:00? 5:01, 4:29, 4:16, 4:04. These are his blocks scaled to your race pace, so if the last block feels like too much, hold race pace instead.
From this week to race day
How to build it
1
This week: 4 x 10
Forty minutes. The easy block should let you say a full sentence without gasping. The last block will feel hard on tired legs, and that's the bit a steady long run never gives you.
2
Then 4 x 15, then 4 x 20
When 4 x 10 feels easy, add five minutes to every block and keep the same paces. The 4 x 20 is 80 minutes: a proper long run that finishes faster than race pace.
3
Fuel it from the start
On any run over an hour, take your first gel 20 minutes in and one every 30, each with a few sips of water. Almgren drank carbs from the first minute, because in Maurten's testing it took about an hour before his drink was really counting.
What did you eat before your last long run?
Toast at seven, a banana in the car, a coffee and nothing else: send me whatever it really was, as a photo or one line. There's no wrong answer, and I'll reply to every one with the one thing I'd change for your goal time.
I'm also ringing 10 of you before Christmas, 15 minutes each, to sort your long-run fuel together. Want one? Put CALL in your reply.
[Button: Tell Luke what I ate → opens a reply email]
Know someone chasing their first sub-4? Forward them this.
Try the 4 x 10 this week, and tell me how the last block felt.
Luke
Engine Room Nutrition
P.S. Your answers will help shape the 30g carb bar Jamie and I are making for training days: before a run, during a long easy one, or after. It isn't out yet. Join the list (https://engineroomnutrition.com/pages/the-bar#join) to hear first.
ENGINE ROOM NUTRITION
You are getting this because you signed up at engineroomnutrition.com.
{{ organization.name }}
Unsubscribe
·
View in browser
·
engineroomnutrition.com (https://engineroomnutrition.com/pages/home)
```

---

## Items to screenshot (the API didn't return them)
1. Account-wide active profile count (Audience > Profiles).
2. The 4 draft sign-up forms, and where the 519 sign-ups actually came from (Email List > sign-up sources). The live form shows 0 submits.
3. Email 1 welcome A/B test: the losing variation's subject line and the test results.
4. Stats for the 10 Aug 11:30 and 22 Jul campaigns.

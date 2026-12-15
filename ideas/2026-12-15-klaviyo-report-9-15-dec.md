# ERN Klaviyo report: 9 to 15 December 2026

Pulled 15 Dec 2026 via the Klaviyo API. Times are Europe/Dublin. Subscriber emails are masked (first letter + domain) on purpose: Luke has the full list.

## 1. Latest campaign stats (9 to 15 Dec)

Campaigns sent or created since 9 Dec: **one**. No other drafts exist.

| Field | Value |
|---|---|
| Campaign | ERN 10 Dec - Batch 5 Survey & Fuel Fix (Plain Text) |
| Campaign ID / message ID | 01M9CSB2YX1N7YAVSG3RTSFGZ8 / 01M9CSB32S267WNZ9G5HT557EW |
| Status | Sent |
| Send time | **Wed 9 Dec 2026, 20:45** (scheduled 9 Dec 14:05; it went a day earlier than the 10 Dec name says) |
| Audience | Email List (Vw9wxY) |
| Excluded | ERN - Joined in last 14 days (in welcome flow) (VnJGXX) |
| Smart Sending | Off |
| Tracking | Opens on, clicks off (so clicks read 0 by design) |
| A/B setting | 50/50, no automatic winner (winner_percentage 0) |
| Template | WaZpsF, **the same template for both variations** |

| Metric | A: "can't face another gel at 28K?" (Luke) | B: "4 binned batches (and 25 free tasting packs)" (Luke and Jamie) | Combined |
|---|---|---|---|
| Recipients | 278 | 280 | 558 |
| Delivered | 278 | 278 | 556 |
| Unique opens | 126 | 144 | 270 |
| Open rate | 45.32% | 51.80% | 48.56% |
| Unique clicks | 0 | 0 | 0 |
| Click rate | 0% (not tracked) | 0% (not tracked) | 0% |
| Unsubscribes | 2 | 0 | 2 |
| Unsubscribe rate | 0.72% | 0% | 0.36% |
| Bounces | 0 (0%) | 2 (0.71%) | 2 (0.36%) |
| Spam complaints | 0 | 0 | 0 |

Replies (from Luke's count, not Klaviyo): 17 survey replies = **3.1 per 100 delivered**. That is the best since the 22 Oct race-week email (about 7) and ten times the 1 Dec send (0.3). Replies can't be split by variation because both used the same reply-to.

Reading the A/B: B opened 6.5 points higher (144 vs 126 of 278). With about 280 per arm that gap is roughly at the edge of noise, and B changed two things (sender name and subject), so it is not proof that either one works. Opens include Apple Mail privacy opens.

### Why Variation A showed "ERN 10 Dec" at the top and lost its paragraph breaks

What the API shows: **A and B sent the identical template (WaZpsF, last edited 9 Dec 06:54, before the send).** Same HTML, same plain-text part. So the difference did not come from Klaviyo. It came from where each copy was opened.

- **"ERN 10 Dec"** is the `<title>` tag inside the template's `<head>` (my mistake: it should have been blank). Gmail and Apple Mail hide it. Some clients and views that throw away the `<head>` but keep its text show it as the first line: some Outlook/Hotmail views, some Android mail apps, a forwarded copy, or a paste into another tool.
- **Collapsed paragraphs**: each paragraph is a `<p>` whose spacing comes from an inline `margin`. The same clients that strip the `<head>` often strip `<p>` margins too, so every paragraph runs together inside the one table cell.
- So the A copy you looked at was almost certainly opened in a different app or inbox (or forwarded or pasted) from the B copy. Every reader with that app saw both versions the same way.

Fix for the next send (no effect on this one):
1. Leave `<title>` empty.
2. Put a blank line (`<br><br>`) between paragraphs, or give each paragraph its own table row. Then the spacing survives clients that strip margins.
3. Send the test to a Gmail, an Outlook/Hotmail and an iPhone inbox before scheduling.

## 2. List growth and sign-up sources (9 to 15 Dec)

| List / segment | Profiles today |
|---|---|
| Email List (Vw9wxY), single opt-in | 574 (575 on 9 Dec) |
| ERN - Opened Email 1 (Where your marathon starts) (TuR54h) | 278 |
| ERN - Joined in last 14 days (in welcome flow) (VnJGXX) | 4 |

"Subscribed to List" events (metric Rp6KDr), by day:

| Date | New subscribers | List | Source |
|---|---|---|---|
| Wed 9 Dec | 1 | Email List | No method recorded (blank) |
| Thu 10 Dec | 0 | | |
| Fri 11 Dec | 0 | | |
| Sat 12 Dec | 0 | | |
| Sun 13 Dec | 0 | | |
| Mon 14 Dec | 0 | | |
| Tue 15 Dec | 0 | | |
| **Total** | **1** | | |

Velocity: **1 sign-up in 7 days.** Net list change: minus 1 (1 in, 2 unsubscribes).

Source data: Klaviyo's grouping returns a blank "Method" for that one sign-up. Profile properties show recent sign-ups come in with `$source: -5` (API / site code) plus a custom `signup_source` ("Pace plan page", "Bar page"). Nothing came through a Klaviyo form or Shopify this week.

Sign-up forms:

| Form | Status | Last edited | Views 9-15 Dec | Submits | Submit rate |
|---|---|---|---|---|---|
| SIGN UP ERN FINAL (TKuAKF) | Live | 23 Oct 2026 | 0 | 0 | n/a |
| Collect name and email (SBTqaF) | Draft | 25 Jan 2026 | n/a | n/a | n/a |
| Grow your email and SMS list (QRN3Xp) | Draft | 2 Nov 2025 | n/a | n/a | n/a |
| WhatsApp Multi-step (QRcMV3) | Draft | 2 Nov 2025 | n/a | n/a | n/a |
| Landing Page - ERN (QWzuw4) | Draft | 4 Jun 2025 | n/a | n/a | n/a |

The forms report returned no rows for the week, which means zero views on every form. No forms were created or edited since 9 Dec.

## 3. Welcome flow performance (9 to 15 Dec)

Flow: Email Welcome Series (XASr57), live, trigger "Added to List". It is the only flow.

| Email (internal name in Klaviyo) | Delivered | Open rate | Click rate | Unsubscribe rate |
|---|---|---|---|---|
| Email 1 - Guide Delivery (WVZMUq) | 1 | 100% | 0% | 0% |
| Email 2 - Your Block Start (R8p9Ef) | 2 | 100% | 0% | 0% |
| The K that decides it (W449Zv) | 2 | 100% | 0% | 0% |
| Marathon Splits (X9bYwm) | 2 | 50% | 0% | 0% |
| **Flow total** | **7** | **85.7%** | **0%** | **0%** |

Seven sends: too few to judge anything.

Changes since 9 Dec: **none.** The flow has 5 send-email steps, 1 A/B test step and 4 time delays, and no conditional splits. The newest edit to any step is 30 Oct 2026. The welcome emails still carry the old bar wording ("for race morning", "the 30 minutes before the start") flagged in the 9 Dec audit.

## 4. Subscriber profile check (read only, nothing changed)

### A) 17 survey respondents

| # | Respondent (masked) | Answers | In Klaviyo | On Email List | Email marketing |
|---|---|---|---|---|---|
| 1 | o…@hotmail.com | 1A, 2A, 3A/3D, 4A, Brighton | Yes | Yes (since 21 Oct) | Subscribed |
| 2 | l…@gmail.com | 1B, 2B/2D, 3D/3C, 4A | Yes | Yes (11 Sep) | Subscribed |
| 3 | m…@clairlowe.com | 1A, 2A, 3C, 4A | Yes | Yes (15 Oct) | Subscribed |
| 4 | t…@hotmail.com | 1A, 2E, 3A, 4A | Yes | Yes (21 Oct) | Subscribed |
| 5 | c…@gmail.com | 1E, 2B, 3C, 4A | Yes | Yes (23 Apr) | Subscribed |
| 6 | g…67@gmail.com | 1B, 2C, 3C, 4A | Yes | Yes (14 May) | Subscribed |
| 7 | s…@gmail.com | 1B/1C, 2A/2D, 3C, 4A, Bohermeen Half + hockey | Yes | Yes (14 Oct) | Subscribed |
| 8 | o…@tcd.ie | 1B, 2A, 3C, 4A | Yes | Yes (5 Jul 2025) | Subscribed |
| 9 | b…@gmail.com | 1A, 2A, 3B, 4A, London | Yes | Yes (31 Oct) | Subscribed |
| 10 | w…@gmail.com | 1A/1B, 2A, 3C, 4A, Rome | Yes | Yes (19 Oct) | Subscribed |
| 11 | i…@hotmail.com | 1A, 2A, 3C, 4B, Cape Town | Yes | Yes (8 Oct) | Subscribed |
| 12 | l…@outlook.ie | 1B, 2C, 3C, 4A, Limerick relay + Dublin Half | Yes | Yes (19 Oct) | Subscribed |
| 13 | j…@hotmail.co.uk | 1A, 2D, 3A, 4A, London | Yes | Yes (12 Oct) | Subscribed |
| 14 | h…@gmail.com | 1A/1B, 2A, 3C, 4A, Cork Half, Limerick, Dublin | Yes | Yes (17 Oct) | Subscribed |
| 15 | p…@gmail.com | 1A/1B, 2A, 3A, 4A, Naas Half, Lap of the Gap | Yes | Yes (20 Oct) | Subscribed |
| 16 | **g…53@gmail.com** | 1A, 2A, 3D, 4A, Brighton | **No** | **No** | n/a |
| 17 | d…@gmail.com | 1D, 2E, 3D, 4A, Running + HYROX | Yes | Yes (21 Jul 2025) | Subscribed |

16 of 17 are on Email List and subscribed. **#16 has no Klaviyo profile at that address.** They must have got the email at another address (a forward, or a second inbox). Ask which address they signed up with before adding anything.

### B) 5 poll voters emailed from Gmail

| # | Voter (masked) | Note | In Klaviyo | On Email List |
|---|---|---|---|---|
| 1 | **d…@hotmail.co.uk** | | **No** | **No** |
| 2 | c…@gmail.com | Barcelona Marathon, March | Yes | Yes (16 Oct), subscribed |
| 3 | s…@gmail.com | | Yes | Yes (25 Sep), subscribed |
| 4 | **o…@live.ie** | Half marathon, end of Jan | **No** | **No** |
| 5 | **m…@gmail.com** | | **No** | **No** |

**Not on Email List: 3 of the 5 (#1, #4, #5).** None of them has any Klaviyo profile.

### Write access

Yes. The connector can update custom properties on existing profiles (update_profile), so it can set Founding_Insider, Calendar_2027, Pain_Window, Current_Fuel and Tasting_Panel on the 18 profiles that exist. It can also create profiles and add them to a list. Nothing has been written.

Two conditions before writing:
1. **The 3 poll voters and respondent #16 are not subscribers.** Emailing someone from Gmail is not consent to marketing. Creating their profiles and adding them to Email List would be adding people without consent (CLAUDE.md: "Ask consent before adding anyone to a launch list"; it is also a GDPR problem). Ask each of them in your Gmail reply ("Want me to add you to the list for the Batch #1 early access?") and add only those who say yes.
2. **Property names and values:** agree one format before the first write (for example Calendar_2027 = "A" or "A,B"; Founding_Insider = true; Tasting_Panel = true only for 4A). Then segments can filter on them cleanly.

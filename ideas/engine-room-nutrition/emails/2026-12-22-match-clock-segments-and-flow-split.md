# Match clock: segments and welcome flow split (22 Dec 2026)

## Segments (all created 22 Dec, counts same day)
- Marathon plan sign-ups XHA7Cf: 144 (in Email List AND (goal_time is set OR race is set))
- Team sport players TrqKtS: 1 (in Email List AND calculator_mode equals match_clock)
- GAA players Rhbkn6: 1. Soccer players SEsW9B: 0. Rugby players VKxb6d: 0 (Team sport rule AND sport equals gaa / soccer / rugby)
- The 1 is a test profile (the "matchclock" alias, approved by Luke), sent through the live form on 22 Dec.
  All five match clock fields saved. Delete it once flow testing is done. Klaviyo did not know
  `calculator_mode` until this sign-up.

## What the data really looks like
- `$source` shows as -5 on profiles, not as text. Use `signup_source` ("Match clock", "Bar page") for source filters.
- `bar_waitlist` arrives as the text "true", not a yes/no value.

## Flow XASr57 (live, not changed)
The connector can only edit existing steps, so the split has to be added by hand in Klaviyo.
1. Email 1, A/B test finished (WVZMUq, from Luke) > 2 days > Email 2 Your Block Start (R8p9Ef) > 2 days >
   The K that decides it (W449Zv) > 3 days > Marathon Splits (X9bYwm) > Copy of Marathon Splits (XeEeQw, draft) > 1 day > end.
2. Drag Split above Email 1. Path 1 criteria: Properties about someone, calculator_mode equals match_clock.
3. Existing steps land on Path 1. Three-dot menu > Flip split, so they sit under Everyone else.
4. New email on Path 1, draft, from Luke, same address as Email 1.
   Subject: Your match-day fuel times (and the orange problem)
   Preview: The 5 rules behind your times, and a full match day from lunch to the car home.
Source: Klaviyo help articles 52369094030235 and 115003883992.

## Flow v2 with the split (Ubt4rf, created 22 Dec, everything in DRAFT)
"Email Welcome Series v2 (match clock split)". Same trigger (joins Email List). XASr57 is untouched and still live.
- Split 129791801: calculator_mode equals match_clock
  - YES: Match Clock 1 (action 129791802, message XLiPsd), no body yet, from Luke
  - NO: Email 1 > 2 days > Your Block Start > 2 days > The K that decides it > 3 days > Marathon Splits
- Templates are Klaviyo's own copies: SVqXbZ, U6PN5R, RFnRWK, R4mPk8. Bodies not compared line by line; preview before live.
- Left out: the unused draft "Copy of Marathon Splits", so switching the whole flow live cannot send it twice.
- Differences from the live flow: reply-to is now filled in with Luke's own from address; reporting starts from zero.
- Go live only when the match email has its HTML. Then set v2 live and XASr57 to draft together. Never both live
  (every new sign-up would get two sets). Anyone part way through XASr57 stops getting the rest.

## Swap done and tested (22 Dec, 15:22 UTC)
- LIVE: Ubt4rf (v2 with the split). DRAFT: XASr57 (old flow, kept for its history). Never both live.
- Match email: Luke's HTML (`2026-12-22-welcome-email-match.html`), template WCzJyq, flow copy Y4u6rL. Content identical except
  the hidden inbox line, left out because it repeated the Klaviyo preview text.
- Block Start preview in v2: "Manchester 28 Dec" removed. Email body not changed.
- Tests on the live site: match clock sign-up got only the match email (18 s); marathon plan sign-up got "Your marathon, sorted".
- Two real people were part way through the old flow (joined 15 and 22 Dec) and get no more of it.
- Site gap: the email button opens the match clock locked, asking for the email again. The site stores no unlocked state.
- Three test profiles deleted 22 Dec, confirmed gone.
- FIXED 22 Dec (see the last section): all four copied marathon emails in the live flow (templates SVqXbZ, U6PN5R, RFnRWK, R4mPk8) show a stray line of text above
  the design: the old page title, left behind when Klaviyo copied the template and stripped the page wrapper. The match email is fine.
  Fix: delete the first line of each HTML block. Originals in XASr57 are correct. Emails 2 to 4 have not been test-received.
- Segment counts after the tests: marathon 144, team sport 1, GAA 1, soccer 0, rugby 0 (the latest test sign-ups not counted yet).

## Opens and spam check (22 Dec)

- Stray first line removed from SVqXbZ, U6PN5R, RFnRWK, R4mPk8. Compared with the originals: that line is the only copy change. Email 1 rendered clean.
- Match email subject is now "Your match day, sorted" (untested); preview "Two orange wedges at half-time give you about 4g of carbs. The 5 rules are inside."
- Marathon Email 1 subject kept: "Your marathon, sorted". 1 Nov to 21 Dec: 63 delivered, 74.6% opened, 27.0% clicked, 0 spam complaints. Preview is now "The 4 rules our pace plans are built on, plus a full sub-4 example for race day."
- Correction: "Your marathon, sorted" never won an A/B test. The October test was "what pace should your first 10K be?" (44.6%) against "Your free marathon plan is one reply away" (57.4%).
- SPF, DKIM and DMARC pass; one-click unsubscribe present; 47 KB, under Gmail's clipping size.
- People who opened at least one email: Gmail 88% Nov, 75% Dec; Outlook/Hotmail 80%, 75%. No sign of widespread Gmail spam placement. Gmail does not report complaints to Klaviyo: use Google Postmaster Tools.
- Open: locked match clock on the site; two real people part-way through the old flow.
- Decided by Luke: no postal address in emails (P262).
- Done 22 Dec: Jamie removed from cc on marathon emails 2 to 4; Manchester (28 Dec) removed from the Block Start table and hidden preview line. Next date to expire there: London, 4 Jan (also in the subject line).
- Match clock fix: `ideas/engine-room-nutrition/site/2026-12-22-match-clock-unlock-brief.md` (tested on a copy of the page). After it is live, swap the match email's three button links to the one in the brief.

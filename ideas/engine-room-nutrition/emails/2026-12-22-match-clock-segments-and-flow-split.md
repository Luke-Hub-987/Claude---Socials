# Match clock: segments and welcome flow split (22 Dec 2026)

## Segments
- Done: **Marathon plan sign-ups** (XHA7Cf), 144 members. In Email List AND (goal_time is set OR race is set).
- Waiting: Team sport players, GAA players, Soccer players, Rugby players. Klaviyo refused them:
  "Profile property properties['calculator_mode'] does not exist for this company". No match clock
  sign-up has reached Klaviyo yet. The live site code sends the right names, so one real test
  sign-up should create the properties.
- Each sport segment = in Email List AND calculator_mode equals match_clock AND sport equals gaa / soccer / rugby.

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

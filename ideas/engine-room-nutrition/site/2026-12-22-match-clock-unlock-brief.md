# Website brief: keep the match clock unlocked (22 Dec 2026)

## What is wrong

A new visitor enters an email and the fuel times show on screen straight away. That part works; please keep it.
The unlock lives only in the page's memory, so it is lost when the page closes. Anyone who clicks
"open my match clock" in the welcome email gets a locked clock and is asked for their email again.

## What it should do

1. Enter an email once: times show on screen straight away (no change).
2. Come back on the same phone: the clock is already open, with their sport, time and weight.
3. Click the button in the welcome email, on any phone or browser: the clock is open, with the sport, time and
   weight range they signed up with. This matters because people sign up inside the Instagram or TikTok app,
   and the email opens in a different browser that remembers nothing.
4. A new visitor, or someone who gets a WhatsApp link from a friend, still sees the locked clock and the email box.

## The edits

All four are in the home page's inline script, in the section marked "MATCH & PITCH FUEL CLOCK".
No changes to `match.js`, `plan.js` or `ern.js`. Please apply them on a duplicate theme first.

### Edit 1: add the remember and open functions

Find this line and replace it with the block below (the line is kept at the end):

```js
  // the gate: one email, the plan unlocks on screen whatever the network does
```

```js
  // remember the unlocked clock on this phone (no email stored)
  var MKEY = 'ern_match_clock';
  function saveClock(){
    if (!M.unlocked) return;
    try { localStorage.setItem(MKEY, JSON.stringify({ sport: M.sport, day: M.day, start: M.start, kg: M.kg, at: Date.now() })); } catch (e) {}
  }
  function loadClock(){
    try { var c = JSON.parse(localStorage.getItem(MKEY) || 'null'); return c && Date.now() - c.at < 365 * 864e5 ? c : null; } catch (e) { return null; }
  }
  function openClock(){
    M.unlocked = true;
    $('mGate').hidden = true; $('mAfter').hidden = false; $('pitch').classList.add('open'); stickyUpdate();
    mRender(); $('mPlan').hidden = false;
  }

  // the gate: one email, the plan unlocks on screen whatever the network does
```

### Edit 2: use the open function in the form's submit handler

Find:

```js
    var done = function(){
      M.unlocked = true; M.email = email;
      $('mGate').hidden = true; $('mAfter').hidden = false; $('pitch').classList.add('open'); stickyUpdate();
      $('mEmailShow').textContent = email;
      mRender(); $('mPlan').hidden = false;
      $('pitch').scrollIntoView({ behavior: 'smooth', block: 'start' });
    };
```

Replace with:

```js
    var done = function(){
      M.email = email;
      $('mEmailShow').textContent = email;
      openClock();
      $('pitch').scrollIntoView({ behavior: 'smooth', block: 'start' });
    };
```

### Edit 3: save changes when they move the sliders

At the end of `mRender()`, find `if (M.unlocked) mPlanRender();` and replace it with:

```js
    if (M.unlocked) { mPlanRender(); saveClock(); }
```

### Edit 4: open the clock on a return visit

At the very end of the script, find:

```js
  setSport(q.sport || 'gaa', true);
  setMode(q.mode, false);
})();
```

Replace with:

```js
  setSport(q.sport || 'gaa', true);
  setMode(q.mode, false);

  // already signed up: open the clock without asking for the email again
  // 1) from our email: ?m=match&open=1&sport=gaa&type=match&k=14:30&wb=80-89kg   2) same phone, coming back
  var p = new URLSearchParams(location.search), fromEmail = p.get('open') === '1', c = loadClock();
  if (mode === 'match' && (fromEmail || c)) {
    if (c && !(fromEmail && p.get('k'))) {
      if (!q.day && !q.start) { setDay(c.day, true); M.start = c.start; $('mStart').value = c.start; }
      M.kg = c.kg; M.kgTouched = true; $('mKg').value = c.kg;
      setSport(q.sport || c.sport, true);
    } else {
      var k = ERNMatch.parseClock(p.get('k')), w = parseInt(p.get('wb'), 10);
      if (k >= 600 && k <= 1230) { M.start = k; $('mStart').value = k; }
      if (c) w = c.kg; else if (w) w += 5;                       // exact weight if this phone has it, else the middle of their band
      if (w >= 55 && w <= 120) { M.kg = w; M.kgTouched = true; $('mKg').value = w; }
    }
    openClock();
    $('mWlAsk').hidden = true;                                   // no email in hand on a return visit
    document.querySelector('#mPlan .inbox-note').hidden = true;  // they already found the email
    if (fromEmail) syncUrl();                                    // drop open=1 so a copied link stays locked
    ERN.track('match_reopened', { from: fromEmail ? 'email' : 'same phone' });
  }
})();
```

## Email button link (we change this in Klaviyo after the site is live)

```
https://engineroomnutrition.com/?m=match&open=1&sport={{ person|lookup:'sport'|default:'' }}&type={{ person|lookup:'day_mode'|default:'' }}&k={{ person|lookup:'kickoff_time'|default:'' }}&wb={{ person|lookup:'weight_band'|default:'' }}&utm_source=klaviyo&utm_medium=email&utm_campaign=welcome_match#match-card
```

It uses details the form already saves (sport, day_mode, kickoff_time, weight_band). No new data is collected,
and no email address goes in the link.

## Test before publishing (use a private window for each)

| Test | Expected |
|---|---|
| Open `/?m=match` | Locked, email box showing |
| Pick soccer, 15:00, 72kg, enter an email | Times show on screen, no page reload |
| Close the tab, open `/?m=match` in the same browser | Open: soccer, 15:00, 72kg. No email box |
| New private window: `/?m=match&open=1&sport=rugby&type=match&k=15:00&wb=90-99kg` | Open: rugby, 15:00, 95kg |
| New private window: `/?m=match&open=1&sport=&type=&k=&wb=` | Open with the default settings, no error |
| New private window: `/?m=match&sport=soccer&t=900` (a WhatsApp link) | Locked, email box showing |
| Open `/` | Marathon planner, unchanged |

Also test once from inside the Instagram app on an iPhone and once on Android.

## Good to know

- Someone with the `open=1` link can see the clock without giving an email. The page removes `open=1` from the address
  after it opens, so copied links stay locked. That is a fair price for not asking subscribers twice.
- The email carries a weight range, not an exact weight, so the emailed link opens at the middle of the range.
  On the phone they signed up with, the clock keeps their exact weight.
- The marathon planner also locks again on a return visit. It is not part of this job; ask for a quote.

## Questions for the website builder

1. Is this script in a theme section file, a custom Liquid block or an app? Which file will you edit?
2. Can you put it on a duplicate theme and send a preview link before publishing?
3. Does anything else on the site clear saved browser data or remove link parameters (a cookie banner, a redirect, an app)?
4. Does the clock need the cookie banner's consent before it saves someone's settings on their phone? What does our privacy policy need to say?
5. When someone opens the email link, will `open`, `sport`, `type`, `k` and `wb` all reach the page after Klaviyo's click tracking?
6. Can you run the seven tests above, plus Instagram on iPhone and Android, and send screenshots?
7. What does it cost to do the same for the marathon planner, so it opens with their race and goal time?
8. When can it go live, and how do we undo it if something breaks?

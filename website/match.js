/* ERN match & pitch fuel clock engine (22 Dec 2026).
   GAA, soccer and rugby: five timed fuel stops from the last meal to the car
   home, worked out from start time, body weight, sport and day mode.
   Sources (summarised in the page's science drawer):
   - UEFA expert group statement on nutrition in elite football (Collins et
     al., BJSM 2021): 6-8 g/kg the day before, 1-3 g/kg 3-4 h before kick-off,
     30-60 g/h in the match.
   - ACSM / AND / DC joint position statement (Thomas, Erdman & Burke 2016):
     5-7 mL/kg fluid about 4 h before; 1.0-1.2 g/kg/h for fast recovery.
   - Gaelic football and rugby union energy studies for the match burn.
   Pure functions: no page code here, so it can be tested on its own. */
(function (root) {
  var SPORTS = {
    gaa:    { name: 'GAA', prose: 'GAA',    full: 'GAA club (60 min)', minutes: 60, kcalPerKg: 13.0, half: 30, fullTime: 75, start: 'Throw-in', weight: 80 },
    soccer: { name: 'Soccer', prose: 'soccer', full: 'Soccer (90 min)',          minutes: 90, kcalPerKg: 18.0, half: 45, fullTime: 105, start: 'Kick-off', weight: 80 },
    rugby:  { name: 'Rugby', prose: 'rugby',  full: 'Rugby (80 min)',           minutes: 80, kcalPerKg: 16.8, half: 40, fullTime: 95, start: 'Kick-off', weight: 92 }
  };
  var DEFAULT_START = { match: 14 * 60 + 30, training: 19 * 60 + 30 };
  var EVENING = 17 * 60 + 30, AFTERNOON = 13 * 60, LUNCH = 13 * 60;

  function pad(n) { return ('0' + n).slice(-2); }
  // minutes from midnight -> "14:30"
  function clock(m) { m = ((Math.round(m) % 1440) + 1440) % 1440; return pad(Math.floor(m / 60)) + ':' + pad(m % 60); }
  // minutes from midnight -> "2:30pm"
  function ampm(m) {
    m = ((Math.round(m) % 1440) + 1440) % 1440;
    var h = Math.floor(m / 60), mm = m % 60, h12 = h % 12 === 0 ? 12 : h % 12;
    return h12 + (mm ? ':' + pad(mm) : '') + (h < 12 ? 'am' : 'pm');
  }
  function parseClock(s) { var a = String(s || '').split(':'); return a.length === 2 ? (+a[0]) * 60 + (+a[1]) : NaN; }
  function r(x) { return Math.round(x); }
  function nearest(x, step) { return Math.max(step, Math.round(x / step) * step); }

  // opts: { sport: 'gaa'|'soccer'|'rugby', day: 'match'|'training', start: minutes, weight: kg }
  function build(opts) {
    var sport = SPORTS[opts.sport] ? opts.sport : 'gaa', sp = SPORTS[sport];
    var day = opts.day === 'training' ? 'training' : 'match';
    var S = isFinite(opts.start) ? opts.start : DEFAULT_START[day];
    var W = Math.min(150, Math.max(40, Math.round(opts.weight || sp.weight)));
    var training = day === 'training', evening = training && S >= EVENING;
    var startWord = training ? 'Session start' : sp.start;
    var nodes = [];

    // 1. last full meal (free preview)
    var n1;
    if (evening) {
      n1 = { key: 'meal', label: 'Work lunch: your big meal', time: LUNCH,
        carbs: [r(W * 1.5), r(W * 2.0)], carbsText: r(W * 1.5) + '–' + r(W * 2.0) + 'g carbs',
        fluid: [5 * W, 7 * W],
        detail: 'Eat your big meal at lunch and save dinner for after training. ' + r(W * 1.5) + '–' + r(W * 2.0) + 'g of carbs: rice, pasta or a big wrap, with chicken or fish, low fat and low fibre.',
        example: riceExample(r(W * 1.75)), exampleShort: riceShort(r(W * 1.75)) };
    } else if (S >= AFTERNOON) {
      n1 = { key: 'meal', label: 'Pre-' + (training ? 'session' : 'match') + ' meal cut-off', time: S - 210,
        carbs: [r(W * 1), r(W * 3)], target: r(W * 2), carbsText: r(W * 2) + 'g carbs',
        fluid: [5 * W, 7 * W],
        detail: 'Finish a ' + r(W * 2) + 'g carb meal 3½ hours before ' + startWord.toLowerCase() + ' (the guideline range is ' + r(W) + '–' + r(W * 3) + 'g). Low fat, low fibre.',
        example: riceExample(r(W * 2)), exampleShort: riceShort(r(W * 2)) };
    } else {
      n1 = { key: 'meal', label: 'Breakfast cut-off', time: S - 135,
        carbs: [r(W * 1.3), r(W * 1.3)], target: r(W * 1.3), carbsText: r(W * 1.3) + 'g carbs',
        fluid: [5 * W, 7 * W],
        detail: 'Morning ' + (training ? 'session' : 'match') + ': a ' + r(W * 1.3) + 'g low-fibre breakfast 2¼ hours before. The real loading happens the day before: ' + 6 * W + '–' + 8 * W + 'g of carbs across the day, so there\'s no panic-eating heavy porridge or eggs 90 minutes out.',
        example: bagelExample(r(W * 1.3)), exampleShort: bagelExample(r(W * 1.3)).replace('e.g. ', '') };
    }
    n1.fluidText = n1.fluid[0] + '–' + n1.fluid[1] + ' mL fluid';
    n1.fluidNote = 'Sip ' + n1.fluid[0] + '–' + n1.fluid[1] + ' mL over the next few hours. Pale yellow pee 2 hours out means you\'re there.';
    nodes.push(n1);

    // 2. 90-minute kitchen / desk cut-off
    var n2t = S - 90, gap = n2t - n1.time, n2;
    if (gap > 240) {
      n2 = { key: 'desk', label: '90-min ' + (evening ? 'desk' : 'kitchen') + ' cut-off', time: n2t, carbsText: '40–50g carbs',
        detail: 'Your last meal was over 4 hours ago, so top up with 40–50g of low-fat, low-fibre carbs: a toasted white bagel with honey or jam does it.' };
    } else {
      n2 = { key: 'desk', label: '90-min kitchen cut-off', time: n2t, carbsText: 'No heavy solids after this (light 30–40g only if hungry)',
        detail: 'You ate properly ' + durText(gap) + ' ago, so this is optional: top up only if you\'re hungry, and no heavy solids from here.' + (sport === 'rugby' && !training ? ' Matters most before rugby: a full stomach and the first collision don\'t mix.' : '') };
    }
    nodes.push(n2);

    // 3. post-warm-up / tunnel
    nodes.push({ key: 'tunnel', label: training ? 'After the warm-up' : 'Tunnel / post-warm-up', time: S - 20, carbsText: '30g fast carbs · 3–4 sips water',
      detail: '30g of fast, dry carbs with almost no fat or fibre, and 3 or 4 sips of water. Don\'t chug 500 mL just before the warm-up or it sloshes. It tops up blood and liver glucose right before ' + startWord.toLowerCase() + ' without sitting in your gut at the first contact.' });

    // 4. half-time / mid-session
    if (training) {
      nodes.push({ key: 'half', label: 'Mid-session check', time: S + 35, carbsText: '0g: water only',
        detail: 'Honestly, you don\'t need anything for a 60–75 minute club session if lunch and the 30g after the warm-up were done right. Water only. Gels or drinks only earn their place when a session runs past 75–90 minutes of match-intensity work.' });
    } else {
      nodes.push({ key: 'half', label: 'Half-time dressing room', time: S + sp.half, carbsText: '30g carbs + 200–350 mL',
        detail: '30g of fast carbs and 200–350 mL of fluid. For comparison, an orange cut in eight is about 2g a wedge, so the usual two wedges are about 4g. ' +
          (sport === 'soccer' ? 'Carbs at half-time help you keep your work rate, and your touch, up in the last 15 minutes.'
                              : 'Carbs at half-time help you keep running hard in the last 15. Electrolyte tabs alone have no carbs at all.') });
    }

    // 5. full time and the car home
    var ft = S + (training ? 75 : sp.fullTime), car = ft + 15, hour1 = [r(W * 1.0), r(W * 1.2)], home = Math.max(40, r(W * 1.0) - 30);
    nodes.push({ key: 'car', label: training ? 'End of session & car home' : 'Final whistle & car home', time: car, fullTime: ft, carbsText: hour1[0] + '–' + hour1[1] + 'g carbs + 20–25g protein',
      detail: 'In the first hour: ' + hour1[0] + '–' + hour1[1] + 'g of carbs and 20–25g of protein. Have 30g of fast carbs in the car straight away so refuelling starts before the shower, then a normal dinner at home with about ' + home + 'g of carbs and 25–30g of protein, which matters most if you play or train again within a day.',
      hour1: hour1, home: home });

    var TEASE = { desk: 'When to stop eating', tunnel: 'The one most players skip', half: training ? 'Do you need anything?' : 'What the orange can\'t do', car: 'Before the shower' };
    nodes.forEach(function (n) { n.clock = clock(n.time); n.ampm = ampm(n.time); if (TEASE[n.key]) n.tease = TEASE[n.key]; });

    var kcal = r(W * sp.kcalPerKg);
    var callout;
    if (!training) {
      callout = 'At ' + W + 'kg, a hard ' + sp.prose + ' match burns about ' + (Math.round(kcal / 100) * 100).toLocaleString('en-IE') + ' kcal. Two orange wedges at half-time put back about 4g of carbs, and your legs need about 30g. Unlock your other 4 fuel times below.';
    } else if (evening) {
      callout = 'Training at ' + ampm(S) + ' off a 1pm desk lunch is a ' + hoursText(S - LUNCH) + ' fuel gap, and a dinner squeezed in at ' + ampm(S - 105) + ' sits heavy in the shuttles. Enter your email to unlock your 9-to-5 pitch clock.';
    } else {
      callout = 'Training at ' + ampm(S) + ': your meal, top-up and recovery times are worked out below. Enter your email to unlock all 5 pitch zones.';
    }

    return {
      sport: sport, sportName: sp.name, sportFull: sp.full, day: day, start: S, startClock: clock(S), startWord: startWord,
      weight: W, kcal: kcal, nodes: nodes, callout: callout,
      md1: training ? null : [6 * W, 8 * W]
    };
  }

  // 45 -> "45 minutes", 120 -> "2 hours", 135 -> "2¼ hours"
  function durText(mins) {
    if (mins < 60) return Math.round(mins) + ' minutes';
    var t = hoursText(mins).replace('-hour', '');
    return t + (t === '1' ? ' hour' : ' hours');
  }
  function hoursText(mins) {
    var h = mins / 60, whole = Math.floor(h + 1e-9), part = h - whole;
    if (part < 0.125) return whole + '-hour';
    if (part < 0.375) return whole + '¼-hour';
    if (part < 0.625) return whole + '½-hour';
    if (part < 0.875) return whole + '¾-hour';
    return (whole + 1) + '-hour';
  }
  // dry pasta or white rice is about 75g of carbs per 100g before cooking; a glass of OJ about 25g;
  // a white bagel with jam or honey about 55g
  function riceExample(target) {
    var dry = nearest((target - 25) / 0.75, 25);
    var t = 'e.g. a big bowl of pasta or rice (about ' + dry + 'g before cooking) with chicken, and a glass of OJ';
    if (target > 200) t += '. That\'s a lot in one sitting, so have most of it then and a bagel with jam an hour later';
    return t;
  }
  function riceShort(target) { return 'Big bowl of pasta or rice (' + nearest((target - 25) / 0.75, 25) + 'g dry), chicken, OJ'; }
  function bagelExample(target) {
    var n = Math.max(1, Math.round(target / 55 * 2) / 2);
    return 'e.g. ' + (n === 1 ? 'a white bagel' : (String(n).replace('.5', '½') + ' white bagels')) + ' with jam or honey';
  }

  // "?m=match&sport=rugby&type=training" -> { mode, sport, day }
  function fromQuery(search) {
    var q = {}; String(search || '').replace(/^\?/, '').split('&').forEach(function (kv) {
      var p = kv.split('='); if (p[0]) q[decodeURIComponent(p[0]).toLowerCase()] = decodeURIComponent((p[1] || '').replace(/\+/g, ' ')).toLowerCase();
    });
    var mode = (q.m === 'match' || q.mode === 'match') ? 'match' : 'marathon';
    var t = parseInt(q.t, 10); t = (t >= 600 && t <= 1230 && t % 15 === 0) ? t : null;
    return { mode: mode, sport: SPORTS[q.sport] ? q.sport : null, day: q.type === 'training' ? 'training' : (q.type === 'match' ? 'match' : null), start: t };
  }

  root.ERNMatch = { build: build, clock: clock, ampm: ampm, parseClock: parseClock, fromQuery: fromQuery, SPORTS: SPORTS, DEFAULT_START: DEFAULT_START };
})(typeof window !== 'undefined' ? window : this);

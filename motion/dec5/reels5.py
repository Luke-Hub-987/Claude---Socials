"""Timelines for the 5 Dec edits. Times are phrases from the take (tl.at), 'phrase$' = its end, 'END' = the last frame.
full: (from, to, image, tag card or None); 'G#|stand-in' uses Luke's Gemini image gem/G#.* when it's there.
over: (from, to, card) on Luke or on top of an image. cards: cards5.html specs."""
SP = '/tmp/claude-0/-home-user-Claude---Socials/ac67e58a-adb7-5b9a-9ac8-79631aad4498/scratchpad'
S = SP + '/d5'; GEM = SP + '/ed/pw/gem'; I = S + '/img'; TT = '/home/user/Claude---Socials/motion/term-reels/titles/'
LEGS, SPARKS = GEM + '/0726.jpg', GEM + '/0729.jpg'
LOGO_MARS = I + '/mars/03.jpg'
REELS = {}

REELS['05'] = dict(work=S + '/1W9eiU', out='05-noon-plate.mp4', title=TT + '05-noon-overlay-9x16.png',
 # v2 (6 Dec review): the take reordered in base5.py ("12.0,28.1,42.6,55.8,63.9|0,2,3,1,4,5"): line one and the noon plate,
 # then the 2pm roll and 'you blame your fitness', then the noon fix and the plate, then UEFA as the proof, why, the ask
 full=[('whilst your man', 'decided at', 'G1|' + S + '/web/foot2/00.jpg', 'tagA'),
       ('so your main meal', 'but you blame', 'G2|', 'tagRoll'),
       ('which is roughly', 'uefa', 'G3|' + I + '/food/01.jpg', 'tagP')],
 over=[('decided at', 'where most people', 'term'), ('where most people', 'so your main meal', 'myth'),
       ('so your main meal', 'but you blame', 'roll', 'G2'), ('but you blame', 'instead at noon', 'fit'),
       ('instead at noon', 'which is roughly', 'table'), ('uefa', 'they even add', 'uefa'), ('they even add', 'eating 3 hours', 'top'),
       ('eating 3 hours', 'if youd like', 'why'), ('if youd like', 'END', 'ask')],
 cards=dict(
  tagA=dict(type='tag', text='70 MINUTES IN.<br>YOUR LEGS ARE <r>GONE</r>'),
  term=dict(type='term', kicker='DECIDED AT 12PM, NOT AT 2PM', term='THE <r>NOON</r> PLATE'),
  myth=dict(type='term', kicker='THE MISTAKE', term='“A <r>LIGHT</r> LUNCH<br>KEEPS ME SHARP”'),
  tagRoll=dict(type='tag', text='2PM: A CHICKEN ROLL<br>(OR <r>NOTHING</r> AT ALL)'),
  roll=dict(type='info', rows=[['2PM', 'A CHICKEN ROLL'], ['OR', 'NOTHING AT ALL', 1]]),
  fit=dict(type='term', kicker='WHEN THE LEGS GO', term='IT’S NOT YOUR <r>FITNESS</r>'),
  table=dict(type='table', head='NOON: <r>2G</r> CARBS PER KG', rows=[['60KG', '120G'], ['75KG', '150G'], ['90KG', '180G']], foot='+30G AFTER THE WARM-UP · +30G AT HALF-TIME'),
  tagP=dict(type='tag', text='75KG = <r>150G</r> CARBS<br>400G COOKED PASTA<br>+ 2 TOAST AND JAM'),
  uefa=dict(type='info', head='THE PROOF: UEFA (THE CHAMPIONS LEAGUE)', rows=[['WHEN', '3–4 HRS BEFORE'], ['HOW MUCH', '1–3G CARBS PER KG', 1]], src='UEFA expert group statement on nutrition in football, 2021'),
  top=dict(type='info', head='THEN TOP UP', rows=[['WARM-UP', '+30G CARBS'], ['HALF-TIME', '+30G CARBS', 1]]),
  why=dict(type='info', head='WHY NOON?', rows=[['12PM', 'EAT THE BIG MEAL'], ['3 HOURS', 'DIGESTED BY THE WARM-UP', 1], ['3PM', 'KICK-OFF, LEGS FULL']]),
  ask=dict(type='ask', text='DM OR COMMENT YOUR<br>KICK-OFF TIME + WEIGHT<br>I’LL REPLY WITH YOUR <r>NOON PLATE</r>')))

REELS['02'] = dict(work=S + '/17R2vK', out='02-fuel-theatre.mp4', title=TT + '02-oranges-overlay-9x16.png',
 full=[('so i call it', 'in one study', 'G5|' + S + '/web/orange2/05.jpg', 'tagT'),
       ('were crooked', 'most teams', SPARKS, 'tagQ'),
       ('so the bag', 'instead get', 'G4|' + S + '/web/orange2/00.jpg', 'tagR'),
       ('that comes as', 'so a squad', 'G6|', None)],
 over=[('but those two', 'they actually needed', 'vsA'), ('they actually needed', 'so i call it', 'vsB'),
       ('in one study', 'were crooked', 'study'), ('most teams', 'so the bag', 'myth'),
       ('instead get', 'that comes as', 'when'), ('that comes as', 'it works because', 'table'),
       ('it works because', 'if you or', 'why'), ('if you or', 'END', 'ask')],
 cards=dict(
  vsA=dict(type='vs', head='AT HALF-TIME', a=['2 ORANGE SLICES', '4G'], b=['YOUR LEGS NEED', '?']),
  vsB=dict(type='vs', head='AT HALF-TIME', a=['2 ORANGE SLICES', '4G'], b=['YOUR LEGS NEED', '30G']),
  tagT=dict(type='tag', text='<r>FUEL</r> THEATRE<br>LOOKS LIKE FUEL.<br>BARELY ANY IN IT.'),
  study=dict(type='info', head='ONE STUDY', rows=[['WARM-UP', '30G CARBS'], ['HALF-TIME', '30G CARBS', 1]]),
  tagQ=dict(type='tag', text='<r>QUICKER</r> TO THE BALL<br>FROM THE HOUR MARK'),
  myth=dict(type='term', kicker='THE MISTAKE', term='“ANYTHING SWEET<br><r>COUNTS</r> AS FUEL”'),
  tagR=dict(type='tag', text='NOBODY HAS <r>REFUELLED</r>'),
  when=dict(type='info', head='EVERY PLAYER', rows=[['WARM-UP', '30G CARBS'], ['HALF-TIME', '30G CARBS', 1]]),
  table=dict(type='table', head='<r>30G</r> CARBS, EACH TIME', rows=[['2 WHOLE ORANGES', '30G'], ['6 JELLY BABIES', '30G'], ['SQUAD OF 15', '90 JELLY BABIES']], foot='AFTER THE WARM-UP + AT HALF-TIME'),
  why=dict(type='info', head='WHY 30G?', rows=[['THE STUDY', '30G EACH TIME'], ['2 SLICES', 'ABOUT <r>7X</r> LESS', 1]]),
  ask=dict(type='ask', text='FREE MATCH-DAY FUEL PLAN<br>SEND ME A <r>DM</r>')))

REELS['04'] = dict(work=S + '/1KIF2W', out='04-mars-bar-mutiny.mp4', title=TT + '04-cutting-carbs-overlay-9x16.png',
 full=[('but now youre', 'this cutting', 'G7|' + LEGS, 'tagD'),
       ('when arsene', 'so on his', S + '/web/wenger/14c.jpg', 'tagW'),
       ('so on his', 'at half time', 'G8|' + LOGO_MARS, 'tagC'),
       ('so its non stop', 'instead cut', 'G9|', None),
       ('so rice pasta', 'in one small', '/home/user/Claude---Socials/motion/dec5/gem/G3.jpg', None)],
 over=[('this cutting', 'when arsene', 'term'), ('at half time', 'most players', 'quiet'), ('most players', 'so its non stop', 'myth'),
       ('so its non stop', 'instead cut', 'jan', 'G9'), ('instead cut', 'in one small', 'what'), ('in one small', 'if youre a', 'study'),
       ('if youre a', 'so whats banned', 'cut'), ('so whats banned', 'END', 'ask')],
 cards=dict(
  tagD=dict(type='tag', text='DYING AT THE <r>BACK</r><br>OF EVERY RUN'),
  term=dict(type='term', kicker='ARSENAL, 1996', term='THE <r>MARS BAR</r><br>MUTINY'),
  tagW=dict(type='tag', text='WENGER TOOK THE<br><r>CHOCOLATE</r> AWAY'),
  tagC=dict(type='tag', y=1560, text='THE PLAYERS CHANTED<br>FOR <r>MARS BARS</r>'),
  quiet=dict(type='info', head='HALF-TIME', rows=[['THE ROOM', 'DEAD QUIET'], ['WHY', 'THE PLAYERS WERE <r>STARVING</r>', 1]]),
  myth=dict(type='term', kicker='THE MISTAKE', term='“NO CARBS<br>= <r>HEALTHY</r>”'),
  jan=dict(type='info', rows=[['JANUARY', 'CHICKEN, SALAD, BROCCOLI'], ['SPRINTS', 'NOTHING LEFT', 1]]),
  what=dict(type='info', head='BEFORE A MATCH', rows=[['CUT', 'THE SWEETS'], ['KEEP', 'RICE, PASTA, POTATOES', 1], ['WHERE', 'ON EVERY PLATE']]),
  study=dict(type='vs', head='HARD RUNNING IN A MATCH (1 SMALL STUDY)', a=['AFTER HIGH-CARB', '100%'], b=['ON LOW-CARB', '~75%']),
  cut=dict(type='term', kicker='SMART TEAMS CUT', term='THE <r>SWEETS</r>,<br>NOT THE PASTA'),
  ask=dict(type='ask', text='WHAT’S <r>BANNED</r> IN YOUR<br>DRESSING ROOM?<br>COMMENT OR DM ME')))

REELS['08'] = dict(work=S + '/1b554H', out='08-hyrox-leg-day.mp4', title=TT + '08-hyrox-overlay-9x16.png',
 full=[('clock keeps', 'its a big', 'G10|', 'tagK'),
       ('so you probably', 'instead fuel', 'G11|' + I + '/hyrox/00.jpg', 'tagS')],
 over=[('clock keeps', 'its a big', 'clock', 'G10'), ('its a big', 'high rock says', 'term'), ('high rock says', 'anstraaba', 'hyrox'),
       ('anstraaba', 'most people treat', 'strava'), ('most people treat', 'so you probably', 'myth'),
       ('instead fuel', 'if you work', 'table'), ('if you work', 'if youd like', 'why'), ('if youd like', 'END', 'ask')],
 cards=dict(
  tagK=dict(type='tag', text='THE CLOCK KEEPS <r>RUNNING</r>'),
  clock=dict(type='term', kicker='LEGS GONE AT THE WALL BALLS', term='THE CLOCK KEEPS<br><r>RUNNING</r>'),
  term=dict(type='term', kicker='THE BIGGEST MISTAKE', term='FUELLING IT<br>LIKE <r>LEG DAY</r>'),
  hyrox=dict(type='stat', kicker='HYROX THIS SEASON', big='2 MILLION', sub='ATHLETES OVER <r>107</r> RACES', src='HYROX'),
  strava=dict(type='stat', kicker='ON STRAVA', big='#3', sub='STRENGTH TRAINING, <r>UP ~50%</r> IN A YEAR', src='Strava Year in Sport'),
  myth=dict(type='info', rows=[['THEY THINK', 'A STRENGTH TEST'], ['OVER 1 HOUR', 'AN <r>ENDURANCE</r> RACE', 1]]),
  tagS=dict(type='tag', text='A SHAKE, HARDLY<br>ANY <r>CARBS</r>'),
  table=dict(type='table', head='<r>2 HRS</r> OUT: 1G CARBS PER KG', rows=[['60KG', '60G'], ['75KG', '75G'], ['90KG', '90G']], foot='ANY RACE OVER 1 HOUR'),
  why=dict(type='info', head='WHY?', rows=[['1 HOUR+', 'YOU RUN ON <r>STORED</r> CARBS', 1], ['ROAD, GYM', 'THE SAME FUEL']]),
  ask=dict(type='ask', text='FREE PLAN FOR YOUR NEXT <r>HYROX</r><br>SEND US A DM')))

VC = dict(type='full', kicker='SCREENSHOT THIS', head='SUB-3:30 <r>VALENCIA</r> CLOCK', cols=['STAGE', 'WATCH PACE', 'SIGN'],
          rows=[['0–10K', '5:00–5:05', '10K 51:00'], ['10–30K', '4:45–4:50', '20K 1:39:30'], ['', '', '30K 2:28'], ['31–34K', '4:45–4:50', 'BIOPARC'], ['34K–END', '4:45–4:50', '40K 3:16']],
          foot='YOUR GELS: <r>0:20</r>, THEN EVERY 30 MIN TO 2:50<br>COURSE GELS (16.2K, 25.8K, 34K) = SPARES<br>FINISH ≈ 3:27')
def stage(head, rows): return dict(type='info', y=140, head=head, rows=rows)
S1 = [['PACE', '5:00–5:05 /K', 1]]; S1b = S1 + [['CHECK', 'TALK IN FULL SENTENCES']]; S1c = S1b + [['GEL 1', '0:20, YOUR OWN POCKET', 1]]
S1d = S1c + [['COURSE', 'NO FOOD BEFORE 16.2K']]; S1e = S1d + [['10K SIGN', '≈ 51:00', 1]]
S2 = [['PACE', '4:45–4:50 /K', 1], ['GELS', 'EVERY 30 MIN + SIPS']]; S2b = S2 + [['16.2K GEL', 'THEIRS = A <r>SPARE</r>']]
S2c = S2 + [['20K SIGN', '1:39:30', 1]]; S2d = S2c + [['30K SIGN', '≈ 2:28', 1]]
S4 = [['COURSE GEL', '≈ 2:47'], ['YOURS', '2:50, KEEP THEIRS SPARE', 1]]; S4b = S4 + [['40K SIGN', '≈ 3:16']]; S4c = S4b + [['FINISH', '≈ 3:27', 1]]
REELS['val'] = dict(work=S + '/1JTvVq', out='valencia-sub-330.mp4', title='/home/user/Claude---Socials/motion/valencia/valencia-330-pace-overlay-9x16.png',
 full=[('but run it', 'heres your clock', S + '/web/vreal/01.jpg', 'tagPass'),
       ('from 27k', 'at the 30k sign', S + '/web/vreal/29.jpg', 'tag27'),
       ('from 31k', 'home hold 4', S + '/web/vreal/39.jpg', 'tag31'),
       ('so youll cross', 'i really hope', 'G12|' + S + '/web/vreal/02.jpg', 'tagFin')],
 over=[('try buying', 'but run it', 'bank'), ('heres your clock', 'for the first', 'clock'),
       ('for the first', 'the course is flat', 's1a'), ('the course is flat', 'take your first', 's1b'), ('take your first', 'the course has', 's1c'),
       ('the course has', 'look for about', 's1d'), ('look for about', 'you can save', 's1e'), ('you can save', 'from 10k pick', 'clock'),
       ('from 10k pick', 'the course gel is', 's2a'), ('the course gel is', 'look for 1 hour', 's2b'), ('look for 1 hour', 'from 27k', 's2c'),
       ('at the 30k sign', 'from 31k', 's2d'), ('home hold 4', 'the course gels are', 's3'), ('the course gels are', 'but the last course', 'spares'),
       ('but the last course', 'at 34k', 'rehook'), ('at 34k', 'look for around 3', 's4a'), ('look for around 3', 'so youll cross', 's4b'),
       ('i really hope', 'END', 'clock')],
 cards=dict(
  bank=dict(type='stat', kicker='BANK TIME EARLY AND IT’S', big='3:30:01', sub='ON THE <r>BLUE CARPET</r>'),
  tagPass=dict(type='tag', text='RUN THIS CLOCK AND<br>PASS PEOPLE FROM <r>34K</r>'),
  clock=VC,
  s1a=stage('0–10K', S1), s1b=stage('0–10K', S1b), s1c=stage('0–10K', S1c), s1d=stage('0–10K', S1d), s1e=stage('0–10K', S1e),
  s2a=stage('10–30K', S2), s2b=stage('10–30K', S2b), s2c=stage('10–30K', S2c), s2d=stage('10–30K', S2d),
  tag27=dict(type='tag', text='27K, THE OLD TOWN:<br>TRUST THE <r>SIGNS</r>, NOT YOUR WATCH'),
  tag31=dict(type='tag', text='31K: THE COURSE RUNS<br><r>AWAY</r> FROM THE FINISH'),
  s3=stage('31–34K: THE BIOPARC', [['PACE', 'HOLD 4:45–4:50', 1], ['WHY', 'THE TURN IS CLOSE']]),
  spares=dict(type='term', y=140, kicker='31–34K', term='COURSE GELS ARE SPARES.<br><r>YOUR CLOCK</r> IS THE PLAN'),
  rehook=dict(type='term', y=140, kicker='34K', term='THE LAST COURSE GEL<br>IS WAITING AT THE <r>TURN</r>'),
  s4a=stage('34K TO THE BLUE CARPET', S4), s4b=stage('34K TO THE BLUE CARPET', S4b),
  tagFin=dict(type='tag', text='THE BLUE CARPET<br>AT ABOUT <r>3:27</r>')))

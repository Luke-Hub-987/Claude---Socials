"""Writes EP4's anim.html from EP3's (same engine and look, new cards, photos and chapters). python3 make_anim.py, run in this folder."""
s = open('../ep3/anim.html').read()
s = s.replace('Dead Legs EP3 motion', 'Dead Legs EP4 motion').replace('EP 3 · The Dublin Marathon', 'EP 4 · What went wrong?')


def sub(a, b, new):
    global s
    i = s.index(a)
    j = s.index(b, i)
    s = s[:i] + new + s[j:]


sub('const CARDS={', 'const fmtLine', '''const CARDS={
  cadence:{dur:6.5,lines:['Treadmill: *168 to 170*','Outside: *late 180s*'],sub:"Luke's steps a minute, off his watch"},
  race:{dur:6.5,lines:['The race: *62K*','His week: *40K*'],sub:'Art O&#39;Neill Ultra, Fri 15 January, overnight'},
  nosigns:{dur:6,lines:['30K of road, then','*no signs at all*'],sub:'You find your own way to Glenmalure'},
  hammy:{dur:6,lines:["2 weeks out, he couldn't",'*run 5K*'],sub:'Then he ran the whole 100K'},
  last10:{dur:6.5,lines:['The plan stops at 32K','The race is *42.2K*'],sub:'"How did you get over that?"'},
  hang:{dur:6,lines:['Drinking *7 till 4*','Running *at 2pm*'],sub:'Christmas training'},
  field:{dur:6,lines:['*400 people*','for our test bars'],sub:'200 runners and 200 trekkers. Not on sale yet'},
  g15:{dur:6.5,lines:['*15 gels*','before the start'],sub:'At 30g a gel, that&#39;s 450g of carbs on the couch'},
  g60:{dur:7,lines:['*2 gels* an hour','is 60g of carbs'],sub:'On the clock. Don&#39;t wait until you feel hungry'},
  eight:{dur:6.5,lines:['Swim *8*, bike *8*, run *8*'],sub:"Jamie's triathlon effort, out of 10, the whole way"},
  s1fix:{dur:7,lines:['2 hours before training:','*banana and toast*'],sub:'Salads are grand. Carbs are for training'},
  s2fix:{dur:7.5,lines:['An hour before: *bagels*','During: *gels or jellies*'],sub:'Honey and a bit of salt on the bagels'},
  s3fix:{dur:7,lines:['Chicken fillet roll:','*perfect, after*'],sub:'Not 45 minutes before the start'},
  tool:{dur:7,lines:['Not sure what to eat?','*Free on our website*'],sub:'engineroomnutrition.com: your weight, your sport, your start time'},
  award:{dur:6,lines:['Dead Leg of the Week:','*18K on black coffee*'],sub:''}
};
''')
sub('// Our own drawing', '// checklists', '')
sub('// checklists', 'const CHAPS', '''// a day on a line: what they ate, and when it went wrong (last stop red)
const TLS={
  s1tl:{dur:8,title:'First night back',st:[['12:00','Salad'],['5:30','Nothing'],['7:30','Last in every run']]},
  s2tl:{dur:8,title:'18K on a Sunday',st:[['6pm','Last dinner'],['Morning','Black coffee'],['14K','Walking'],['15K','Rings home']]},
  s3tl:{dur:8,title:'His first HYROX',st:[['12:35','Roll and wedges'],['1:20','Starts'],['Burpees','On the floor']]}
};
if(TLS[C]){ const K=TLS[C],n=K.st.length; DUR=K.dur; document.body.className='card';
  h(`<div class="abs" style="left:120px;top:110px;font-size:140px;line-height:1">${masked(K.title,'w')}</div><div class="abs" style="left:340px;right:340px;top:640px;height:20px;background:#eee;border-radius:10px"></div><div id="ln" class="abs" style="left:340px;top:640px;height:20px;width:0;background:#d9473f;border-radius:10px"></div>
   ${K.st.map((s,i)=>{const L=i===n-1; return `<div class="st abs" style="left:${340+i/(n-1)*1240-250}px;width:500px;top:460px;text-align:center"><div style="font-size:112px;line-height:1">${s[0]}</div><div style="width:${L?76:56}px;height:${L?76:56}px;border-radius:50%;background:${L?'#d9473f':'#111'};margin:${L?40:50}px auto"></div><div style="font-size:64px;line-height:1.05" class="${L?'red':''}">${s[1]}</div></div>`}).join('')}`); logo();
  wordsIn('.w',.1); tl.from($$('.st'),{opacity:0,y:30,duration:.4,stagger:.9},.6); tl.to('#ln',{width:1240,duration:.9*(n-1),ease:'none'},.8);
}
if(C==='vote'){ DUR=7; document.body.style.background='#0b0b0b';
  h(`<div class="abs" style="inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff"><div style="font-size:160px;line-height:1.02">${masked('What went wrong','w')}<br>${masked('on you?','w')}</div><div id="q" style="font-size:80px;color:#ff6a60;margin-top:50px">Comment it. Next Dead Leg of the Week</div></div>`); logo(true);
  wordsIn('.w',.1); tl.from('#q',{opacity:0,y:30,duration:.4},1.2);
}
''')
sub('const CHAPS=', 'if(/^chap', '''const CHAPS=['','62K on a bad knee','Lost on the Mam Turks','40K a week','Running after pints','Bars on the mountain','The secret entry','15 gels','The GAA salad','18K on coffee','The chicken fillet roll','Jamie&#39;s next race'];
''')
sub('const PHOTOS={', 'if(PHOTOS[C])', '''const PHOTOS={
  p_tread:{src:'photos/tread.jpg',label:'Winter training',credit:''},
  p_glen:{src:'photos/glenmalure.jpg',label:'Glenmalure, the finish',credit:'Photo: Shever, CC BY 2.0'},
  p_mam:{src:'photos/mam.jpg',label:'The Mam Turks, on a good day',credit:'Photo: Mountaintrails.ie'},
  p_fog:{src:'photos/fog.jpg',label:'In the clouds',credit:''},
  p_night:{src:'photos/night.jpg',label:'The Art O&#39;Neill goes all night',credit:''},
  p_pint:{src:'photos/pint.jpg',label:'The first pint after it',credit:''},
  p_bibs:{src:'photos/bibs.jpg',label:'Last time: Dublin',credit:''},
  p_swim:{src:'photos/swim.jpg',label:'Triathlon, swim start',credit:''},
  p_gaa:{src:'photos/gaa.jpg',label:'First night back',credit:'Photo: RTÉ'},
  p_salad:{src:'photos/salad.jpg',label:'12:00',credit:''},
  p_coffee:{src:'photos/coffee.jpg',label:'Breakfast',credit:''},
  p_toast:{src:'photos/toast.jpg',label:'Before, not after',credit:''},
  p_hyrox:{src:'photos/hyrox.jpg',label:'HYROX Dublin',credit:'Photo: HYROX / Roxlyfe'},
  p_hyrun:{src:'photos/hyroxrun.jpg',label:'HYROX',credit:'Photo: HYROX / Roxlyfe'},
  p_roll:{src:'photos/roll.jpg',label:'45 minutes before the start',credit:'Photo: Centra'},
  p_yards:{src:'photos/yards.jpg',label:'Western Yards, Co. Galway',credit:'Photo: Galway Trail Running / Run Republic'}
};
''')
sub('// label only', 'tl.to({}, {duration:DUR}, 0);', '')
open('anim.html', 'w').write(s)

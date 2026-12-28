"""One cue card per person: running order, then the stories in full. python3 build-cards.py <png dir>
Text comes from stories-luke.md and stories-second-card.md. Luke must not be shown the second one before recording."""
import html, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); O = sys.argv[1]
CSS = '<!doctype html><meta charset=utf-8><style>@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:400 23px/1.42 Inter,Arial,sans-serif;color:#14181f}main{width:210mm;height:297mm;padding:11mm 14mm;overflow:hidden;page-break-after:always}main:last-child{page-break-after:auto}h1{font-size:34px;margin:0 0 12px;color:#1d4ed8}h2{font-size:18px;color:#1d4ed8;margin:16px 0 4px}p{margin:0 0 13px}.s{background:#14181f;color:#fff;font-weight:700;padding:10px 16px;font-size:26px;margin:16px 0 4px}.n{color:#4a5361;font-size:18px}.i{border:2px dashed #9aa3b0;padding:7px 12px;font-size:20px}</style>'
def page(title, paras, extra=''):
    o = f'<main><h1>{title}</h1>'; stop = False
    for x in paras:
        if x.startswith('What happened'): o += f'<p class=s>STOP. "{x}"</p><p class=n>Nothing else. Wait a second before the guess, and another before the ending.</p>'; stop = True
        elif x.startswith('('): o += f'<p class=i>{html.escape(x[1:-1])}</p>'
        else:
            if stop: o += '<h2>THE ENDING, THEN WHAT TO EAT</h2>'; stop = False
            o += f'<p>{html.escape(x)}</p>'
    return o + extra + '</main>'
L = [x.strip() for x in open(os.path.join(H, 'stories-luke.md')).read().split('\n\n')]; i, k, s = L.index('GAA'), L.index('HYROX'), L.index('SEND US YOURS')
J = [x.strip() for x in open(os.path.join(H, 'stories-second-card.md')).read().split('\n\n')]
send = '<h2>THEN: SEND US YOURS</h2>' + ''.join(f'<p>{html.escape(x)}</p>' for x in L[s + 1:])
open(os.path.join(H, 'luke-card.html'), 'w').write(CSS + page('1. GAA (Jamie guesses)', L[i + 1:k]) + page('3. HYROX (Jamie guesses)', L[k + 1:s], send))
open(os.path.join(H, 'jamie-card.html'), 'w').write(CSS + page('Your story (Luke guesses)', J, '<p class=n>He hasn\'t seen it. Say it your own way if a line doesn\'t suit you. Have a true one of your own ready too: not Dublin, Westport or the carb load week.</p>'))
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:794,height:1123}});for(const n of ['luke','jamie']){await p.goto('file://%s/'+n+'-card.html');
console.log(n,await p.evaluate(()=>[...document.querySelectorAll('main')].map(m=>[m.scrollHeight,m.clientHeight])));await p.pdf({path:'%s/'+n+'-st.pdf',format:'A4',printBackground:true});await p.screenshot({path:'%s/'+n+'-st.png',fullPage:true})}await b.close()})()""" % (H, O, O)
subprocess.run(['node', '-e', js], check=True, cwd=H); subprocess.run(['node', os.path.join(H, 'render-order.js'), O], check=True)
for n in ('luke', 'jamie'): subprocess.run(['pdfunite', os.path.join(H, f'running-order-{n}.pdf'), os.path.join(O, f'{n}-st.pdf'), os.path.join(H, f'{n}-card.pdf')], check=True)

const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});
for(const n of ['luke-card','jamie-card']){await p.goto('file://'+__dirname+'/'+n+'.html');
console.log(n,await p.evaluate(()=>{return [...document.querySelectorAll('main')].map(m=>[m.scrollHeight,m.clientHeight])}));
await p.pdf({path:__dirname+'/'+n+'.pdf',format:'A4',printBackground:true});await p.screenshot({path:process.argv[2]+'/'+n+'.png',fullPage:true});}await b.close()})()

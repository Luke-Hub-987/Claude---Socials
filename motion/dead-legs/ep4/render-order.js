// node render-order.js <png dir>: running order for Luke (his stories on it) and for Jamie (none of Luke's)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:2});
for(const n of ['luke','jamie']){await p.goto('file://'+__dirname+'/running-order.html?'+n);console.log(n,await p.evaluate(()=>{const m=document.querySelector('main');return[m.scrollHeight,m.clientHeight]}));
await p.pdf({path:__dirname+`/running-order-${n}.pdf`,format:'A4',printBackground:true});await p.screenshot({path:process.argv[2]+`/running-order-${n}.png`});}await b.close()})()

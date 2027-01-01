// usage: node render.js <out.png>   Facebook cover in the website's look, 1640x924 (drawn at 2x)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1640,height:924},deviceScaleFactor:2});await p.goto('file://'+__dirname+'/cover.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.c')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.innerText)));await p.screenshot({path:process.argv[2]});await b.close()})()

// studies carousel: node studies.js <work dir> <out dir>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const [w,o]=process.argv.slice(2);(async()=>{fs.copyFileSync(path.join(__dirname,'studies.html'),w+'/studies.html');fs.mkdirSync(o,{recursive:true});
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1.5});await p.goto('file://'+path.resolve(w)+'/studies.html');await p.waitForTimeout(800);let i=0;for(const s of await p.$$('.s'))await s.screenshot({path:`${o}/studies-${++i}.png`});await b.close()})()

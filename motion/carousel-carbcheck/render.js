const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});
for(const [h,dir] of [[1440,'tiktok-3x4'],[1350,'instagram-4x5']]){fs.mkdirSync(path.join(__dirname,dir),{recursive:true});
 await p.setViewportSize({width:1080,height:h});
 for(let n=1;n<=9;n++){await p.goto('file://'+path.join(__dirname,'carousel.html')+`?n=${n}&h=${h}`);await p.waitForTimeout(400);
  await p.screenshot({path:path.join(__dirname,dir,`slide-0${n}.png`)});}}
await b.close();})();

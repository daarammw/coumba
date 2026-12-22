const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/kit.html');await p.waitForTimeout(500);
await p.pdf({path:'/home/user/formation/Kit_Gratuit_Coumba.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});
await p.setViewportSize({width:794,height:1123});
for(const i of [0,3,5]){await p.evaluate(i=>window.scrollTo(0,i*1123),i);await p.screenshot({path:`pg${i}.png`});}
await b.close();})();

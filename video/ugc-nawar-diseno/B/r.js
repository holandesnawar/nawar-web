const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>document.fonts.ready);
for(const id of await p.$$eval('.s',e=>e.map(x=>x.id))){await p.evaluate(i=>document.querySelectorAll('.s').forEach(x=>x.classList.toggle('on',x.id==i)),id);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:__dirname+'/'+id+'.png'})}
await b.close()})()

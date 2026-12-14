const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for (const [w,h,mob] of [[1440,900,false],[390,844,true]]){
const c=await b.newContext({viewport:{width:w,height:h},isMobile:mob,hasTouch:mob,permissions:['clipboard-read','clipboard-write']});
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://127.0.0.1:8801/index.html',{waitUntil:'networkidle'});
const vis=async()=>p.evaluate(()=>[...document.querySelectorAll('.view')].filter(v=>!v.hidden).map(v=>v.id).join());
console.log(w,'start',await vis());
await p.click('.top nav a[data-view=color]');await p.waitForTimeout(300);console.log(' topnav color ->',await vis(),'current',await p.getAttribute('.top nav a[data-view=color]','aria-current'));
await p.click('.top .home');await p.waitForTimeout(300);console.log(' logo ->',await vis());
await p.click('.tile[href="#color"]');await p.waitForTimeout(300);console.log(' tile ->',await vis(),'scrollY',await p.evaluate(()=>scrollY));
if(mob){await p.tap('.view:not([hidden]) .m-menu summary');await p.tap('.view:not([hidden]) .m-menu a[href="#pairs"]');}else{await p.click('.view:not([hidden]) .d-menu a[href="#pairs"]');}
await p.waitForTimeout(500);console.log(' sub ->',await vis(),'pairs top',await p.evaluate(()=>Math.round(document.getElementById('pairs').getBoundingClientRect().top)));
await p.goBack();await p.waitForTimeout(300);await p.goBack();await p.waitForTimeout(300);console.log(' back x2 ->',await vis());
await p.goto('http://127.0.0.1:8801/index.html#sumi');await p.waitForTimeout(500);console.log(' deeplink #sumi ->',await vis());
console.log(' errors',errs);await c.close()}
await b.close();})();
// Every chapter: tile opens it, Next goes on, Previous comes back.
(async()=>{const { chromium } = require('playwright');const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const cur=async()=>{await p.waitForTimeout(250);return p.evaluate(()=>[...document.querySelectorAll('.view')].find(x=>!x.hidden).id)};
await p.goto('http://127.0.0.1:8801/index.html');
for(const v of ['logo','color','type','voice']){await p.click('.tile[href="#'+v+'"]');const a=await cur();
 await p.click('.view:not([hidden]) .pn .next');const n=await cur();await p.goBack();await p.waitForTimeout(250);
 await p.click('.view:not([hidden]) .pn .prev');const pr=await cur();console.log('tile',v,'->',a,'| next ->',n,'| prev ->',pr);await p.click('.top .home');await p.waitForTimeout(250);}
await b.close();})();

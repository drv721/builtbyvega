const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for (const [w,h,mob] of [[1440,900,false],[390,844,true]]){
const c=await b.newContext({viewport:{width:w,height:h},isMobile:mob,hasTouch:mob,permissions:['clipboard-read','clipboard-write']});
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://127.0.0.1:8799/index.html',{waitUntil:'networkidle'});
const vis=async()=>p.evaluate(()=>[...document.querySelectorAll('.view')].filter(v=>!v.hidden).map(v=>v.id).join());
console.log(w,'start',await vis());
await p.click('.top nav a[data-view=color]');await p.waitForTimeout(300);console.log(' topnav color ->',await vis(),'current',await p.getAttribute('.top nav a[data-view=color]','aria-current'));
await p.click('.top .home');await p.waitForTimeout(300);console.log(' logo ->',await vis());
await p.click('.tile[href="#color"]');await p.waitForTimeout(300);console.log(' tile ->',await vis(),'scrollY',await p.evaluate(()=>scrollY));
if(mob){await p.tap('.m-menu summary');await p.tap('.m-menu a[href="#pairs"]');}else{await p.click('.d-menu a[href="#pairs"]');}
await p.waitForTimeout(500);console.log(' sub ->',await vis(),'pairs top',await p.evaluate(()=>Math.round(document.getElementById('pairs').getBoundingClientRect().top)));
await p.goBack();await p.waitForTimeout(300);await p.goBack();await p.waitForTimeout(300);console.log(' back x2 ->',await vis());
await p.goto('http://127.0.0.1:8799/index.html#sumi');await p.waitForTimeout(500);console.log(' deeplink #sumi ->',await vis());
console.log(' errors',errs);await c.close()}
await b.close();})();

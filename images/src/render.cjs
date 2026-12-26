const {chromium}=require(process.env.PW||'playwright-core'),path=require('path');
(async()=>{const b=await chromium.launch({executablePath:process.env.CHROME});try{
await Promise.all([...Array(8).keys()].map(async i=>{const p=await b.newPage({viewport:{width:1080,height:3600}});
await p.goto('file://'+path.join(__dirname,'page.html')+'?i='+i);await p.waitForFunction(()=>document.title==='ready');
const r=await p.evaluate(()=>{const kids=[...document.body.children].map(e=>e.getBoundingClientRect());let bad=[];
for(const e of document.querySelectorAll('.nd,.ask,.ask pre,h1,.brk,li,.miss div'))if(e.scrollWidth>e.clientWidth+1||e.getBoundingClientRect().right>1010)bad.push(e.textContent.slice(0,40));
return {h:document.documentElement.scrollHeight,gaps:kids.slice(1).map((k,j)=>Math.round(k.top-kids[j].bottom)),loop:window.loopFit,bad}});
await p.screenshot({path:path.join(__dirname,'..',`aion-${i+1}.png`)});console.log(i+1,JSON.stringify(r))}))
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})

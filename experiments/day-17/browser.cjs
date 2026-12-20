const fs=require('fs'),assert=require('assert'),path=require('path'),{pathToFileURL}=require('url');
let chromium;try{chromium=require('playwright-core').chromium}catch{chromium=require('../day06-redesign/browser/node_modules/playwright-core').chromium}
const labs=require('./results.json'),url=file=>pathToFileURL(path.join(__dirname,file)).href;
(async()=>{
const browser=await chromium.launch({executablePath:process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe'});
try{
await Promise.all([390,1366].map(async width=>{
const p=await browser.newPage({viewport:{width,height:900},reducedMotion:'reduce'}),errors=[];
p.on('pageerror',e=>errors.push(String(e)));p.on('console',m=>{if(m.type()==='error')errors.push(m.text())});p.setDefaultTimeout(4000);
const check=async()=>{assert.deepStrictEqual(errors,[]);assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&!document.querySelector('svg [r="NaN"]')),width+' overflow')};
await p.goto(url('deliverables/Day-17-Signal-Studio.html'));
await check();assert.equal(await p.getAttribute('#fx','aria-pressed'),'false');
await p.screenshot({path:path.join(__dirname,'cover'+width+'.png'),fullPage:true});await p.click('#fx');
for(let i=0;i<5;i++){
await p.click('[data-track="'+i+'"]');assert.equal(await p.locator('#gallery button:visible').count(),2);await check()
}
await p.click('#all');assert.equal(await p.locator('#gallery button:visible').count(),10);
for(const l of labs){
await p.click('#gallery [data-open="'+l.i+'"]');assert.equal(await p.innerText('#title'),l.name);
for(const i of [0,1,2]){
await p.click('[data-case="'+i+'"]');assert.equal(await p.textContent('pre'),l.source);await check();
for(const step of ['Home','End']){
await p.press('#range',step);
const vals=await p.locator('strong').allTextContents(),r=l.cases[i].rows[step==='Home'?0:95];
assert.deepStrictEqual(vals.map(Number),[r[0],...r.slice(5)])
}}
await p.click('#jump');await p.click('#scene');await p.click('#prev');await p.click('#next');
await p.press('#range','Home');await p.click('#play');await p.waitForFunction(()=>+document.querySelector('#range').value>0);await p.click('#play');
let v=await p.inputValue('#range');await p.waitForTimeout(130);assert.equal(await p.inputValue('#range'),v);
await p.click('#jump');await check();
if([3,5,8].includes(l.i))await p.screenshot({path:path.join(__dirname,'demo'+l.i+'-'+width+'.png'),fullPage:true});
await p.click('#pair button');assert.equal(await p.innerText('#title'),labs[l.i^1].name);await p.click('#back');
console.log('PASS',width,l.slug);
}
if(width===1366)for(const l of labs){
await p.goto(url('labs/'+l.slug+'/demo.html'));await check();
assert.equal(await p.innerText('#title'),l.name);await p.click('summary');
const [d]=await Promise.all([p.waitForEvent('download'),p.click('#save')]);
assert.equal(fs.readFileSync(await d.path(),'utf8'),fs.readFileSync(path.join(__dirname,'labs',l.slug,'rtl.sv'),'utf8'));
await p.click('#pair a');assert.equal(await p.innerText('#title'),labs[l.i^1].name);console.log('PASS source + partner',l.slug)
}
await p.close()
}))
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

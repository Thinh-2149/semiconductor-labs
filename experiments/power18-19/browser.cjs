const fs=require('fs'),assert=require('assert'),path=require('path'),{pathToFileURL}=require('url');
let chromium;try{chromium=require('playwright-core').chromium}catch{chromium=require('../day06-redesign/browser/node_modules/playwright-core').chromium}
const url=file=>pathToFileURL(path.join(__dirname,file)).href;
(async()=>{
const browser=await chromium.launch({executablePath:process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe'});
try{
await Promise.all([390,1366].map(async width=>{
const p=await browser.newPage({viewport:{width,height:890},reducedMotion:'reduce'}),errors=[];
p.on('pageerror',e=>errors.push(String(e)));p.on('console',m=>{if(m.type()==='error')errors.push(m.text())});p.setDefaultTimeout(5000);
const check=async()=>{assert.deepStrictEqual(errors,[]);assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&![...document.querySelectorAll('svg')].some(el=>el.innerHTML.includes('NaN'))),width+' overflow')};
for(const day of [18,19]){
const labs=require('./day'+day+'/data.json');
await p.goto(url('deliverables/Day-'+day+(day===18?'-Power-Path':'-Power-Control')+'.html'));
await check();assert.equal(await p.getAttribute('#fx','aria-pressed'),'false');
await p.screenshot({path:path.join(__dirname,'home'+day+'-'+width+'.png'),fullPage:true});
await p.click('#fx');
for(let i=0;i<5;i++){
await p.click('[data-filter="'+i+'"]');assert.equal(await p.locator('#menu button:visible').count(),2);await check()
}
await p.click('[data-filter="-1"]');assert.equal(await p.locator('#menu button:visible').count(),10);
for(const [j,l] of labs.entries()){
await p.click('#menu [data-open="'+j+'"]');assert.equal(await p.innerText('#name'),l.title);
for(const i of [0,1,2]){
await p.click('[data-case="'+i+'"]');assert.equal(await p.textContent('pre'),day===18?l.cases[i].source:l.source);await check();
for(const step of ['Home','End']){
await p.press('#slider',step);
const row=l.cases[i].rows.at(step==='Home'?0:-1);
const expected=row.map((v,k)=>l.labels[k]+'　'+Number(v.toFixed(3)).toLocaleString('vi-VN',{maximumFractionDigits:3}));
if(day===18&&[4,5,7].includes(j))expected.shift();assert.deepStrictEqual(await p.locator('#values span').allTextContents(),expected)
}}
await p.click('#mark');await p.click('#stage');await p.click('#strip');await p.click('#minus');await p.click('#plus');
await p.press('#slider','Home');await p.click('#go');await p.waitForFunction(()=>+document.querySelector('#slider').value>0);await p.click('#go');
let v=await p.inputValue('#slider');await p.waitForTimeout(135);assert.equal(await p.inputValue('#slider'),v);
await p.click('#mark');await check();
if([0,1,3,6,9].includes(j))await p.screenshot({path:path.join(__dirname,'lab'+l.i+'-'+width+'.png'),fullPage:true});
await p.click('#pair button');assert.equal(await p.innerText('#name'),labs[j^1].title);await p.click('#home');
console.log('PASS',day,width,l.slug);
}
if(width===1366)for(const [j,l] of labs.entries()){
const folder='day'+day+'/'+l.slug+'/';
await p.goto(url(folder+'demo.html'));await check();
assert.equal(await p.innerText('#name'),l.title);await p.click('summary');
const [d]=await Promise.all([p.waitForEvent('download'),p.click('#file')]);
assert.equal(fs.readFileSync(await d.path(),'utf8'),fs.readFileSync(path.join(__dirname,folder,day===18?'2/source.cir':'rtl.sv'),'utf8'));
await p.click('#pair a');assert.equal(await p.innerText('#name'),labs[j^1].title);console.log('PASS source + partner',day,l.slug)
}
}
await p.close()
}))
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

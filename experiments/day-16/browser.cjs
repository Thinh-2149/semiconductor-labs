const fs=require('fs'),assert=require('assert'),path=require('path'),{pathToFileURL}=require('url');
let chromium;try{chromium=require('playwright-core').chromium}catch{chromium=require('../../day06-redesign/browser/node_modules/playwright-core').chromium}
const labs=require('./labs/results.json'),url=file=>pathToFileURL(path.join(__dirname,file)).href;
(async()=>{
const browser=await chromium.launch({executablePath:process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe'});
try{
await Promise.all([390,1366].map(async width=>{
const p=await browser.newPage({viewport:{width,height:900},reducedMotion:'reduce'}),errors=[];
p.on('pageerror',e=>errors.push(String(e)));p.setDefaultTimeout(5000);
const check=async()=>{assert.deepStrictEqual(errors,[]);assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&!document.body.innerHTML.includes('NaN,')&&!document.querySelector('svg [r="NaN"]')),width+' overflow')};
await p.goto(url('index.html'));
await check();
assert.equal(await p.getAttribute('#motion','aria-pressed'),'false');
await p.click('#motion');
await p.screenshot({path:path.join(__dirname,'cover'+width+'.png'),fullPage:true});
for(const l of labs){
await p.click('#atlas [data-id="'+l.id+'"]');assert.equal(await p.innerText('#name'),l.name);
const values=new Set();
for(const i of [0,1,2]){
await p.click('[data-n="'+i+'"]');values.add(await p.innerText('#score'));assert.equal(await p.textContent('pre'),l.cases[i].deck);await check()}
assert.equal(values.size,3);
await p.click('#action');await p.click('#scene');await p.click('#curve');await p.click('#jump');
await p.click('#prev');await p.click('#next');await p.click('#play');
await p.waitForFunction(()=>+document.querySelector('#slider').value>0);await p.click('#play');
let v=await p.inputValue('#slider');await p.waitForTimeout(65);assert.equal(await p.inputValue('#slider'),v);
await p.click('#jump');await check();
if([3,4,9].includes(l.id))await p.screenshot({path:path.join(__dirname,'demo'+l.id+'-'+width+'.png'),fullPage:true});
await p.click('#pair button');assert.equal(await p.innerText('#name'),labs[l.id^1].name);await p.click('#home');
console.log('PASS',width,l.slug);
}
if(width===1366)for(const l of labs){
await p.goto(url(l.slug+'/index.html'));await check();
assert.equal(await p.innerText('#name'),l.name);
await p.click('summary');
const [d]=await Promise.all([p.waitForEvent('download'),p.click('#save')]);
assert.equal(fs.readFileSync(await d.path(),'utf8'),l.cases[1].deck);
await p.click('#pair a');assert.equal(await p.innerText('#name'),labs[l.id^1].name);console.log('PASS source + partner',l.slug)
}
await p.close()
}))
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

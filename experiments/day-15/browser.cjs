const fs=require('fs'),assert=require('assert'),path=require('path'),{pathToFileURL}=require('url');
let chromium;try{chromium=require('playwright-core').chromium}catch{chromium=require('../../day06-redesign/browser/node_modules/playwright-core').chromium}
const labs=require('./studies/results.json'),url=file=>pathToFileURL(path.join(__dirname,file)).href;
(async()=>{
const browser=await chromium.launch({executablePath:process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe'});
try{
await Promise.all([390,1366].map(async width=>{
const p=await browser.newPage({viewport:{width,height:860},reducedMotion:'reduce'}),errors=[];
p.on('pageerror',e=>errors.push(String(e)));p.setDefaultTimeout(4000);
const check=async()=>{assert.deepStrictEqual(errors,[]);assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),width+' overflow '+await p.title())};
await p.goto(url('index.html'));
await check();
assert.equal(await p.getAttribute('#motion','aria-pressed'),'false');
await p.click('#motion');
assert.equal(await p.getAttribute('#motion','aria-pressed'),'true');
await p.screenshot({path:path.join(__dirname,'overview'+width+'.png'),fullPage:true});
for(const l of labs){
await p.click('#catalog [data-open="'+l.id+'"]');assert.equal(await p.innerText('#title'),l.title);
const box=await p.locator('#scope').boundingBox();
await p.mouse.move(box.x+30,box.y+35);await p.mouse.down();
const prev=await p.inputValue('#range');
await p.mouse.move(box.x+box.width-36,box.y+box.height-42,{steps:3});await p.mouse.up();
if(l.id!==8)assert.notEqual(prev,await p.inputValue('#range'));
await p.click('#motion');await p.click('#motion');
const values=new Set();
for(const i of [0,1,2]){
await p.click('[data-case="'+i+'"]');values.add(await p.innerText('#metric'));await check()}
assert.equal(values.size,3);
await p.click('#marks button:last-child');await p.press('#range','Home');await p.click('#play');
await p.waitForFunction(()=>+document.querySelector('#range').value>0);await p.click('#play');
let v=await p.inputValue('#range');await p.waitForTimeout(55);assert.equal(await p.inputValue('#range'),v);
await p.click('#pair button');assert.equal(await p.innerText('#title'),labs[l.id^1].title);await p.click('#back');
console.log('PASS',width,l.slug);
}
if(width===1366)for(const l of labs){
await p.goto(url(l.slug+'/index.html'));
assert.equal(await p.innerText('#title'),l.title);await check();
const [d]=await Promise.all([p.waitForEvent('download'),p.click('[data-source]')]);
assert.equal(fs.readFileSync(await d.path(),'utf8'),l.cases[0].deck);
await p.click('#pair a');assert.equal(await p.innerText('#title'),labs[l.id^1].title);console.log('PASS source + partner',l.slug)
}
await p.close()
}))
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

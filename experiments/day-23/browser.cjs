const fs=require('fs'),assert=require('assert'),path=require('path'),{pathToFileURL}=require('url')
let chromium;try{chromium=require('playwright-core').chromium}catch{chromium=require('../day06-redesign/browser/node_modules/playwright-core').chromium}
;(async()=>{
const browser=await chromium.launch({executablePath:process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe'})
try{
const labs=JSON.parse(fs.readFileSync('data.json')),url=f=>pathToFileURL(path.resolve(f)).href,errors=[]
await Promise.all([1366,390].map(async width=>{
const p=await browser.newPage({viewport:{width,height:900},reducedMotion:width===390?'reduce':'no-preference',deviceScaleFactor:.6})
p.setDefaultTimeout(5000);p.on('pageerror',e=>{errors.push(e.message);console.error(e.message)})
await p.goto(url('deliverables/Day-23-Wafer-Sort.html'))
await p.click('#wafer');await p.waitForSelector('#stage');assert.equal(await p.textContent('h2'),'Hotspot')
await p.click('nav a');await p.waitForSelector('.tile')
let fits=()=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)
assert(await fits());await p.screenshot({path:'home'+width+'.png',fullPage:true})
for(let [i,l] of labs.entries()){
await p.locator('.tile').nth(i).click()
await p.waitForSelector('#stage');assert.equal(await p.textContent('h2'),l.title)
assert(await fits(),l.title)
if(width===1366){assert((await p.innerText('#play')).includes('Pause'));await p.click('#play')}
assert((await p.innerText('#play')).includes('Play'))
let address=()=>p.inputValue('#seek'),frozen=await address()
await p.waitForTimeout(150);assert.equal(frozen,await address())
await p.click('#play');await p.waitForFunction(j=>document.querySelector('#seek').value!==j,frozen);await p.click('#play')
await p.screenshot({path:'lab'+i+'-'+width+'.png',fullPage:true})
for(let [k,c] of l.cases.entries()){
await p.locator('.cfg').nth(k).click()
let check=async()=>{let j=+await address();assert.equal(await p.textContent('#v1'),String(c.rows[j][4]));assert(await fits())}
assert(await p.evaluate(({rows,i})=>{
let input=document.querySelector('#seek')
for(let n=0;n<256;n++){input.value=n;input.dispatchEvent(new Event('input'))
let [s,b,r,u,v,q]=rows[n]
if(document.querySelector('#v0').textContent!==(i==3?u.toString(2).padStart(4,'0'):String(u))||document.querySelector('#v1').textContent!==String(v)||document.querySelector('#v2').textContent!==(q?'Yes':'No'))return false}
return true},{rows:c.rows,i}))
await check();await p.click('#jump');await check();assert.equal(await p.textContent('#v2'),'Yes')
await p.click('#next');await p.click('#prev');await check()
await p.focus('#seek')
for(let [key,j] of [['Home',0],['End',255]]){await p.keyboard.press(key);assert.equal(await address(),j);await check()}
let rect=await p.locator('#stage').boundingBox()
let [x,y]=[[460,200],[210,130],[320,280],[427,556],[215,245],[826,185],[631,104],[425,511],[695,185],[410,270]][i]
await p.locator('#stage').click({position:{x:rect.width*x/900,y:rect.height*y/600}})
await check()
}
await p.click('#pair');await p.waitForFunction(v=>document.querySelector('h2')?.textContent===v,labs[i^1].title)
await p.click('nav a');await p.waitForSelector('.tile')
console.log('PASS',width,l.title)
}
if(width===1366)for(let [i,l] of labs.entries()){
let dir='labs/'+l.slug
await p.goto(url(dir+'/index.html'));assert.equal(await p.textContent('h2'),l.title)
let [download]=await Promise.all([p.waitForEvent('download'),p.click('#rtl')])
assert(fs.readFileSync(await download.path()).equals(fs.readFileSync(dir+'/rtl.sv')))
console.log('PASS standalone + RTL download',dir)
}
await p.close()
}))
assert.deepEqual(errors,[]);console.log('PASS Chrome 20 viewport checks + 10 standalone downloads')
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

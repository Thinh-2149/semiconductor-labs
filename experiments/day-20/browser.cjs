const fs=require('fs'),assert=require('assert'),path=require('path'),{pathToFileURL}=require('url'); let chromium;try{chromium=require('playwright-core').chromium}catch{chromium=require('../day06-redesign/browser/node_modules/playwright-core').chromium}
;(async()=>{
const browser=await chromium.launch({executablePath:process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe'})
try{
const labs=JSON.parse(fs.readFileSync('data.json')),url=f=>pathToFileURL(path.resolve(f)).href,errors=[]
for(let width of [1366,390]){
const p=await browser.newPage({viewport:{width,height:900},reducedMotion:width===390?'reduce':'no-preference',deviceScaleFactor:.6})
p.setDefaultTimeout(3000);p.on('pageerror',e=>errors.push(e.message))
await p.goto(url('deliverables/Day-20-Signal-Atlas.html'))
let fits=()=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)
assert(await fits());await p.screenshot({path:'home'+width+'.png',fullPage:true})
for(let [i,l] of labs.entries()){
await p.locator('.card').nth(i).click()
await p.waitForSelector('#cv');assert.equal(await p.textContent('h2'),l.name)
assert(await fits(),l.name)
if(width===1366){assert((await p.innerText('#motion')).includes('Pause'));await p.click('#motion')}
assert((await p.innerText('#motion')).includes('Play'))
const frame=()=>p.evaluate(()=>document.querySelector('canvas').toDataURL())
let frozen=await frame();await p.waitForTimeout(60);assert(frozen===await frame())
await p.click('#motion');await p.waitForTimeout(135);assert(frozen!==await frame(),l.name);await p.click('#motion')
for(let [k,c] of l.cases.entries()){
await p.locator('.case').nth(k).click()
assert.equal(await p.inputValue('#seek'),c.mark)
assert.equal(await p.innerText('#db'),c.data[c.mark][0].toFixed(2)+' dB')
assert.equal(await p.innerText('#ph'),c.data[c.mark][1].toFixed(1)+'°')
assert.equal(decodeURIComponent((await p.getAttribute('#src','href')).split(',')[1]),c.deck)
}
await p.click('#next');await p.click('#prev');await p.focus('#seek')
for(let [key,j] of [['Home',0],['End',700]]){await p.keyboard.press(key);assert.equal(await p.inputValue('#seek'),j);assert(await fits())}
let rect=await p.locator('#cv').boundingBox(); await p.locator('#cv').click({position:{x:rect.width*.31,y:rect.height*.55}})
assert((await p.inputValue('#seek'))!=700,l.name)
await p.click('#jump')
if([6,8,9].includes(i))await p.screenshot({path:'lab'+i+'-'+width+'.png',fullPage:true})
await p.click('#pair');await p.waitForFunction(v=>document.querySelector('h2')?.textContent===v,labs[i^1].name)
await p.click('nav a');await p.waitForSelector('.card')
console.log('PASS',width,l.name)
}
if(width===1366)for(let [i,l] of labs.entries()){
let dir=l.name.toLowerCase().replaceAll(' ','-')
await p.goto(url(dir+'/index.html'));assert.equal(await p.textContent('h2'),l.name)
let [download]=await Promise.all([p.waitForEvent('download'),p.click('#src')])
assert(fs.readFileSync(await download.path()).equals(fs.readFileSync(dir+'/'+l.cases[1].value+'/source.cir')))
console.log('PASS standalone + download',dir)
}
await p.close()
}
assert.deepEqual(errors,[]);console.log('PASS Chrome 20 viewport checks + 10 standalone downloads')
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

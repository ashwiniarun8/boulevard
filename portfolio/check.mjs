import {chromium} from 'playwright-core'
import assert from 'node:assert/strict'
import {pathToFileURL,fileURLToPath} from 'node:url'
import {readFileSync} from 'node:fs'
const b=await chromium.launch({channel:'chrome',headless:true})
try {
for(const width of [1280,390,820]){
const p=await b.newPage({viewport:{width,height:850},reducedMotion:width===820?'reduce':'no-preference'})
const errors=[]
p.on('pageerror',e=>errors.push(e.message))
p.on('requestfailed',r=>{if(r.resourceType()!=='media') errors.push(r.url())})
const built=process.env.CHECK_BUILD==='1'
await p.goto(pathToFileURL(process.cwd()+(built?'/dist':'')+'/index.html').href)
await p.evaluate(()=>document.fonts.ready)
assert(await p.evaluate(()=>document.fonts.check('16px M')&&document.fonts.check('16px B')&&!!window.gsap))
const film=p.locator('#film')
if(width!==820){
 assert(await film.isVisible())
 if(width===1280)await p.waitForTimeout(8320)
 else await p.keyboard.press('Escape')
}
assert(!await film.isVisible())
await p.click('#replay')
await p.waitForTimeout(180)
assert(await p.evaluate(()=>music.paused))
await p.click('#sound')
await p.waitForFunction(()=>!music.paused && music.currentTime>0,null,{timeout:2000})
await p.click('#skip')
assert(await p.evaluate(()=>music.paused))
await p.click('nav .aboutLink')
assert((await p.locator('#about').innerText()).includes("Hey! I'm Ashwini Arunkumar"))
await p.evaluate(()=>window.scrollTo(0,0))
await p.screenshot({path:'/private/tmp/bhome'+width+'.png',fullPage:true})
for(let i=0;i<2;i++){
 const c=p.locator('.card').nth(i)
 await c.scrollIntoViewIfNeeded()
 if(!i)await c.press('Enter');else await c.click()
 await p.locator('dialog').waitFor({timeout:2500})
 await p.waitForTimeout(600)
 assert.equal(await p.locator('dialog h2').textContent(),['The Art of Chance','A Matter of Time'][i])
 const links=await p.locator('dialog a').evaluateAll(as=>as.map(a=>a.href))
 assert(links.length>=4)
 for(const link of links.filter(l=>l.startsWith('file:'))){
   const file=fileURLToPath(link)
   if(built)assert(file.startsWith(process.cwd()+'/dist/'))
   const bytes=readFileSync(file)
   if(file.endsWith('.zip'))assert.equal(bytes.toString('ascii',0,2),'PK')
   if(file.endsWith('.pdf'))assert.equal(bytes.toString('ascii',0,4),'%PDF')
   if(file.endsWith('.ipynb'))assert(JSON.parse(bytes).cells.length>1)
   if(file.endsWith('.html')){
     const report=await b.newPage()
     await report.goto(link)
     assert(await report.evaluate(()=>Array.from(document.images).every(im=>im.naturalWidth>0)))
     assert.equal(await report.locator('img').count(),i?5:4)
     await report.close()
   }
 }
 if(!i)await p.keyboard.press('Escape');else await p.click('#close')
 await p.locator('dialog').waitFor({state:'hidden',timeout:2000})
 assert(await c.evaluate(el=>el===document.activeElement))
}
await p.reload()
assert(!await film.isVisible())
assert.deepEqual(errors,[])
console.log(width,'passed')
}
} finally {await b.close()}

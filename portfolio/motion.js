const $=s=>document.querySelector(s), film=$('#film'), dialog=$('dialog'), main=$('main')
const reduce=matchMedia('(prefers-reduced-motion: reduce)')
const suits=['heart','diamond','club','spade']
function symbol(parent,id,k,x,y,w,c,r){
 parent.insertAdjacentHTML('beforeend',`<svg id="${id}" class="s" viewBox="0 0 100 100" aria-hidden="true" style="--x:${x}%;--y:${y}%;--w:${w};--c:${c};--r:${r}deg"><use href="#${suits[k]}"/></svg>`)
}
const hero=$('.hero')
symbol(hero,'left',2,6,62,'46vw','#090910',-24)
symbol(hero,'right',3,86,47,'48vw','#124487',23)
symbol(hero,'bright',1,86,48,'29vw','#60dfe2',23)
symbol(hero,'shadow',1,84,50,'29vw','#071836',23)
const series=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('')
const titles=['The Art of Chance','A Matter of Time']
const subjects=['Applied Mathematics','Data Science']
const subtitles=['Probability Simulations and the Law of Large Numbers','Predictive Analytics Using Survival Analysis']
function face(j,back){
 const ink=j?'#60dfe2':'#fff0ce', paper='#fff0ce'
 const label=(x,y,s,n,f='B',color=paper)=>`<text text-anchor="middle" x="${x}" y="${y}" fill="${color}" font-size="${n}" font-family="${f}">${s}</text>`
 const icon=j?`<path d="M116 111H284L126 309H274Z" fill="${ink}"/><path d="M149 145H251L200 210Z" fill="#124487"/><path fill="#e62740" d="M139 302L200 267L261 302Z"/><path d="M100 106H300M100 315H300" stroke="${paper}" stroke-width="8"/><path d="M200 213V273" stroke="ivory" stroke-width="4" stroke-dasharray="4 6"/>`:
 `<use href="#spade" transform="translate(78 90) scale(2.44)" fill="#090910"/><g transform="rotate(19 200 212)"><rect x="152" y="164" width="96" height="96" fill="${paper}"/>${[-1,0,1].map(i=>`<circle cx="${200+i*28}" cy="${212+i*28}" r="9"/>`).join('')}<circle cx="228" cy="184" r="9"/><circle cx="172" cy="240" r="9"/></g>`
 const front=`${label(200,80,subjects[j].toUpperCase(),17,'monospace',ink)}
 <g fill="${j?'#124487':'#870e21'}">${series(36,i=>`<path transform="rotate(${i*10} 200 211)" d="M200 202L195 89H205Z"/>`)}</g>${icon}
 ${label(200,383,j?'A MATTER':'THE ART',49)}
 <g font-style="italic">${label(200,453,j?'of Time':'of Chance',63,'B',ink)}</g>
 <path stroke="${ink}" d="M85 480H315"/>${label(200,511,'TURN CARD  ↻',18,'monospace')}`
 const rear=`<use href="#${j?'spade':'diamond'}" transform="translate(160 109) scale(.8)" fill="${ink}"/>
 <g font-style="italic">${label(200,264,j?'A Matter':'The Art',55)}${label(200,326,j?'of Time':'of Chance',58)}</g>
 ${label(200,392,j?'Predictive Analytics':'Probability Simulations',18,'M')}
 ${label(200,421,j?'Using Survival Analysis':'and the Law of Large Numbers',18,'M')}`
 return `<span aria-hidden="true" class="face ${back?'back':''}"><svg fill="#ce142d" viewBox="0 0 400 570">
 ${[9,15,42].map(i=>`<rect x="${i}" y="${i}" width="${400-2*i}" height="${570-2*i}" rx="9" fill="none" stroke="${ink}" stroke-width="1.6"/>`).join('')}
 ${series(2,q=>`<g transform="rotate(${180*q} 200 285)">${label(29,53,'0'+(j+1),19)}
 ${series(12,i=>`<use href="#${suits[i%4]}" transform="translate(22 ${69+i*38}) scale(.13)" fill="${ink}"/>`)}
 ${label(200,34,'✦   ✦   ✦   ✦   ✦   ✦   ✦',16,'serif',ink)}</g>`)}
 ${back?rear:front}</svg></span>`
}
const chapters=[
 [['Coin flips & convergence','100,000 fair flips produced a head proportion of 0.50225. The theoretical probability is 0.5.'],
 ['Birthday collisions','At 23 people, 30,000 simulated groups gave a probability of 0.50893 against 0.50730 under the uniform 365-day model.'],
 ['Monte Carlo π','78,573 of 100,000 sampled points fell inside the quarter circle. Four times this fraction gives 3.14292.'],
 ['Monty Hall','Switching won 66,640 of 100,000 games under the informed host rules. Staying won 33,360.']],
 [['METABRIC and cohort selection','1,978 breast cancer records met the endpoint criteria out of 2,509 records.'],
 ['Exploratory analysis','1,144 deaths and 834 right-censored observations contributed to the analysis.'],
 ['Kaplan–Meier and log-rank test','At 60 months, estimated overall survival was 78.00% (95% CI 76.09–79.78%). The ER group comparison gave p = 0.03229.'],
 ['Cox regression and diagnostics','Among 1,833 complete cases, diagnostics flagged departures from proportional hazards for ER status, age and positive node burden.'],
 ['Interpretation and limitations','These observational associations cannot establish causation. This investigation is not a clinical prediction tool.']]]
let active, timer, motion, closing=false
function expand(j){
 const rect=active.getBoundingClientRect(), root=active.getAttribute('href').replace('REPORT.html','')
 const slug=root.split('/').at(-2)
 const source=document.documentElement.dataset.build==='static' ? root+'submission.zip' : '../submissions/v2/VITMAS-'+slug+'.zip'
 const github=document.documentElement.dataset.public==='true' ? '<a href="https://github.com/ashwiniarun8/boulevard/tree/main/projects/'+slug+'">GitHub source ↗</a>' : ''
 dialog.className=j?'blue':''
 $('#content').innerHTML=`<div class="art">${face(j,true)}</div><span class="label">0${j+1} / ${subjects[j]}</span>
 <h2 id="heading">${titles[j]}</h2><p>${subtitles[j]}</p>
 ${chapters[j].map(([title,text])=>`<details><summary>${title}</summary><p>${text}</p></details>`).join('')}
 <a href="${root}REPORT.html">Academic report ↗</a><a href="${root}REPORT.pdf">PDF ↗</a><a href="${root}notebooks/Investigation.ipynb" download>Research notebook ↓</a><a href="${source}" download="VITMAS-${slug}.zip">Source &amp; results ↓</a>${github}
 <p>Developed as part of my VITMAS ${subjects[j]} submission.</p>`
 dialog.showModal();dialog.scrollTop=0
 document.body.style.overflow='hidden'
 const inset=`inset(${rect.top}px ${innerWidth-rect.right}px ${innerHeight-rect.bottom}px ${rect.left}px round 12px)`
 if(!reduce.matches && window.gsap)motion=gsap.fromTo(dialog,{clipPath:inset},{clipPath:'inset(0px 0px 0px 0px round 0px)',duration:.5,ease:'power3.inOut'})
}
function restore(){
 clearTimeout(timer);dialog.close();dialog.style.clipPath=''
 document.body.style.overflow=''
 active.classList.remove('chosen');active.focus({preventScroll:true});active=null;closing=false;motion=null
}
function closeCard(){
 if(!active||closing)return
 closing=true
 if(motion&&!reduce.matches&&motion.progress()>0)motion.eventCallback('onReverseComplete',restore).reverse()
 else restore()
}
dialog.oncancel=e=>{e.preventDefault();closeCard()}
$('#close').onclick=closeCard
document.querySelectorAll('.card').forEach((card,j)=>{
 card.innerHTML=`<span class="inner">${face(j,false)}${face(j,true)}</span>`
 card.onkeydown=e=>{if(e.key===' '){e.preventDefault();card.click()}}
 card.onclick=e=>{
  if(e.metaKey||e.ctrlKey)return
  e.preventDefault()
  if(active)return
  active=card;card.classList.add('chosen')
  timer=setTimeout(()=>expand(j),reduce.matches?0:910)
 }
})
let intro,watch
const music=new Audio('boulevard.mp3')
music.volume=.34
function mute(){
 music.pause()
 $('#sound').textContent='SOUND OFF'
 $('#sound').setAttribute('aria-pressed','false')
}
$('#sound').onclick=async()=>{
 if(!music.paused)return mute()
 music.currentTime=0
 try{
  await music.play()
  $('#sound').textContent='SOUND ON'
  $('#sound').setAttribute('aria-pressed','true')
 }catch{mute()}
}
music.onended=mute
function finish(){
 clearTimeout(watch);intro?.kill();film.hidden=true;main.inert=false
 document.body.style.overflow=''
 mute()
 try{localStorage.setItem('boulevard-seen','1')}catch{}
 $('#replay').focus({preventScroll:true})
}
$('#skip').onclick=finish
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'){
  if(!film.hidden)finish()
  else if(active&&!dialog.open)closeCard()
 }
})
reduce.onchange=()=>{if(!film.hidden)finish()}
function start(){
 if(active)return
 window.scrollTo(0,0)
 film.hidden=false;main.inert=true;document.body.style.overflow='hidden'
 $('#skip').focus({preventScroll:true})
 watch=setTimeout(finish,9500)
 const mobile=innerWidth<700
 const t=intro=gsap.timeline({onComplete:finish})
 t.set('#film',{backgroundColor:'#ce142d',opacity:1})
 .set('#cut,.credit,#title,#edge',{opacity:0})
 .set('.s:not(.hero .s)',{clearProps:'transform'})
 .set('#clubIn,#spadeIn,#diamondIn,#heartIn',{opacity:1})
 if(reduce.matches){
  t.set('#film',{backgroundColor:'#071836'}).set('#cut,#title',{opacity:1,clearProps:'transform,clipPath'}).set('#clubIn,#spadeIn,#diamondIn,#heartIn',{opacity:0})
  .to({},{duration:2})
  return
 }
 t.to('#film .ghost',{rotation:'+=105',xPercent:32,yPercent:-34,duration:6,ease:'none'},0)
 .fromTo('#heartIn',{x:'-50vw',rotation:-26},{x:'10vw',rotation:32,duration:2.8},0)
 .fromTo('#diamondIn',{y:'-100vh',rotation:41},{y:0,rotation:-19,duration:1.7},.86)
 .fromTo('#clubIn',{x:'85vw',rotation:60},{x:0,rotation:-35,duration:1.4},1.88)
 .fromTo('#spadeIn',{y:'-105vh',rotation:-60},{y:0,rotation:25,duration:1.35},2.08)
 .to('#heartIn,#clubIn',{scale:1.48,duration:1.2},2.6)
 .fromTo('.credit',{opacity:1,clipPath:'inset(49.99% 0%)'},{clipPath:'inset(0% 0%)',duration:.38},3.26)
 .to('.credit',{clipPath:'inset(0% 0% 0% 100%)',duration:.34},4.46)
 .to('#film',{backgroundColor:'#071836',duration:.3},4.55)
 .to('#film .ghost,#heartIn,#diamondIn,#clubIn,#spadeIn',{opacity:0,duration:.48},4.55)
 .fromTo('#cut',{opacity:1,x:'-100vw'},{x:0,duration:1.25},4.6)
 .fromTo('#edge',{opacity:1,x:'-94vw',rotation:10},{x:'115vw',rotation:130,duration:2},4.55)
 .fromTo('#title',{opacity:1,x:0,y:0,scale:1,clipPath:'inset(0% 100% 0% 0%)'},{clipPath:'inset(0% 0% 0% 0%)',duration:1.25},4.95)
 .to('#title',{scale:parseFloat(getComputedStyle($('.logo')).fontSize)/(.17*innerWidth),x:$('.logo').getBoundingClientRect().left+$('.logo').offsetWidth/2-innerWidth/2,y:$('nav').offsetHeight/2-innerHeight/2,duration:.78,ease:'power3.inOut'},7.07)
 .to('#film',{opacity:0,duration:.38},7.62)

}
if(window.gsap){
 const size=innerWidth<700?'83vw':'47vmax'
 suits.forEach((_,i)=>{
  symbol(film,'shade'+i,i,[4,77,53,20][i],[30,88,2,100][i],size,'#770d26',i*22)
  $('#shade'+i).classList.add('ghost')
  symbol(film,['heartIn','diamondIn','clubIn','spadeIn'][i],i,[19,65,91,6][i],[46,53,82,10][i],size,'#090910',0)
 })
 symbol(film,'edge',3,50,50,'90vmax','#60dfe2',21)
 $('#replay').hidden=false;$('#replay').onclick=start
 let seen=false
 try{seen=!!localStorage.getItem('boulevard-seen')}catch{}
 if(!seen&&!location.hash&&!reduce.matches)start()
}

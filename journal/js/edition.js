// Use the journal’s Eastern calendar date, including across daylight-saving changes.
function editionDay(now=new Date()){
 const parts=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',year:'numeric',month:'numeric',day:'numeric'}).formatToParts(now)
 const date=Object.fromEntries(parts.map(x=>[x.type,+x.value]))
 return Math.floor((Date.UTC(date.year,date.month-1,date.day)-Date.UTC(2026,11,14))/86400000)
}
const cycle=(a,w=0)=>a[((w%a.length)+a.length)%a.length]
const featuredStories=[18,67,13,63,11,72,29,68,5,62,4,64,22,52,33,57,36,59,26,32]
function issue(day=editionDay()){
 const pool=featuredStories.filter(i=>A[i]&&images[i])
 const count=Math.min(4,pool.length)
 const leads=Array.from({length:count},(_,n)=>cycle(pool,day+Math.floor(n*pool.length/count)))
 const picked=new Set([...leads,45,69,73])
 function take(a,n,offset=day){
  const v=[]
  for(let k=0;k<a.length&&v.length<n;k++){
   const i=cycle(a,k+offset*n)
   if(!picked.has(i)){v.push(i);picked.add(i)}
  }
  return v
 }
 const companions={18:17,67:68,13:12,11:6,22:8,29:15,72:70}
 const slides=leads.map(i=>{
  const related=order.filter(j=>A[j].series===A[i].series)
  if(companions[i]!=null)related.unshift(companions[i])
  return {lead:i,r:take(related,1,0)[0]}
 })
 const [c1,c2]=take([67,68,63,64,57,59,52,66,62,50,61,53,65,47,46,54,56,55,49,51,60,48,58].filter(i=>!A[i].travel),2)
 const [u1,u2]=take([11,6,44,43,13,10,4,3,29,26,36,22,5,16,21,19,42,41,8,7,12,34,28,35,32,30,2,0,14,37,20,9,18,17,1,39,23,15,24,25,27,31,33,38,40],2)
 const travel=take([63,57,70,4,52,64,72,60,3,11,68,6,59,62,67],1)[0]
 const roll=(a,count)=>Array.from({length:count},(_,j)=>cycle(a,day*count+j))
 const voices=roll([33,18,10,28,16,...allIds(S).filter(j=>![33,18,10,28,16].includes(j))],5)
 const f=allIds(V).filter(i=>!V[i].vertical&&!V[i].unknown&&i>3&&V[i].topic!=='new')
 const vids=roll([81,6,38,3,...f.filter(i=>![81,6,38].includes(i))],4)
 const shorts=roll([117,118,121,124,130,...allIds(V).filter(i=>V[i].vertical&&![117,118,121,124,130].includes(i))],5)
 const world=[72,70,71]
 const worldStories=world.map((_,n)=>cycle(world,day+n)).filter(i=>!picked.has(i))
 const series=[roll(order.filter(i=>i<46&&!picked.has(i)),3),roll(order.filter(i=>i>45&&i<69&&!A[i].travel&&!picked.has(i)&&!(cn&&splitsOf(i).length&&!keepsCard(i))),3),worldStories]
 return {slides,c1,c2,u1,u2,travel,voices,vids,shorts,series}
}
// Captions describe the photograph, which may have been taken outside the host city.
const leadPhotos={
 18:['Venetian Causeway, Miami','迈阿密，威尼斯堤道','race'],
 67:['At the foot of the Potala Palace, Lhasa','拉萨，布达拉宫脚下','Arsenan'],
 13:['Crossing the river at the Chicago Marathon','芝加哥马拉松，跑过河上的铁桥','MaraFoto'],
 63:['Boats on the Li River, Guilin','桂林，漓江上的游船','Arsenan'],
 11:['On the road to Denali, Alaska','阿拉斯加，去迪纳利的路上','Arsenan'],
 72:['Mexico City Marathon','墨西哥城马拉松赛道','race'],
 29:['Louisiana Marathon, Baton Rouge','巴吞鲁日，路易斯安那马拉松','race'],
 68:['Chaka Salt Lake, Qinghai','青海，茶卡盐湖','Arsenan'],
 5:['A water stop in Indianapolis','印第安纳波利斯，赛道旁的补给站','Arsenan'],
 62:['A spectator cheering in Xiangyang','襄阳，赛道边加油的观众','Arsenan'],
 4:['The Bay Bridge, San Francisco','旧金山，海湾大桥','Arsenan'],
 64:['Dawn on the Tseung Kwan O Bridge, Hong Kong','香港，清晨的将军澳跨湾大桥','Arsenan'],
 22:['Back in downtown Louisville','跑回路易斯维尔市中心','race'],
 52:['The stretching area at the Lanzhou Marathon','兰州马拉松，场馆里的拉伸区',''],
 33:['A gravel road near El Dorado, Kansas','堪萨斯，埃尔多拉多附近的砂石路','Arsenan'],
 57:['At the Summer Palace, Beijing','北京，颐和园','Arsenan'],
 36:['Mile 5 in Buckeye, Arizona','亚利桑那州巴克艾，第 5 英里','Arsenan'],
 59:['The start of the West Lake Half Marathon, Hangzhou','杭州，西湖半马起点','Shijie Vision','世杰视界'],
 26:['On the course in Grand Rapids, Michigan','密歇根州，大急流城的赛道','Arsenan'],
 32:['Crossing the bridge in Fargo, North Dakota','北达科他州，法戈的桥上','Arsenan']
}
function leadPicture(i,eager){
 const info=leadPhotos[i]
 const caption=info?tr(info[0],info[1]):place(i)
 const source=info?.[2]
 const byline=source==='race'?tr('Official race photo','赛事官方摄影'):source?tr('Photo by '+source,(info[3]||source)+' 摄'):''
 return `<figure class="lead-photo">${heroimg(i,caption,'heroimage','',eager)}<figcaption><span>${esc(caption)}</span>${byline?'<span>'+esc(byline)+'</span>':''}</figcaption></figure>`
}
function leadSlide({lead:i,r},index){
 const a=A[i],city=esc(place(i))
 const target=a.s!=null?'script/'+a.s:'voice/race-'+i
 const video=cn?storyBiliLink(i,true):a.v==null?'':vlink(a.v,ico('play',17)+'Watch the '+city+' race <small>'+esc(V[a.v].duration)+'</small>')
 return `<div class="lead-slide"${index?' inert aria-hidden="true"':''}>
 ${link('story/'+i,`<h1>${cardTitle(i)}</h1>${leadPicture(i,index===0)}`)}
 <p>${esc(cn?a.desc:a.deck)}</p>
 <div class="related">${video}${link(target,ico('mic')+tr('Read the voiceover','读口播稿'))}${statsLink(i)}</div>
 ${r==null?'':textStory(r,r===17?'My other Florida marathon had a photo stop at Disney World':headline(r),label('Related','延伸阅读'))}
 </div>`
}
function leadBlock({slides}){
 if(!slides.length)return ''
 const pause=tr('Pause slideshow','暂停轮播')
 const dots=slides.map((_,i)=>{
  const name=tr('Show story '+(i+1)+' of '+slides.length,'查看第 '+(i+1)+' 篇，共 '+slides.length+' 篇')
  return `<button type="button" data-lead-index="${i}" aria-label="${name}" title="${name}"${i===0?' aria-current="true"':''}></button>`
 }).join('')
 const controls=slides.length>1?`<div class="lead-controls" role="group" aria-label="${tr('Slideshow controls','轮播控制')}">
 <button type="button" data-lead-action="toggle" aria-label="${pause}" title="${pause}"><span aria-hidden="true"></span></button>${dots}
 <span class="lead-count" aria-atomic="true"></span></div>`:''
 return `<section class="lead lead-carousel" aria-label="${tr('Featured race stories','精选跑记')}" aria-roledescription="${tr('carousel','轮播')}">
 <div class="lead-track">${controls}${slides.map(leadSlide).join('')}</div></section>`
}
function startLeadCarousel(root){
 if(!root)return
 const slides=[...root.querySelectorAll('.lead-slide')]
 if(slides.length<2)return
 const toggle=root.querySelector('[data-lead-action="toggle"]'),count=root.querySelector('.lead-count')
 const dots=[...root.querySelectorAll('[data-lead-index]')]
 const track=root.querySelector('.lead-track'),motion=matchMedia('(prefers-reduced-motion: reduce)')
 let index=0,paused=motion.matches,hover=false,timer
 function schedule(){
  clearTimeout(timer)
  if(!paused&&!hover&&!document.hidden)timer=setTimeout(()=>show(index+1),7000)
 }
 function show(next){
  slides[index].inert=true
  slides[index].setAttribute('aria-hidden','true')
  index=(next+slides.length)%slides.length
  slides[index].inert=false
  slides[index].removeAttribute('aria-hidden')
  for(const [i,dot] of dots.entries()){
   if(i===index)dot.setAttribute('aria-current','true')
   else dot.removeAttribute('aria-current')
  }
  count.textContent=tr('Story '+(index+1)+' of '+slides.length,'第 '+(index+1)+' 篇，共 '+slides.length+' 篇')
  schedule()
 }
 function setPaused(value){
  paused=value
  toggle.dataset.paused=String(paused)
  toggle.title=paused?tr('Play slideshow','播放轮播'):tr('Pause slideshow','暂停轮播')
  toggle.setAttribute('aria-label',toggle.title)
  count.setAttribute('aria-live',paused?'polite':'off')
  schedule()
 }
 function step(direction){setPaused(true);show(index+direction)}
 root.onclick=e=>{
  const button=e.target.closest('.lead-controls button')
  if(!button)return
  if(button===toggle)setPaused(!paused)
  else {setPaused(true);show(Number(button.dataset.leadIndex))}
 }
 root.onkeydown=e=>{
  if(e.altKey||e.ctrlKey||e.metaKey)return
  if(e.key!=='ArrowLeft'&&e.key!=='ArrowRight')return
  e.preventDefault()
  const fromStory=e.target.closest('.lead-slide')
  step(e.key==='ArrowRight'?1:-1)
  if(fromStory)slides[index].querySelector('a')?.focus({preventScroll:true})
  else if(e.target.hasAttribute('data-lead-index'))dots[index].focus({preventScroll:true})
 }
 root.onfocusin=e=>{if(e.target.closest('.lead-slide')||e.target.matches(':focus-visible'))setPaused(true)}
 track.onpointerenter=e=>{if(e.pointerType==='mouse'){hover=true;schedule()}}
 track.onpointerleave=()=>{hover=false;schedule()}
 let start=null
 track.ontouchstart=e=>{
  const t=e.touches[0]
  start=e.touches.length===1&&!e.target.closest('.lead-controls')?[t.clientX,t.clientY]:null
 }
 track.ontouchcancel=()=>{start=null}
 track.addEventListener('touchend',e=>{
  if(!start)return
  const t=e.changedTouches[0],dx=t.clientX-start[0],dy=t.clientY-start[1]
  start=null
  if(Math.abs(dx)<45||Math.abs(dx)<1.5*Math.abs(dy))return
  e.preventDefault()
  step(dx<0?1:-1)
 },{passive:false})
 const onMotion=()=>{if(motion.matches)setPaused(true)}
 motion.addEventListener('change',onMotion)
 document.addEventListener('visibilitychange',schedule)
 setPaused(paused)
 return ()=>{
  clearTimeout(timer)
  document.removeEventListener('visibilitychange',schedule)
  motion.removeEventListener('change',onMotion)
 }
}
function leftBlock({c1,c2,u1,u2}){
 return `<section class="leftcol">
 ${tile(c1)}${textStory(c2,c2===68?'I brought salt from Chaka Lake to the start line in Xining':headline(c2),cn?'':label('RunCN','中国跑记'))}
 <div class="break"></div>
 ${tile(u1,u1,u1===11?'No northern lights, just miles of Alaskan daylight':headline(u1))}
 ${textStory(u2,u2===6?'At the Honolulu Marathon, nobody gets left behind':headline(u2))}
 </section>`
}

// Pacific-centred running atlas. Every dot is projected from the same coordinates as the city index.
function atlasRegions(){
 return [
  ['chn',tr('China','中国'),'map/cn'],['usa',tr('United States','美国'),'map/us'],
  ...['ita','tha','sgp','mex'].map(key=>{
    const i=G.dots.findIndex(d=>d.key===key)
    return [key,pair(G.dots[i].region),'map/world/'+i]
  })
 ]
}
const atlasCaption=()=>tr('Illustrated map · China and the U.S. enlarged','跑步足迹示意图 · 中美区域放大')
function atlasLegend(){
 return '<div class="atlas-legend">'+atlasRegions().map(([code,name,url])=>link(url,`<i style="background:var(--pac-${code})"></i>${!cn&&code==='usa'?'<span class="us-full">United States</span><span class="us-short">U.S.</span>':name}${ico('right',14)}`)).join('')+'</div>'
}
// Simplified shorelines for the lake district, in the atlas projection.
function atlasLakes(){
 const lakes=[
 [[-92.1,46.7],[-90.5,47.7],[-89.6,48],[-88.4,48.6],[-86.5,48.8],[-84.9,47.9],[-84.6,46.5],[-85.9,46.8],[-87.5,46.6],[-88.4,46.9],[-87.8,47.5],[-89,47],[-90.5,46.6],[-90.9,46.9]],
 [[-84.6,45.9],[-86.6,45.8],[-87.2,45.3],[-87.8,44.7],[-87,45.1],[-87.7,43.8],[-87.9,43],[-87.5,41.8],[-87,41.7],[-86.2,43],[-86.5,44],[-86,44.9],[-85.6,45.2],[-85.5,44.9],[-85.1,45.6]],
 [[-84.6,45.9],[-83,46.2],[-81.6,46],[-80,45],[-80.2,44.5],[-81.1,45.1],[-81.9,43.2],[-82.5,43],[-82.7,43.9],[-83.9,43.7],[-83.3,44.4],[-83.4,45.2]],
 [[-83.3,41.8],[-82.6,41.5],[-81.55,41.6],[-79,42.7],[-79,42.9],[-81,42.6],[-82.7,42]],
 [[-79.8,43.3],[-79,43.2],[-77.6,43.3],[-76.2,43.6],[-76.4,44.1],[-78.1,44],[-79.3,43.7]]
 ]
 return '<path class="lake" stroke-width=".72" stroke="#678089" stroke-linejoin="round" d="'+lakes.map(r=>'M'+r.map(p=>pacificPoint(...p).map(x=>+x.toFixed(1)).join(' ')).join(' ')+'Z').join('')+'"/>'
}
function atlasTools(original){
 const modes=['map/world','map/world/original']
 const controls=`<div class="zoom-controls"><button data-action="zminus" aria-label="${tr('Zoom out','缩小')}">−</button><button data-action="zreset" aria-label="${tr('Reset zoom','重置缩放')}">100%</button><button data-action="zplus" aria-label="${tr('Zoom in','放大')}">+</button></div>`
 return `<div class="zoom-tools atlas-tools"><div class="atlas-switch">${modes.map((m,i)=>`<a href="${pathFor(m)}" ${i===+original?'aria-current="page"':''}>${i?tr('Original atlas','原版世界图'):tr('Running atlas','跑旅手绘图')}</a>`).join('')}</div>${original?'':controls}</div>`
}
function atlasBlock(selected=-1){
 return `<div class="atlas-holder"><div class="map-viewport"><div data-area="world" data-atlas="pacific" class="map-space">${pacificMap(false,selected)}</div></div>
 <div class="atlas-tip" role="tooltip" hidden></div><div class="atlas-nearby" hidden></div></div>
 <div class="atlas-note"><span>${atlasCaption()}</span><span>${tr('Select a red dot to explore a city.','点红点，查看这座城市的跑记和视频。')}</span></div>${atlasLegend()}`
}
function pacificMap(compact=false,selected=-1){
 const prefix=compact?'miniPacific':'fullPacific'
 const regions=atlasRegions()
 const describe=k=>[...new Set([pair(G.dots[k].city),pair(G.dots[k].region)])].join(' · ')
 const cityXY=G.dots.map(d=>pacificPoint(...d.geo).map(x=>+x.toFixed(1)))
 const base=pacificBase().replace(/<path data-country="([a-z]{3})"[^>]*\/>/g,(path,code)=>{
    const info=regions.find(([k])=>k===code)
    if(!info||compact)return path
    const extra=path.includes('data-region=')
    return `<a class="atlas-country" ${extra?'tabindex="-1"':''} href="${pathFor(info[2])}" aria-label="${info[1]}">${path}</a>`
 })
 const linework=atlasBorders.map((path,i)=>`<path d="${path}" fill="none" stroke="${i?'#7e4d22':'#105e5a'}" stroke-opacity=".59" stroke-width="${compact?1.2:.95}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 .95"/>`).join('')
 const mark=(k)=>{
    const [x,y]=cityXY[k],d=G.dots[k], active=k===selected
    const r=active?7.8:compact?5.4:4.9
    const pin=`<circle cx="${x}" cy="${y}" r="${r+4}" fill="${active?'#101c39':'#ef4c35'}" opacity="${active?.82:.23}"/><circle class="pac-pin" cx="${x}" cy="${y}" r="${r}" fill="#f44834" stroke="white" stroke-width="${active?2.4:1.45}"/>`
    if(compact)return pin
    const title=esc(describe(k))
    return `<a class="atlas-pin" href="${pathFor('map/world/'+k)}" data-dot="${k}" aria-label="${title}" ${active?'aria-current="location"':''}><circle cx="${x}" cy="${y}" r="10" fill="transparent"/>${pin}</a>`
 }
 const text=(x,y,name,size,cls='',extra='')=>`<text class="${cls}" x="${x}" y="${y}" font-size="${size}" ${extra}>${name}</text>`
 const ocean=`<defs><path id="${prefix}Arc" d="M591 264 Q665 209 746 264"/></defs>
 <text class="ocean" font-size="${cn?25:19}"><textPath startOffset="50%" href="#${prefix}Arc">${tr('PACIFIC','太 平 洋')}</textPath></text>
 ${cn?'':text(667,265,'OCEAN',16,'ocean')}`
 const bigNames=text(337,205,tr('CHINA','中国'),compact?35:31,'name cn-name')+text(809,165,tr('U.S.A.','美国'),compact?34:29,'name us-name')
 const extra=compact?'':[
  text(341,90,tr('ASIA','亚  洲'),22,'continent'),text(889,92,tr('CANADA','加拿大'),20,'continent'),
  text(130,294,tr('AFRICA','非 洲'),22,'continent'),text(546,463,tr('AUSTRALIA','澳大利亚'),18,'continent'),
  text(336,449,tr('INDIAN OCEAN','印度洋'),17,'ocean'),text(841,434,tr('SOUTH PACIFIC','南太平洋'),18,'ocean'),
  text(677,41,tr('Alaska','阿拉斯加'),16,'detail'),text(678,322,tr('Hawaii','夏威夷'),16,'detail'),
  '<path class="province-leader" d="M520 282l17 -11h16" stroke="#3d505a" fill="none"/>',
  text(580,277,tr('Taiwan','台湾'),16,'detail province-name')
 ].join('')
 const places=compact?'':[['ita',69,137],['tha',342,350],['sgp',353,397],['mex',830,353]].map(([key,x,y])=>{
    const k=G.dots.findIndex(d=>d.key===key),[px,py]=cityXY[k]
    return `<path d="M${px} ${py} L${x+12} ${y+(y>py?-12:6)}" stroke="#30434b" fill="none" stroke-width="1.15"/>`+text(x,y,pair(G.dots[k].city),21,'detail city-name')
 }).join('')
 const compass=`<g class="atlas-compass" transform="translate(${compact?'130 445':'93 467'})" fill="none" stroke="#334c5a" stroke-linejoin="round">
 <circle r="25" stroke-width="1.35"/><circle r="21.4" stroke-width=".65"/>
 <path d="M0 -32L6 -6 30 0 6 6 0 32 -6 6 -30 0 -6 -6Z" fill="#fff9e7" stroke-width="1.1"/>
 <path d="M0 -32L6 -6 0 0Z" fill="#e34b31" stroke="#e34b31"/>
 <path d="M30 0L6 6 0 0ZM0 32L-6 6 0 0ZM-30 0L-6 -6 0 0Z" fill="#364e5e"/><circle r="2.5" fill="#364e5e"/>
 ${text(0,-38,'N',19)}${compact?'':text(42,6,'E',15)+text(-42,6,'W',15)+text(0,49,'S',15)}</g>`
 const ordered=G.dots.map((d,i)=>i).sort((a,b)=>(a===selected)-(b===selected))
 return `<svg xmlns="http://www.w3.org/2000/svg" class="pacific ${compact?'pacific-mini':'pacific-full'}" viewBox="0 0 1200 560" preserveAspectRatio="xMidYMid meet" ${compact?'aria-hidden="true"':`role="group" aria-label="${atlasCaption()}"`}>
 ${base}<g class="atlas-ink" pointer-events="none">${compact?'':linework}${atlasLakes()}${compact?'':extra+ocean+places+bigNames+compass}</g>
 ${compact?'':'<g>'+ordered.map(mark).join('')+'</g>'}</svg>`
}
function setupAtlas(box){
 const holder=box.closest('.atlas-holder'),tip=holder.querySelector('.atlas-tip'), popup=holder.querySelector('.atlas-nearby')
 const pins=Array.from(box.querySelectorAll('.atlas-pin'))
 const close=()=>{tip.hidden=popup.hidden=true}
 const pinBox=pin=>pin.querySelector('.pac-pin').getBoundingClientRect()
 function move(el,pin){
   const ref=holder.getBoundingClientRect(), r=pinBox(pin)
   const x=r.left-ref.left+r.width/2, y=r.top-ref.top+r.height/2
   el.hidden=false
   el.style.left=Math.max(4,Math.min(ref.width-el.offsetWidth-4,x-el.offsetWidth/2))+'px'
   const top=y-el.offsetHeight-13
   el.style.top=(top<1?Math.max(3,Math.min(y+14,ref.height-el.offsetHeight-3)):top)+'px'
 }
 function label(e){
   const pin=e.target.closest('.atlas-pin')
   if(!pin||!popup.hidden||e.pointerType==='touch'){tip.hidden=true;return}
   tip.textContent=pin.getAttribute('aria-label')
   move(tip,pin)
 }
 box.addEventListener('pointerover',label)
 box.addEventListener('focusin',label)
 box.addEventListener('pointerleave',()=>tip.hidden=true)
 box.addEventListener('focusout',()=>tip.hidden=true)
 holder.querySelector('.map-viewport').addEventListener('scroll',close)
 holder.addEventListener('keydown',e=>{if(e.key==='Escape')close()})
 holder.addEventListener('click',e=>{
   close()
   const pin=e.target.closest('.atlas-pin')
   if(!pin||!e.detail||e.ctrlKey||e.metaKey||e.shiftKey)return
   const point=pinBox(pin)
   const nearby=pins.map(p=>{
     const r=pinBox(p)
     return [p,Math.hypot(r.left+r.width/2-e.clientX,r.top+r.height/2-e.clientY)]
   }).filter(([p,d])=>p===pin||d<Math.max(point.width*.94,e.pointerType==='touch'?12:6)).sort((a,b)=>a[1]-b[1])
   if(nearby.length<2)return
   e.preventDefault()
   popup.innerHTML=`<div>${tr('Choose a city','选择城市')}<button type="button" aria-label="${tr('Close','关闭')}">${ico('close',18)}</button></div>`+nearby.map(([p])=>link('map/world/'+p.dataset.dot,esc(p.getAttribute('aria-label')))).join('')
   move(popup,pin)
   popup.scrollTop=0
 })
}

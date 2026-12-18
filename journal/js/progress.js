const raceMetrics=()=>{
 const us=new Set(G.dots.filter(x=>x.area===0).map(d=>d.key)).size
 const china=new Set(G.dots.filter(x=>x.area===1).map(d=>d.key)).size
 const world=new Set(G.dots.map(d=>d.area===2?d.key:d.area)).size
 return {
 us:{title:'Run50',done:us,goal:50,label:tr('U.S. states','美国 50 州'),line:tr('Marathons across the United States','美国 50 州马拉松')},
 cn:{title:'RunCN',done:china,goal:34,label:tr('Province-level regions','中国省级地区'),line:tr('31 stops across China','中国跑旅 · 31 站')},
 world:{title:'RunWorld',done:world,goal:195,label:tr('Countries and race cities','国家与跑步城市'),line:tr(G.dots.length+' race cities around the world','全球 '+G.dots.length+' 座跑步城市')}
 }
}
function badgeIcon(name){
 return `<svg width="19" height="19" viewBox="0 0 20 20" aria-hidden="true">${{done:'<circle cx="10" cy="10" r="9" fill="currentColor"/><path fill="none" stroke="#fff" stroke-width="2" d="M6 10l3 3 5-6"/>',pin:'<path fill="currentColor" fill-rule="evenodd" d="M10 20S3 12 3 8a7 7 0 1 1 14 0c0 4-7 12-7 12m0-9a3 3 0 1 0 0-6 3 3 0 0 0 0 6"/>',left:'<g stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none"><rect x="2" y="3.5" width="16" height="14" rx="2"/><path d="M2 8h16M6 2v3m8-3v3m-7 7 2 2 4-4"/></g>'}[name]}</svg>`
}
function scorePanel(){
 const m=raceMetrics()
 function card(k){
  const t=m[k],w=k==='world'
  const first=w?tr(' countries',' 个国家'):tr(' done',k==='us'?' 州已跑':' 地区已跑')
  const second=w?G.dots.length+tr(' cities',' 座城市'):(t.goal-t.done)+tr(' to go',k==='us'?' 州待跑':' 地区待跑')
  return link('map/'+k,`<div class="mini-atlas">${w?pacificMap(true):statsGraphic(k)}</div>
   <div class="milestones"><span>${badgeIcon('done')}${t.done}${first}</span><span>${badgeIcon(w?'pin':'left')}${second}</span></div>
   <div class="map-caption"><div><h3>${t.title}${ico("right",18)}</h3><p>${t.label}</p></div><b>${t.done}<span>/</span><small>${t.goal}</small></b></div>`, 'scorecard sc-'+k)
 }
 return `<div class="scoreboard">
 ${card('world')}
 <div class="meters">${areaNames.map(k=>{
  const t=m[k]
  return link('map/'+k,`<div class="mrow"><div><b>${t.title} ${ico('right',15)}</b><p>${t.line}</p></div><strong>${t.done}/${t.goal}</strong></div>
  <div class="meter"><span style="width:${100*t.done/t.goal}%"></span></div>`,'mitem sc-'+k)
 }).join('')}</div>${card('us')}${card('cn')}</div>`
}
function mapHome(){
 return `<section class="wrap below">${bar(tr('My running map','跑步足迹'),'map/pair',tr('Interactive maps','互动地图'))}${scorePanel()}</section>`
}
function originalMapsBlock(){
 return `<section class="wrap below map-home"><div class="bar"><h2>${link('map',tr('Interactive race maps','互动地图')+ico('right',19))}</h2>${pairOptions()}</div>${mapPair()}</section>`
}
function mapTools(i){
 if(i===2)return ''
 return `<div class="zoom-tools"><div class="map-switch">${['updated','original'].map((kind,k)=>`<button data-action="map-data" data-kind="${kind}" aria-pressed="${footprints===kind}">${k?tr('Original map','原版足迹'):tr('Latest map','最新足迹')}</button>`).join('')}</div>
 <div class="zoom-controls"><button data-action="zminus" aria-label="${tr('Zoom out','缩小')}">−</button><button data-action="zreset" aria-label="${tr('Reset zoom','重置缩放')}">100%</button><button data-action="zplus" aria-label="${tr('Zoom in','放大')}">+</button></div></div>`
}
let footprints='updated',mag=1
function changeFootprint(kind){
 footprints=kind
 $$('[data-action="map-data"]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.kind===kind)))
 $$('.map-space:not([data-area=world])').forEach(insertMap)
}
function mapMagnify(act){
 const frame=$('.map-viewport')
 const old=mag,inner=frame.querySelector('.map-space')
 if(old===1)frame.style.height=frame.clientHeight+'px'
 const step=inner.dataset.atlas&&matchMedia('(max-width:700px)').matches?.5:.25
 mag=act==='zplus'?Math.min(3,mag+step):act==='zminus'?Math.max(1,mag-step):1
 inner.classList.toggle('is-zoomed',mag>=2)
 const x=(frame.scrollLeft+frame.clientWidth/2)/old,y=(frame.scrollTop+frame.clientHeight/2)/old
 inner.style.width=100*mag+'%'
 const embed=frame.querySelector('iframe')
 if(embed)embed.style.maxWidth='100%'
 frame.closest('.atlas-holder')?.querySelectorAll('.atlas-nearby,.atlas-tip').forEach(el=>el.hidden=true)
 if(mag===1)frame.style.height='auto'
 $('[data-action=zreset]').textContent=Math.round(mag*100)+'%'
 requestAnimationFrame(()=>requestAnimationFrame(()=>{
  frame.scrollTo(x*mag-frame.clientWidth/2,y*mag-frame.clientHeight/2)
 }))
}

function sectionMeter(){
 const k=({run50:'us',runcn:'cn',runworld:'world'})[route]
 if(!k)return ''
 const t=raceMetrics()[k]
 return link('map/'+k,`<b>${t.label}</b><span class="meter"><span style="width:${100*t.done/t.goal}%"></span></span>
 <strong>${t.done}/${t.goal}</strong><span class="progress-link">${tr('Explore map','查看地图')}${ico('arrow')}</span>`,'mini-score sc-'+k)
}

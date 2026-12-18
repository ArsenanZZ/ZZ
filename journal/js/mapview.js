const areaNames=['us','cn','world']
const mapView=()=>Math.max(0,areaNames.indexOf(param.split('/')[0]))
let cnMapStyle='paired'
try{if(localStorage.getItem('zz-china-style')==='original')cnMapStyle='original'}catch{}
function switchMap(){
 return `<div class="map-switch" role="group" aria-label="${tr('China map style','中国地图样式')}"><span>${tr('China','中国地图')}</span>${['paired','original'].map((k,j)=>`<button data-action="map-style" data-style="${k}" aria-pressed="${cnMapStyle===k}">${j?tr('Original','原版'):tr('Matching US style','手绘风')}</button>`).join('')}</div>`
}
function pairOptions(){
 return `<div class="pair-options"><div class="map-switch">${['updated','original'].map((mode,i)=>`<button data-action="map-data" data-kind="${mode}" aria-pressed="${footprints===mode}">${i?tr('Original map','原版足迹'):tr('Latest map','最新足迹')}</button>`).join('')}</div>${switchMap()}</div>`
}
function mapPair(){
 return `<div class="map-pair">${areaNames.slice(0,2).map((area,j)=>`<div><div class="map-space" data-area="${area}"></div>${link('map/'+area,(j?tr('Explore China','查看中国足迹'):tr('Explore the US','查看美国足迹'))+ico('arrow',17),'map-go')}</div>`).join('')}</div>`
}
function mapHeader(){
 return `${titlebar(dirs().map,param&&param!=='pair'&&mapView()===1?switchMap():'')}
 ${tabs([['map',tr('Overview','总览')],['map/us',tr('United States','美国')],['map/cn',tr('China','中国')],['map/world',tr('World','世界')]],param&&param!=='pair'?'map/'+areaNames[mapView()]:'map')}`
}
function maps(){
 const i=mapView(),s=param.split('/')[1]
 const idx=s?Number(s):-1,d=G.dots[idx],original=i===2&&s==='original'
 const items=G.dots.map((d,k)=>[k,d]).filter(([,dot])=>i===2||dot.area===i).reverse()
 const stat=[tr('40 of 50 states','跑过 40 / 50 州'),tr('31 stops in 22 regions','31 站 · 22 个省级地区'),tr('76 cities across 6 countries','6 个国家 · 76 座城市')][i]
 const note=tr('The original maps show the places recorded at the time. The city index also includes recent stories and films.','原图保留了制作时的足迹。城市目录另收录了后来发布的跑记和视频。')
 if(!param||param==='pair')return `<div class="wrap inside">${mapHeader()}${scorePanel()}<div class="below"><div class="bar"><h2>${tr("Interactive maps","互动地图")}</h2>${pairOptions()}</div>${mapPair()}</div><p class="credit">${note}</p>
 <div class="below">${bar(tr('World running map','世界跑步地图'),'map/world',tr('City index','城市目录'))}${atlasTools(false)}${atlasBlock()}</div></div>`
 const mapContent=i===2&&!original?atlasBlock(idx):`<div class="map-viewport"><div class="map-space" data-area="${areaNames[i]}"></div></div>`
 return `<div class="wrap inside">${mapHeader()}
 <section class="mapping ${i===2&&!d?'world-wide':''}">
 <div>${i===2?atlasTools(original):mapTools(i)}${original?'<p class="credit" style="margin-bottom:14px">'+note+'</p>':''}${mapContent}<p class="credit">
 ${i===0?tr('The Tulsa and Biloxi films document states 39 and 40.','塔尔萨和比洛克西的视频记录了第 39 州和第 40 州。'):''}</p></div>
 <aside><div class="index-count">${stat}</div>${d?`<div class="chosen">${link('map/'+areaNames[i],ico('back')+tr('Cities','城市目录'))}<h2>${pair(d.city)}</h2>${pair(d.region)}${d.area===0?' · #'+d.n:''}
 ${d.ids.map((id,j)=>typeof id==='string'?vcard(+id.slice(1)):j===0?archiveCard(id):textStory(id)).join('')}
 ${d.ids.filter(id=>A[id]?.v!=null).map(id=>vlink(A[id].v,ico('play',15)+esc(vtitle(A[id].v)),'textlink')).join('')}</div>`:`<input id="cities" type="search" placeholder="${tr('Find a city or region','查找城市或地区')}" aria-label="${tr('Search map','搜索地图')}">
 <div class="cities">${items.map(([k,t])=>link('map/'+areaNames[i]+'/'+k,`<span>${pair(t.city)}</span><small>${pair(t.region)} ${ico('right',12)}</small>`,'city')).join('')}<p id="noCity" hidden>${tr('No matching cities','未找到城市')}</p></div>`}</aside></section></div>`
}
function mapClick(url,id,area){
 if(Number.isInteger(id)&&A[id]){visitPage('story/'+id);return}
 const u=new URL(url)
 if(u.origin!==ROOT)return
 if(/^#film\/(0|2)$/.test(u.hash)){movie(Number(u.hash.slice(6)));return}
 const series={'#run50-series':'run50','#runcn-series':'runcn','#runworld-series':'runworld'}
 if(Object.hasOwn(series,u.hash)){visitPage(series[u.hash]);return}
 if(u.pathname.endsWith('running-map.html')){
   const target='map/'+area
   if(location.pathname===pathFor(target)&&area!=='world')mapMagnify('zplus')
   else visitPage(target)
   return
 }
 window.open(u.href,'_blank','noopener')
}
function insertMap(container){
 if(container.dataset.atlas){setupAtlas(container);return}
 const area=container.dataset.area
 const loaded=mountOriginalMap(container,area,cn?'zh':'en',(href,id)=>mapClick(href,id,area),'light',area==='cn'?cnMapStyle:'original',area==='world'?'original':footprints)
 if(area!=='world')loaded.then(frame=>{
   if(!frame)return
   const sync=()=>{
     const doc=frame.contentDocument
     if(!doc||!doc.querySelector('.map-window'))return
     const style=doc.createElement('style')
     style.textContent='.map-foot b{color:#9a5b0d!important}.run-map-card{background:#fff!important}'+(frame.closest('.map-pair')?'@media(min-width:470px) and (max-width:650px){.run-map-card>div:first-child p{min-height:50px}}':'')
     doc.head.append(style)
   }
   frame.addEventListener('load',sync,{once:true})
   sync()
 })
}
function refreshChina(style){
 cnMapStyle=style
 try{localStorage.setItem('zz-china-style',style)}catch{}
 $$('[data-action="map-style"]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.style===style)))
 $$('.map-space[data-area="cn"]').forEach(insertMap)
}
function startMap(){
 if(param==='pair'&&route==='map')requestAnimationFrame(()=>$('.pair-options')?.closest('.bar').scrollIntoView({block:'start'}))
 mag=1
 $$('.map-space').forEach(insertMap)
 const input=$('#cities')
 if(input)input.oninput=()=>{
   let count=0
   $$('.city').forEach(a=>{
     const d=G.dots[+a.dataset.route.split('/').pop()]
     a.hidden=!match([d.city,d.region],input.value)
     if(!a.hidden)count++
   })
   $('#noCity').hidden=!!count
 }
 if($('.chosen')&&matchMedia('(max-width:900px)').matches)requestAnimationFrame(()=>$('.chosen')?.scrollIntoView({block:'start'}))
}

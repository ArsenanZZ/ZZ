const areaNames=['us','cn','world']
const mapView=()=>Math.max(0,areaNames.indexOf(param.split('/')[0]))
function mapPair(){
 return `<div class="map-pair">${areaNames.slice(0,2).map((area,j)=>`<div><div class="map-space" data-area="${area}"></div>${link('map/'+area,(j?tr('Explore China','查看中国足迹'):tr('Explore the US','查看美国足迹'))+ico('arrow',17),'map-go')}</div>`).join('')}</div>`
}
function mapHeader(){
 return `${titlebar(dirs().map)}
 ${tabs([['map',tr('Overview','总览')],['map/us',tr('United States','美国')],['map/cn',tr('China','中国')],['map/world',tr('World','世界')]],param&&param!=='pair'?'map/'+areaNames[mapView()]:'map')}`
}
function mapVideoCard(i){
 if(!cn)return vcard(i)
 const video=biliMatch(i)
 return video?biliCard(video):biliChannel('阿森男的 B 站主页'+ico('external',14),'textlink')
}
function mapStoryVideo(i){
 if(!cn)return vlink(i,ico('play',15)+esc(vtitle(i)),'textlink')
 const video=biliMatch(i)
 return video?biliLink(video,ico('play',15)+esc(video.title),'textlink'):''
}
function maps(){
 const i=mapView(),s=param.split('/')[1]
 const idx=s?Number(s):-1,d=G.dots[idx]
 const items=G.dots.map((d,k)=>[k,d]).filter(([,dot])=>i===2||dot.area===i&&!dot.half).reverse()
 const stat=[tr('40 of 50 states','跑过 40 / 50 州'),tr('23 races in 17 regions','23 场 · 17 个省级地区'),tr('76 cities across 6 countries','6 个国家 · 76 座城市')][i]
 if(!param||param==='pair')return `<div class="wrap inside">${mapHeader()}${scorePanel()}<div class="below" id="regional-maps"><div class="bar"><h2>${tr("Interactive maps","互动地图")}</h2></div>${mapPair()}</div>
 <div class="below">${bar(tr('World running map','世界跑步地图'),'map/world',tr('City index','城市目录'))}${mapTools(true)}${atlasBlock()}</div></div>`
 const mapContent=i===2?atlasBlock(idx):`<div class="map-viewport"><div class="map-space" data-area="${areaNames[i]}"></div></div>`
 return `<div class="wrap inside">${mapHeader()}
 <section class="mapping ${i===2&&!d?'world-wide':''}">
 <div>${mapTools(i===2)}${mapContent}${i===0?'<p class="credit">'+tr('The Tulsa and Biloxi films document states 39 and 40.','塔尔萨和比洛克西的视频记录了第 39 州和第 40 州。')+'</p>':''}</div>
 <aside id="map-cities"><div class="index-count">${stat}</div>${d?`<div class="chosen">${link('map/'+areaNames[i],ico('back')+tr('Cities','城市目录'))}<h2>${pair(d.city)}</h2>${pair(d.region)}${d.area===0?' · #'+d.n:''}
 ${d.ids.map((id,j)=>cn&&splitsOf(id).some(s=>s.dot===idx)?splitsOf(id).filter(s=>s.dot===idx).map(s=>splitCard(s)).join('')+(keepsCard(id)?textStory(id):''):typeof id==='string'?mapVideoCard(+id.slice(1)):j===0?archiveCard(id):textStory(id)).join('')}
 ${d.ids.filter(id=>A[id]?.v!=null).map(id=>mapStoryVideo(A[id].v)).join('')}</div>`:`<input id="cities" type="search" placeholder="${tr('Find a city or region','查找城市或地区')}" aria-label="${tr('Search map','搜索地图')}">
 <div class="cities">${items.map(([k,t])=>link('map/'+areaNames[i]+'/'+k,`<span>${pair(t.city)}</span><small>${pair(t.region)} ${ico('right',12)}</small>`,'city')).join('')}<p id="noCity" hidden>${tr('No matching cities','未找到城市')}</p></div>`}</aside></section></div>`
}
function mapClick(url,id,area){
 if(Number.isInteger(id)&&A[id]){visitPage('story/'+id);return}
 const u=new URL(url)
 if(u.origin!==ROOT)return
 if(/^#film\/(0|2)$/.test(u.hash)){
   const i=Number(u.hash.slice(6))
   if(!cn||biliMatch(i))movie(i)
   else{
     const city=G.dots.findIndex(d=>d.ids.includes('v'+i))
     visitPage(city<0?'map/'+area:'map/'+area+'/'+city)
   }
   return
 }
 const series={'#run50-series':'run50','#runcn-series':'runcn','#travel-series':'life','#runworld-series':'runworld'}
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
 mountFootprintMap(container,area,cn?'zh':'en',(href,id)=>mapClick(href,id,area),'light').then(frame=>{
   if(!frame)return
   const sync=()=>{
     const doc=frame.contentDocument
     if(!doc||!doc.querySelector('.map-window'))return
     const style=doc.createElement('style')
     style.textContent='.map-foot b{color:#9a5b0d!important}.run-map-card{background:#fff!important}'
     doc.head.append(style)
   }
   frame.addEventListener('load',sync,{once:true})
   sync()
 })
}
function startMap(){
 if(param==='pair'&&route==='map')requestAnimationFrame(()=>$('#regional-maps')?.scrollIntoView({block:'start'}))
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

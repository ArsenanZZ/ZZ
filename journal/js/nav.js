function biliPlay(v){
 if(!v||!biliById.has(v.bvid))return
 const d=$('#player')
 d.className=biliVertical(v)===true?'vertical':'wide'
 const watch=biliUrl(v)
 d.innerHTML=`<div class="dhead">${biliIcon} 哔哩哔哩 · ${biliName} ${iconBtn('closevid','close','关闭')}</div>
 <iframe title="${esc(v.title)}" src="https://player.bilibili.com/player.html?bvid=${v.bvid}&amp;autoplay=1" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>
 <h2>${esc(v.title)}</h2>${ext(watch,'在哔哩哔哩打开 '+ico('external',15),'direct')}`
 d.showModal()
}
function movie(i){
 if(cn){biliPlay(biliMatch(i));return}
 const d=$('#player'),v=V[i]
 if(!v)return
 d.className=v.vertical?'vertical':'wide'
 const local=location.protocol==='file:'
 d.innerHTML=`<div class="dhead">${yt} ArsenanRunRun ${iconBtn('closevid','close',tr('Close','关闭'))}</div>
 ${local?ext(vurl(i),heroimg('v'+i,'',v.vertical?'portrait'+(!v.short?' cropped as34':''):'',`<span class="bigplay">${ico('play',32)}</span>`),'ytpreview'):`<iframe title="${esc(vtitle(i))}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" src="https://www.youtube-nocookie.com/embed/${v.id}?autoplay=1&playsinline=1&rel=0" allowfullscreen></iframe>`}
 <h2>${esc(vtitle(i))}</h2>${ext(vurl(i),tr('Watch on YouTube','去 YouTube 观看')+ico('external',15),'direct')}`
 d.showModal()
}
const panel=$('#panel')
function closePanel(){panel.hidden=true;panel.innerHTML='';document.body.classList.remove('locked')}
function openPanel(search){
 const same=!panel.hidden&&!!$('#search')===search
 closePanel();if(same)return
 panel.hidden=false
 document.body.classList.add('locked')
 panel.innerHTML=`<div class="wrap panelinner">${iconBtn('closepanel','close',tr('Close','关闭'))}${search?`<input type="search" id="search" placeholder="${tr('Search stories, places and videos','搜索跑记、地点、视频和口播')}" aria-label="${tr('Search','搜索')}"><div id="matches"></div>`:`<div class="menulist">${Object.entries(dirs()).map(([k,t])=>link(k,t+ico('right',17))).join('')}${cn?biliChannel(biliIcon+' 哔哩哔哩 · '+biliName+' '+ico('external',14),'bili-channel'):ext(YT,yt+' ArsenanRunRun '+ico('external',14))}${journalAnalytics.settingsButton()}</div>`}</div>`
 if(search){$('#search').focus();$('#search').oninput=e=>showSearch(e.target.value);showSearch('')}
 else panel.querySelector('a')?.focus()
}
function match(it,q){
 const simplify=x=>String(x).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f’']/g,'')
 return simplify(q).trim().split(/\s+/).every(w=>simplify(it).includes(w))
}
function showSearch(q){
 const results=[]
 for(const s of freshStories)if(match([s.title,s.en?.title,s.series],q))results.push(newsCard(s,true))
 for(const i of order){
   const a=A[i]
   if(cn&&splitsOf(i).length){for(const s of splitsOf(i))if(match([s.title,s.city,s.desc,a.series],q))results.push(splitCard(s,true));if(!keepsCard(i))continue}
   if(match([a.t,a.zhTitle,a.region,a.city,a.terms,a.series,a.desc],q))results.push(link('story/'+i,(cn?'':label(a.series,a.series))+esc(headline(i)),'textlink'))
 }
 if(cn){
  for(const v of biliVideos)if(match(v.title,q))results.push(biliLink(v,label('Video','视频')+esc(v.title),'textlink'))
 }else V.forEach((v,i)=>{if(match([v.title,special[i]],q))results.push(vlink(i,label('Video','视频')+esc(vtitle(i)),'textlink'))})
 results.push(...voiceSearch(q))
 groups.flatMap(g=>g[2]).forEach(([en,zh,p])=>{if(match([en,zh],q))results.push(ext(ROOT+'/'+p,label('Others','其他')+tr(en,zh),'textlink'))})
 $('#matches').innerHTML=(q?`<p>${results.length} ${tr('results','条结果')}</p>`:`<p>${tr('Explore','推荐阅读')}</p>`)+(results.length?results.slice(0,q?results.length:6).join(''):tr('Try a city or a different spelling.','换个城市名或关键词试试。'))
}
let stopStoryComments,stopLeadCarousel,listWatch
const pageStep=()=>route==='vertical'?10:12
const screens={home,stories:archive,run50:archive,runcn:archive,runworld:archive,watch,vertical:watch,life,voice:voices,others,maps,map:maps,reading}
function growList(){
 listWatch?.disconnect();listWatch=null
 const end=$('.listend')
 if(!end)return
 const add=()=>{
  page+=pageStep()
  const next=document.createElement('template'),list=$('.archive')
  next.innerHTML=screens[route]()
  const cards=[...next.content.querySelectorAll('.archive>*')].slice(list.children.length)
  list.append(...cards)
  if(!next.content.querySelector('.listend')){listWatch?.disconnect();listWatch=null;end.remove()}
  return cards.length
 }
 if(!('IntersectionObserver' in window)){while(end.isConnected)add();return}
 listWatch=new IntersectionObserver(entries=>{
  if(!entries.some(e=>e.isIntersecting))return
  add()
  if(listWatch){listWatch.unobserve(end);listWatch.observe(end)}
 },{rootMargin:'900px 0px'})
 listWatch.observe(end)
}
function render(keep=false){
 stopLeadCarousel?.();stopLeadCarousel=null
 stopStoryComments?.();stopStoryComments=null
 $('#article')?.clean?.()
 $('.en-lightbox')?.close()
 version++
 closePanel()
 if($('#player').open)$('#player').close()
 const [name,...rest]=routeHere().split('/')
 route=name||'home';param=rest.join('/')
 noteNavigation()
 if(!keep)page=pageStep()
 document.documentElement.lang=cn?'zh-CN':'en'
 $('main').dataset.zone=zoneFor(route+'/'+param)
 shell()
 $('footer .copyright').insertAdjacentHTML('beforeend',journalAnalytics.settingsButton())
 const i=Number(rest[0]), alt=Number(rest[1])
 let markup
 if(route==='story'&&A[i]){markup=cn?originalStory(i,data.cnEditions[alt]?alt:i):story(i)}
 else if(route==='script'&&S[i])markup=script(i)
 else markup=Object.hasOwn(screens,route)?screens[route]():home()
 $('main').innerHTML=markup
 document.title=route==='home'?tr('Arsenan ZZ | Running, travel and life','阿森男 · 跑步与生活'):($('h1')?.textContent||dirs()[route]||'Arsenan')+' | Arsenan ZZ'
 if(route==='home')stopLeadCarousel=startLeadCarousel($('.lead-carousel'))
 if(route==='story'&&A[i])stopStoryComments=storyComments.mount(i)
 if($('#article'))fillStory(i,version)
 if($('#zh-source'))mountOriginalStory($('#zh-source'))
 if($('.map-space'))startMap()
 if($('.readership'))startReadership()
 if($('#voice-source'))mountVoices()
 growList()
 if(!keep)window.scrollTo(0,0)
}
document.addEventListener('click',e=>{
 const el=e.target.closest('a,button')
 if(e.target===$('#player'))$('#player').close()
 if(!el)return
 if(el.matches('a')&&!panel.hidden)closePanel()
 if(followJournalLink(e,el))return
 if(el.dataset.bvid&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey&&!e.altKey&&e.button===0){
   const v=biliById.get(el.dataset.bvid)
   if(v){e.preventDefault();biliPlay(v);return}
 }
 if(el.dataset.film!=null&&!V[el.dataset.film]?.unknown&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey){
   e.preventDefault();movie(+el.dataset.film);return
 }
 switch(el.dataset.action){
 case 'journal-privacy':journalAnalytics.settings();break
 case 'language':changeLanguage();break
 case 'zminus':case 'zplus':case 'zreset':mapMagnify(el.dataset.action);break
 case 'artwork':picMode=el.dataset.covers;render(true);$(`[data-covers="${picMode}"]`)?.focus({preventScroll:true});break
 case 'search':openPanel(true);break
 case 'menu':openPanel(false);break
 case 'closepanel':closePanel();break
 case 'closevid':$('#player').close();break
 case 'size':$('.prose').classList.toggle('big');break
 }
})
document.addEventListener('load',e=>{if(e.target.tagName==='IMG'&&e.target.closest('figure'))e.target.classList.add('loaded')},true)
document.addEventListener('error',e=>{
 const img=e.target
 if(img.tagName!=='IMG')return
 if(img.closest('.bili-cover')){img.remove();return}
 if(img.closest('.snap,.en-lightbox')){imageFallback(img);return}
 if(img.closest('figure')){if(img.src.endsWith('.png')&&!img.dataset.tried){img.dataset.tried='yes';img.src=img.src.replace(/\.png$/, '.jpg');return}img.hidden=true;if(!img.parentElement.querySelector('img:not([hidden])'))img.parentElement.hidden=true}
 else if(img.closest('.medal')&&img.closest('a')?.dataset.route){const i=+img.closest('a').dataset.route.split('/')[1];img.parentElement.classList.remove('medal');img.src=images[i]}
},true)
document.addEventListener('keydown',e=>{if(e.key==='Escape')closePanel();if(e.key==='/'&&!e.target.matches('input,textarea')&&!document.querySelector('dialog[open]')&&!$('.en-lightbox')){e.preventDefault();openPanel(true)}})
if('scrollRestoration' in history) history.scrollRestoration='manual'
$('#player').addEventListener('close',()=>$('#player').innerHTML='')

render()


loadNews()

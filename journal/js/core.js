'use strict'
const {arts:A,vid:V,voices:S,geo:G}=data
const $=q=>document.querySelector(q), $$=q=>Array.from(document.querySelectorAll(q))
const ROOT='https://zhennanzhang.com', YT='https://www.youtube.com/@Arsenan666'
let cn=false, route='',param='', page=12, filter='',version=0, picMode='photos'
cn=location.pathname.startsWith('/zh/')
const tr=(en,zh)=>cn?zh:en, pair=x=>x[+cn]
const esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))
const icons={arrow:'M5 12h14m-6-6 6 6-6 6',right:'M9 5l7 7-7 7',back:'M19 12H5m6 6-6-6 6-6',up:'M12 20V4m-7 7 7-7 7 7',search:'M20.5 20.5l-5-5 M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0',close:'M5 5l14 14M5 19 19 5',menu:'M2 5h20M2 12h20M2 19h20',mic:'M9 5a3 3 0 0 1 6 0v6a3 3 0 0 1-6 0z M5 10v1a7 7 0 0 0 14 0v-1M12 18v4M8 22h8',map:'M2 5l7-3 6 3 7-3v17l-7 3-6-3-7 3zM9 2v17m6-14v17',globe:'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M2 12h20M12 2a16 16 0 0 0 0 20 16 16 0 0 0 0-20',external:'M5 19 19 5M6 5h13v13',down:'M5 9l7 7 7-7',play:'M6 3.5 20 12 6 20.5z',clock:'M12 6v6l4 2M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0',copy:'M8 8h12v13H8zM16 5V3H4v14h1'}
const ico=(name,n=18)=>`<svg aria-hidden="true" width="${n}" height="${n}" viewBox="0 0 24 24" fill="${name==='play'?'currentColor':'none'}" stroke="currentColor" stroke-linejoin="round" stroke-linecap="round" stroke-width="${name==='play'?0:2}"><path d="${icons[name]}"/></svg>`
const yt=`<svg aria-hidden="true" width="24" height="18" viewBox="0 0 28 20"><rect width="28" height="20" rx="5" fill="#ff1521"/><path fill="#fff" d="M11 5l9 5-9 5z"/></svg>`
const brand=()=>`<a class="brand" href="${pathFor('home')}" aria-label="Arsenan ZZ"><svg width="65" height="54" viewBox="0 0 65 54" aria-hidden="true"><path fill="#e0000b" d="M0 0H65V54H0z"/><path fill="white" d="M10 12h24l-1 5-16 18h13l-2 7H5l1-6 16-17H9zM37 12h23l-1 5-16 18h13l-2 7H31l1-6 16-17H35z"/></svg><b>Arsenan</b></a>`
const ext=(href,txt,cl='')=>`<a class="${cl}" href="${esc(href)}" target="_blank" rel="noopener">${txt}</a>`
function zoneFor(to){
 const [k,id]=to.split('/')
 if(k==='story')return A[id]?.series.toLowerCase()||'stories'
 if(k==='map')return ({us:'run50',cn:'runcn',world:'runworld'})[id]||'map'
 return ['run50','runcn','runworld','life','watch','voice','script','vertical','others','home','stories'].includes(k)?k:'home'
}
const link=(to,txt,cl='')=>`<a data-zone="${zoneFor(to)}" href="${pathFor(to)}" data-route="${esc(to)}" class="${cl}">${txt}</a>`
const iconBtn=(act,icon,label)=>`<button type="button" class="sq" data-action="${act}" aria-label="${label}" title="${label}">${ico(icon,22)}</button>`
function dirs(){return {home:tr('Home','首页'),stories:tr('Stories','跑记'),run50:'Run50',runcn:'RunCN',runworld:'RunWorld',life:tr('Life & Travel','生活与旅行'),watch:tr('Videos','视频'),vertical:tr('Vertical videos','竖屏视频'),voice:tr('Voiceovers','口播'),map:tr('Race maps','跑步地图'),others:tr('Others','其他'),reading:tr('Readership','阅读统计')}}
function shell(){
 const D=dirs(),on=route==='story'?A[param.split('/')[0]]?.series.toLowerCase():route==='vertical'?'watch':route==='script'?'voice':route
 const list=keys=>keys.map(k=>link(k,D[k],k===on?'on':'')).join('')
 $('header').innerHTML=`<div class="wrap top">${iconBtn('menu','menu',tr('Menu','菜单'))}${brand()}<nav>${list(['run50','runcn','runworld','life','watch','voice','map','others'])}</nav><nav class="mobile" aria-label="${tr('Sections','栏目')}">${list(['stories','watch','voice'])}${link('map',tr('Maps','地图'))}<button data-action="menu">${tr('More','更多')} ${ico('down',13)}</button></nav><div class="tools">${iconBtn('search','search',tr('Search','搜索'))}<button class="lang" data-action="language">${ico('globe',17)} ${tr('中文','EN')}</button>${ext(YT,yt+'<span>YouTube</span>','channel')}</div></div>`
 $('footer').innerHTML=`<div class="wrap"><div class="ftop">${brand()}${link('home',tr('Back to top','返回首页')+ico('up'),'ftback')}</div><div class="footlinks">${list(Object.keys(D))}</div><div class="copyright"><span>© Zhennan Zhang · Arsenan ZZ</span>${ext(YT,yt+' ArsenanRunRun')}${ext(ROOT+'/this-is-me/',tr('About me','关于我'))}</div></div>`
}
function heroimg(key,alt='',cl='',overlay='',eager=false){
 if(typeof key==='number')cl+=' cover-'+key
 return `<span class="photo ${cl}"><img ${eager?'fetchpriority="high"':'loading="lazy"'} src="${esc(images[key]||key)}" alt="${esc(alt)}">${overlay}</span>`
}
const headline=i=>pair(A[i].t),place=i=>pair(A[i].city)
const label=(en,zh)=>`<span class="label">${tr(en,zh)}</span>`
const textStory=(i,t=headline(i),tag='')=>link('story/'+i,tag+(cn?cardTitle(i):t),'textlink')
const tile=(i,key=i,title=headline(i),note='',cl='')=>link('story/'+i,heroimg(key,place(i),cl)+`<h3>${cn?cardTitle(i):title}</h3>${note?`<p>${note}</p>`:''}`,'tile')
const kicker=(en,zh)=>`<span class="kicker">${tr(en,zh)}</span>`
function bar(title,to,more){return `<div class="bar" data-zone="${zoneFor(to||route)}"><h2>${to?link(to,title+ico('right',19)):title}</h2>${more?link(to,more+ico('arrow',17),'more'):''}</div>`}
const vlink=(i,content,cl='')=>`<a href="${vurl(i)}" target="_blank" rel="noopener" data-film="${i}" class="${cl}">${content}</a>`
function vurl(i){return 'https://www.youtube.com/'+(V[i].short?'shorts/':'watch?v=')+V[i].id}
const play=i=>`<span class="duration">${ico('play',15)}${esc(V[i].duration||(V[i].short?'Shorts':tr('Watch','观看')))}</span>`
function vcard(i,img='v'+i){
 const v=V[i]
 return vlink(i,heroimg(img,'',v.vertical?'portrait'+(!v.short?' cropped as34':''):'',play(i))+`<h3>${esc(vtitle(i))}</h3>`,'tile movie')
}
function home(){
 const pick=issue()
 const focus=[['map','Run50 · 40/50','美国 40 州'],['story/45','Atlantic City','大西洋城'],['story/69','Harbin Marathon','哈尔滨马拉松'],['story/68','Qinghai','青海'],['story/42','New England','新英格兰'],['vertical/life','21-day challenge','21 天挑战'],['story/73','Pisa','比萨']]
 return `<div class="wrap focus"><b>${tr('In focus','焦点')}</b>${focus.map(([r,t,z])=>link(r,tr(t,z))).join('')}</div>
 <div class="wrap front">
 ${leadBlock(pick)}${leftBlock(pick)}
 <section class="rightcol">
 ${bar(tr('The latest','最近更新'),'stories')}
 <div id="front-news">${latestFront()}</div>
 </section></div>
 ${mapHome()}
 <div class="wrap below">
 ${bar(tr('Watch ArsenanRunRun','看 ArsenanRunRun'),'watch',tr('All videos','全部视频'))}
 <div class="row4">${pick.vids.map(i=>vcard(i,({81:13,38:'hk',3:68})[i]||'v'+i)).join('')}</div></div>
 <section class="wrap below split">
 <div>${bar(tr('Life & travel','生活与旅行'),'life',tr('More trips','更多旅行'))}
 ${tile(pick.travel,pick.travel,headline(pick.travel),'','panorama')}
 <div class="row2 gap">${vcard(9)}${vcard(23,'pyramid')}</div></div>
 <div>${bar(tr('Voiceovers','口播手记'),'voice')}
 ${pick.voices.map(scriptMini).join('')}</div>
 </section>
 <div class="dark"><section class="wrap">${bar(tr('Vertical videos','竖屏视频'),'vertical',tr('All vertical videos','全部竖屏视频'))}<div class="row5">${pick.shorts.map(i=>vcard(i)).join('')}</div></section></div>
 <section class="wrap below">${bar(tr('Race stories','跑步故事'),'stories',tr('All stories','全部跑记'))}
 <div class="row3">${pick.series.filter(group=>group.length).map(([i,...others])=>`<section class="column">${link(A[i].series.toLowerCase(),A[i].series+ico('right',14),'indexname')}${tile(i,i===69?'69-152':i)}${others.map(j=>textStory(j)).join('')}</section>`).join('')}</div></section>
 ${originalMapsBlock()}`
}
function mini(i,img,title){return link('story/'+i,heroimg(img,'')+`<strong>${cn?cardTitle(i):title}</strong>`,'mini')}
function scriptMini(i){
 const a=S[i].a
 return link('script/'+i,`<div>${ico('mic',16)} ${a==null?'Louisville':place(a)} <small>${tr('Mandarin','中文')}</small></div><h3>${esc(cn?zhVoiceTitle(i):voiceName(i))}</h3>`,'scriptmini')
}

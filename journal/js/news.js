const recentFilms=[]
for(const row of window.ZZLatest?.videos||[]){
 if(!/^[a-zA-Z0-9_-]{11}$/.test(row.id)||typeof row.title!=='string')continue
 let i=V.findIndex(v=>v.id===row.id)
 if(i<0){
  i=V.length
  V.push({id:row.id,title:row.title,short:!!row.short,vertical:row.orientation==='portrait',unknown:!['portrait','landscape'].includes(row.orientation),topic:'new',duration:/^[0-9:]+$/.test(row.duration||'')?row.duration:''})
  images['v'+i]='https://i.ytimg.com/vi/'+row.id+'/'+(row.short?'oardefault':'hqdefault')+'.jpg'
 }
 if(!recentFilms.includes(i))recentFilms.push(i)
}
function videoOrder(){return [...new Set([...recentFilms,...allIds(V)])]}
const newVideos=recentFilms.filter(i=>V[i].topic==='new')
function latestFront(){
 const earlier=[mini(45,45,'Two marathons in two days, from Baltimore to Atlantic City'),mini(69,'69-157','One last run in Harbin before flying home'),mini(73,73,'A long way around Tuscany to see the Leaning Tower')]
 const stories=[...freshStories.map(s=>newsCard(s,true)),...earlier].slice(0,3).join('')
 if(cn){
  const [first,second]=biliList()
  const latest=first?biliCard(first):''
  const next=second?biliLink(second,label('Video','视频')+esc(second.title),'textlink'):''
  return latest+next+stories
 }
 const list=recentFilms.length?recentFilms:[0,2]
 const i=list[0],j=list[1]
 const main=V[i].unknown||V[i].vertical?vlink(i,heroimg('v'+i,'',V[i].unknown?'uncertain':'smallTall',play(i))+'<h3>'+esc(vtitle(i))+'</h3>','tile movie latestPortrait'):vcard(i)
 const small=j==null?'':vlink(j,label('Video','视频')+esc(vtitle(j))+' <small>'+esc(V[j].duration)+'</small>','textlink')
 return main+small+stories
}
let freshStories=[]
const normalizePath=url=>new URL(url).pathname.replace(/-(?:modern-rail|editorial|d-rail)\.html$/,'.html').split('/').pop()
function newsCard(s,small=false){
 const info=cn||!s.en?s:s.en
 const medal=!small&&picMode==='medals',poster=small?null:posterOf(s.url)
 return ext(info.url,heroimg(medal?s.src:poster||s.photo||s.src,'',medal?'medal':poster?'poster':'')+(small?`<strong>${label('New','新作')}${esc(info.title)}</strong>`:`<div class="meta"><span>${label('New','新作')} ${esc(cn&&s.number||s.series)}</span></div><h3>${esc(info.title).replace(/^(.+?｜)/,'<span class="seriesStart">$1</span>')}</h3>${cn&&s.desc?'<p class="zh-deck">'+esc(s.desc)+'</p>':''}`),small?'mini':'tile')
}
function storyCards(text,base){
 const t=document.createElement('template')
 t.innerHTML=text
 return Array.from(t.content.querySelectorAll('a.story-card[href]')).flatMap(card=>{
  try{
   const dest=new URL(card.getAttribute('href'),base)
   const src=new URL(card.querySelector('img[src]').getAttribute('src'),base)
   const pic=new URL(card.querySelector('img[src]').dataset.photo||src.href,base)
   const title=card.querySelector('h3').textContent.trim()
   if(dest.origin!==ROOT||src.origin!==ROOT||pic.origin!==ROOT||!dest.pathname.startsWith('/run50/')||!title)return []
   const series=(card.textContent.match(/Run(?:50|CN|World)/i)||['Run50'])[0].toLowerCase()
   const date=card.querySelector('.meta')?.textContent.match(/20\d\d[.-]\d\d[.-]\d\d/)?.[0]?.replaceAll('.','-')||''
   return [{url:dest.href,src:src.href,photo:pic.href,title,series:({runcn:'RunCN',runworld:'RunWorld',run50:'Run50'})[series],date,number:card.querySelector('.story-number')?.textContent.trim()||'',desc:card.querySelector('.desc')?.textContent.trim()||''}]
  }catch{return []}
 })
}
async function loadNews(){
 const known=new Set([...A.map(a=>normalizePath(a.cn)),...(data.splits||[]).map(s=>normalizePath(ROOT+s.path))])
 async function cards(path){
  const url=ROOT+path
  const response=await fetch(url,{cache:'no-cache',credentials:'omit',referrerPolicy:'no-referrer',signal:AbortSignal.timeout(7000)})
  if(!response.ok)throw Error('No index')
  return storyCards(await response.text(),url)
 }
 try{
  const source=await cards('/CN/')
  if(source.length<40)return
  let fresh=source.filter(s=>!known.has(normalizePath(s.url))&&!A.some(a=>a.t[1]===s.title))
  if(!fresh.length)return
  const en=await cards('/run50/wechat-en/').catch(()=>[])
  for(const s of fresh)s.en=en.find(e=>normalizePath(e.url)===normalizePath(s.url))
  freshStories=fresh.reverse().sort((a,b)=>b.date.localeCompare(a.date))
  if(route==='home'&&$('#front-news'))$('#front-news').innerHTML=latestFront()
  if(['stories','run50','runcn','runworld'].includes(route)&&!$('.archive .tile:focus')){$('main').innerHTML=archive();growList()}
 }catch{}
}

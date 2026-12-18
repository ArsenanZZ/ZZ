// A public read-only snapshot and this browser's local preview are separate.
const reads=data.readership
const eyeIcon='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" aria-hidden="true"><path d="M2 12Q12 -3 22 12Q12 27 2 12Z"/><circle cx="12" cy="12" r="3.5"/></svg>'
const readingDate=(iso,time=false)=>iso?new Date(iso).toLocaleString(cn?'zh-CN':'en-US',{dateStyle:'medium',...(time?{timeStyle:'short'}:{})}):'—'
const statsLink=i=>link('reading/'+i,eyeIcon+tr('Reading stats','阅读记录')+ico('right',14),'stats-link')
const originTerms={
 home:['Home','首页'],stories:['Stories','跑记目录'],runcn:['RunCN','RunCN'],run50:['Run50','Run50'],runworld:['RunWorld','RunWorld'],life:['Life & travel','生活与旅行'],map:['Race map','跑步地图'],voice:['Voiceovers','口播'],watch:['Videos','视频'],reading:['Readership','阅读统计'],story:['Another edition or story','切换语言或其他文章'],search:['Site search','站内搜索'],other:['Other page','其他站内页面'],direct:['Direct or unknown','直接访问或未知'],external:['Other site','其他外部网站'],youtube:['YouTube','YouTube'],facebook:['Facebook','Facebook'],google:['Google','Google'],wechat:['WeChat','微信'],bing:['Bing','必应'],instagram:['Instagram','Instagram'],rednote:['RedNote','小红书']
}
function initialSource(){
 const tags={youtube:'youtube',youtu:'youtube',yt:'youtube',facebook:'facebook',fb:'facebook',weixin:'wechat',wechat:'wechat',google:'google',bing:'bing',instagram:'instagram',ig:'instagram',rednote:'rednote',xiaohongshu:'rednote'}
 const utm=(new URLSearchParams(location.search).get('utm_source')||'').toLowerCase()
 if(Object.hasOwn(tags,utm))return tags[utm]
 if(!document.referrer)return 'direct'
 try{
  const h=new URL(document.referrer).hostname
  if(!h)return 'direct'
  if(h===location.hostname)return 'other'
  for(const [k,d] of Object.entries({youtube:'youtube.com|youtu.be',google:'google.com',facebook:'facebook.com',bing:'bing.com',wechat:'weixin.qq.com|wechat.com',instagram:'instagram.com',rednote:'xiaohongshu.com'})){
   if(d.split('|').some(x=>h===x||h.endsWith('.'+x)))return k
  }
 }catch{}
 return 'external'
}
let lastPage='',currentEntry=initialSource(),fromResults=false,firstSource=currentEntry
const visitedHere=new Set(),tempReading=Object.create(null)
const localReads=()=>location.protocol==='file:'||['127.0.0.1','localhost','[::1]'].includes(location.hostname)
function noteNavigation(){
 journalAnalytics.reset()
 currentEntry=fromResults?'search':lastPage===''?initialSource():Object.hasOwn(originTerms,lastPage)?lastPage:'other'
 fromResults=false
 lastPage=route==='script'?'voice':route==='vertical'?'watch':route
}
document.addEventListener('click',event=>{if(event.target.closest('#matches a[data-zone="run50"],#matches a[data-zone="runcn"],#matches a[data-zone="runworld"],#matches a[href^="#story/"]'))fromResults=true},true)
function articleKey(i){return 'zz.preview.2026.v1.'+data.cnEditions[i].path}
function recordFor(i){
 const key=articleKey(i)
 try{return JSON.parse(localStorage.getItem(key))||tempReading[key]||{}}
 catch{return tempReading[key]||{}}
}
function registerArticle(i,lang){
 if(!localReads()){
   journalAnalytics.open(i,lang)
   return
 }
 const key=articleKey(i),once=key+'.'+lang
 if(visitedHere.has(once))return
 try{if(sessionStorage.getItem(once))return}catch{}
 const entry=recordFor(i),now=new Date(),day=[now.getFullYear(),String(now.getMonth()+1).padStart(2,'0'),String(now.getDate()).padStart(2,'0')].join('-')
 const log=entry[lang]||{count:0,source:{},origin:{},byDay:{}}
 const add=(obj,k)=>obj[k]=(Number(obj[k])||0)+1
 add(log,'count');add(log.source,currentEntry);add(log.origin,firstSource);add(log.byDay,day)
 log.updated=now.toISOString()
 entry[lang]=log
 tempReading[key]=entry
 visitedHere.add(once)
 try{localStorage.setItem(key,JSON.stringify(entry));sessionStorage.setItem(once,'1')}catch{}
}
const localTotal=i=>{const r=recordFor(i);return (r.en?.count||0)+(r.zh?.count||0)}
const statNumber=(name,val,desc='')=>`<div class="rm-cell"><span>${name}</span><b>${esc(val)}</b><small>${desc}</small></div>`
const statBars=rows=>{
 const max=Math.max(1,...rows.map(r=>r[1]))
 return rows.length?rows.map(([k,v])=>`<div class="rm-bar"><span>${esc(k)}</span><i><em style="width:${100*v/max}%"></em></i><b>${+v}</b></div>`).join(''):`<p class="rm-note">${tr('No records yet.','暂无数据')}</p>`
}
function countryLabel(country){
 const k=['TW','HK','MO'].includes(country.code)?'CN':country.code
 const zh={CN:'中国',US:'美国',SG:'新加坡',DE:'德国',FR:'法国',BR:'巴西',EE:'爱沙尼亚',GB:'英国',PT:'葡萄牙',ZA:'南非'}
 return (cn?zh[k]:null)||(k==='CN'?'China':country.name||k)
}
function geography(){
 const countries={}
 for(const item of reads.countries){const c=countryLabel(item);countries[c]=(countries[c]||0)+item.views}
 const rows=Object.entries(countries).sort((a,b)=>b[1]-a[1])
 const total=rows.reduce((v,t)=>t[1]+v,0)
 return `<section class="read-section"><h2>${tr('Where readers came from','访客来自哪里')}</h2>
 <p class="rm-note">${tr('Across the original English articles, '+total+' visits had a location. These totals cannot be assigned to individual stories.','旧站英文跑记中，有 '+total+' 次访问带有地区信息。这是多篇合计，无法追溯到单篇。')}</p>
 <div class="region-bars">${statBars(rows)}</div>
 <details><summary>${tr('See '+reads.cities.length+' cities','查看 '+reads.cities.length+' 个城市')}</summary><div class="rm-cities">${reads.cities.map(c=>{
 const label=[c.city,c.region!==c.city?c.region:'',countryLabel(reads.countries.find(r=>r.code===c.code)||c)].filter(Boolean)
 return `<div><span>${esc([...new Set(label)].join(' · '))}</span><b>${+c.views}</b></div>`
 }).join('')}</div></details></section>`
}
function reading(){
 const one=/^\d+$/.test(param)&&!!A[+param]
 const seen=Object.values(reads.articles),total=seen.reduce((v,o)=>v+o.views,0)
 const title=tr('Readership','阅读统计')
 const date=readingDate(reads.asOf)
 const context=`<p class="rm-note">${tr('Snapshot of original English stories on '+date+'. Each article counted once per browser tab session. Views do not measure unique readers or completed reads.','旧站英文版记录截至 '+date+'。同一标签页会话内，每篇最多计一次。次数不代表独立访客或读完人数。')} ${ext(ROOT+'/visitors/',tr('Source','原站统计')+ico('external',13))}</p>${localReads()?'':`<p class="rm-note">${tr('Views on the new site are reported separately in Google Analytics when readers allow it. You can load an exported report below.','新版网站在读者允许后通过 Google Analytics 单独统计。页面下方可导入已导出的报表。')}</p>`}`
 const overview=`<div class="rm-summary">${statNumber(tr('Stories','跑记'),A.length,tr('English and Chinese','中英文配对'))}${statNumber(tr('Recorded','有记录'),seen.length,tr('Original English stories','旧站英文文章'))}${statNumber(tr('Views','历史阅读'),total,tr('Original English editions','旧站英文版'))}${statNumber(tr('No record','暂无记录'),A.length-seen.length,tr('History unavailable','缺少历史数据'))}</div>`
 if(one){
  const i=+param,rec=reads.articles[i],r=recordFor(i),s=A[i]
  const history=statNumber(tr('Earlier English views','旧英文版阅读'),rec?.views??'—',rec?tr('Last recorded ','最后记录 ')+readingDate(rec.updated,true):tr('No historical data','暂无历史数据'))
  const byLang=['en','zh'].map(k=>statNumber(k==='en'?tr('English preview','本机英文试读'):tr('Chinese preview','本机中文试读'),r[k]?.count??'—',r[k]?readingDate(r[k].updated,true):tr('No preview yet','尚未试读'))).join('')
  const split=key=>{
    const rows={}
    for(const lang of ['zh','en'])for(const [k,v]of Object.entries(r[lang]?.[key]||{}))rows[k]=(rows[k]||0)+v
    return statBars(Object.entries(rows).sort((a,b)=>b[1]-a[1]).map(([k,n])=>[originTerms[k]?pair(originTerms[k]):k,n]))
  }
  return `<div class="wrap inside readership single-read">
   <div class="crumb">${link('reading',ico('back')+title)}<span>${s.series} · ${esc(place(i))}</span></div>
   <h1>${esc(headline(i))}</h1>
   <div class="rm-nav">${link('en/story/'+i,'English '+ico('right',15))}${link('zh/story/'+i,'中文原文 '+ico('right',15))}</div>
   <div class="rm-summary"${localReads()?'':' style="grid-template-columns:1fr"'}>${history}${localReads()?byLang:''}</div>${context}
   ${localReads()?`<div class="read-section"><h2>${tr('How you reached this story','本机试读来源')}</h2>
   <p class="rm-note">${tr('This browser only. Each language counts once per tab session, separately from the live site. No location is collected.','只记录当前浏览器，每个标签页会话内，中英文各计一次。与线上数据分开，不采集位置。')}</p>
   <div class="read-split"><div><h3>${tr('Site entry','进入网站的渠道')}</h3>${split('origin')}</div><div><h3>${tr('Opened from','打开文章的入口')}</h3>${split('source')}</div></div>
   <details><summary>${tr('Daily counts','按日期查看')}</summary>${split('byDay')}</details></div>`:''}
   <p class="rm-note">${tr('The original map combines visitor locations across stories. It has no location breakdown for this story.','旧站的访客地区只有汇总记录，无法按这篇文章拆分。')} ${link('reading',title+ico('right',13))}</p>${channelPanel()}</div>`
 }
 return `<div class="wrap inside readership">${titlebar(title)}${overview}${context}
 <section class="read-section"><div class="rm-ctrl"><h2>${tr('By story','每篇阅读记录')}</h2><input id="read-search" type="search" aria-label="${tr('Find a story','查找文章')}" placeholder="${tr('Title, city or series','标题、城市或系列')}"><select id="read-sort" aria-label="${tr('Sort','排序')}"><option value="popular">${tr('Most views','阅读最多')}</option><option value="recent">${tr('Last recorded','最近记录')}</option>${localReads()?`<option value="local">${tr('Preview views','本机试读')}</option>`:''}<option value="index">${tr('Series order','系列顺序')}</option></select></div>
 <div class="reading-table" id="all-reads"></div></section>${geography()}${channelPanel()}</div>`
}
function startReadership(){
 if(!localReads()){
   const table=$('#all-reads')
   if(table)table.classList.add('journal-records')
   const css=document.createElement('style')
   css.textContent='.journal-records .read-row{grid-template-columns:minmax(0,1fr) 16% 25%}@media(max-width:720px){.journal-records .read-row{grid-template-columns:minmax(0,1fr) 55px 87px}}'
   $('.readership').append(css)
 }
 startChannels()
 const input=$('#read-search')
 if(!input)return
 const draw=()=>{
   const sort=$('#read-sort').value,records=reads.articles
   const score=i=>sort==='local'?localTotal(i):sort==='popular'?(records[i]?.views??-1):sort==='recent'?Date.parse(records[i]?.updated||'1970-01-01'):-i
   const ids=allIds(A).filter(i=>match([A[i].series,A[i].t,A[i].region,A[i].city],input.value)).sort((a,b)=>score(b)-score(a))
   const local=localReads()
   $('#all-reads').innerHTML=`<div class="read-row read-head"><span>${tr('Story','文章')} (${ids.length})</span><span>${tr('EN views','旧英文阅读')}</span>${local?'<span>'+tr('Preview','本机试读')+'</span>':''}<span>${tr('Last on site','旧站最后记录')}</span></div>`+ids.map(i=>{
    const a=A[i],s=records[i]
    return link('reading/'+i,`<span><small>${a.series} · ${esc(place(i))}</small>${esc(headline(i))}</span><b>${s?.views??'—'}</b>${local?'<span>'+ (localTotal(i)||'—')+'</span>':''}<span>${readingDate(s?.updated)}${ico('right',15)}</span>`,'read-row')
   }).join('')+(ids.length?'':tr('No matching story','未找到匹配文章'))
 }
 input.oninput=draw
 $('#read-sort').onchange=draw
 draw()
}

// The clean routes and the archived English pages are different editions.
// Do not write new traffic into counters bound to the old Firestore paths.
const journalAnalytics=(()=>{
 const eligible=location.origin==='https://zhennanzhang.com'&&window===window.top&&!navigator.webdriver&&
   !navigator.globalPrivacyControl&&navigator.doNotTrack!=='1'&&
   !/bot\b|crawler|spider|headless|lighthouse|preview|slurp|monitoring/i.test(navigator.userAgent)
 if(!eligible)return {reset(){},open(){}}
 const preference='zz.journal.analytics.v1'
 const medium=(()=>{
   const params=new URLSearchParams(location.search)
   const m=(params.get('utm_medium')||'').toLowerCase()
   if(params.has('utm_source'))return ['organic','social','email','cpc','referral','video','display','paid_social'].includes(m)?m:''
   return document.referrer?'referral':''
 })()
 const sent=new Set()
 let choice='',active=null,frame=null,ready=false
 try{choice=localStorage.getItem(preference)==='no'?'no':sessionStorage.getItem(preference)||''}catch{}
 function stop(){
   frame?.remove()
   frame=null
   ready=false
 }
 function reset(){
   active=null
   if(route!=='story')stop()
 }
 function choose(value){
   choice=value
   try{
     if(value==='no')localStorage.setItem(preference,'no')
     else localStorage.removeItem(preference)
   }catch{}
   try{sessionStorage.setItem(preference,value)}catch{}
   if(choice==='no'){
     stop()
     try{
       for(const pair of document.cookie.split(';')){
         const name=pair.trim().split('=')[0]
         if(/^zzjournal[A-Za-z0-9_-]*$/.test(name)){
           document.cookie=name+'=; Max-Age=0; Path=/; Domain=zhennanzhang.com; Secure; SameSite=Lax'
         }
       }
     }catch{}
   }
   show()
   count()
 }
 function show(){
   const box=document.querySelector('.journal-usage')
   if(!box)return
   const allow=choice==='yes',refused=choice==='no'
   const label=allow?tr('Google Analytics is on for this tab.','本标签页已允许 Google Analytics 统计。'):
     refused?tr('Reading analytics off.','阅读统计已关闭。'):
     tr('Allow Google Analytics cookies to count story views and traffic sources in this tab?','允许 Google Analytics 在本标签页使用 Cookie 统计文章浏览和访问来源吗？')
   const button=(key,text)=>`<button type="button" data-choice="${key}" style="font:inherit;color:#145987;text-decoration:underline;text-underline-offset:3px;padding:5px 3px">${text}</button>`
   box.innerHTML=`<span>${label}</span>${allow||refused?button('change',tr('Change','更改')):button('yes',tr('Allow','允许'))+button('no',tr('Decline','拒绝'))}`
   box.onclick=e=>{
     const next=e.target.closest('[data-choice]')?.dataset.choice
     if(!next)return
     if(next==='change'){
       const old=choice
       choice=''
       show()
       choice=old
     }else choose(next)
     box.querySelector('button')?.focus({preventScroll:true})
   }
 }
 function count(){
   if(!active||choice!=='yes'||document.visibilityState!=='visible'||route!=='story'||document.prerendering)return
   const key=preference+'.view.'+active.path
   if(sent.has(key))return
   try{if(sessionStorage.getItem(key))return}catch{}
   if(!frame){
     frame=document.createElement('iframe')
     frame.title='Google Analytics'
     frame.hidden=true
     frame.setAttribute('aria-hidden','true')
     frame.referrerPolicy='no-referrer'
     frame.src='/journal/tag.html'
     frame.onload=e=>{if(e.target===frame){ready=true;count()}}
     document.body.append(frame)
     return
   }
   if(!ready)return
   frame.contentWindow.postMessage({...active,kind:'zz-story-view',consent:true},location.origin)
   sent.add(key)
   try{sessionStorage.setItem(key,'1')}catch{}
 }
 document.addEventListener('visibilitychange',count)
 window.addEventListener('storage',e=>{if(e.key===preference&&e.newValue==='no'&&choice!=='no')choose('no')})
 function open(i,language){
   const story=A[i],path=window.ZZPaths?.[language+'/story/'+i]
   if(!story||!path||route!=='story'||!['en','zh'].includes(language))return
   const bar=document.querySelector(language==='en'?'.journal .readtools':'.zh-actions')
   if(!bar)return
   const article=path.split('/').filter(Boolean).pop()
   active={language,path,article,title:story.t[Number(language==='zh')],series:story.series,source:firstSource,medium,entry:currentEntry}
   if(!document.querySelector('.journal-usage')){
     const box=document.createElement('aside')
     box.className='journal-usage'+(language==='zh'?' wrap':'')
     box.style.cssText='display:flex;gap:0 10px;align-items:center;flex-wrap:wrap;color:#58616a;font:13px/1.45 system-ui,sans-serif;padding:5px 0'
     bar.after(box)
   }
   show()
   count()
 }
 return {reset,open}
})()


// A public read-only snapshot and this browser's local preview are separate.
const reads=data.readership
const eyeIcon='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" aria-hidden="true"><path d="M2 12Q12 -3 22 12Q12 27 2 12Z"/><circle cx="12" cy="12" r="3.5"/></svg>'
const readingDate=(iso,time=false)=>iso?new Date(iso).toLocaleString(cn?'zh-CN':'en-US',{dateStyle:'medium',...(time?{timeStyle:'short'}:{})}):'—'
// Document keys match the stable English slugs rather than array positions.
const journalTotals=(()=>{
 const host='https://zhennanzhang.com'
 const site=location.origin===host&&!!window.ZZPaths
 const doc='projects/zhennan-website-comments/databases/(default)/documents'
 const base='https://firestore.googleapis.com/v1/'+doc
 const names=A.map((a,i)=>window.ZZPaths?.['en/story/'+i]?.split('/').filter(Boolean).pop())
 const records=new Map(),pending=new Set(),done=new Set()
 const history=i=>reads.articles[i]?.views
 const stored=i=>records.get(i)
 const number=i=>{
   const v=stored(i)
   return v? (history(i)??0)+v.en+v.zh:history(i)
 }
 const fmt=x=>x==null?'—':x.toLocaleString(cn?'zh-CN':'en-US')
 const current=i=>{const a=stored(i);return a?a.en+a.zh:null}
 const last=i=>stored(i)?.date||reads.articles[i]?.updated
 const sum=fn=>A.reduce((n,_,i)=>n+(fn(i)??0),0)
 let synced=0,loading=null,failed=0
 function print(i){
   const count=number(i),v=stored(i),old=history(i)
   const message=v?tr('New English '+v.en+' · New Chinese '+v.zh+' · Earlier English '+fmt(old),'新版英文 '+v.en+' · 新版中文 '+v.zh+' · 旧英文 '+fmt(old)):
     old==null?tr('No previous count','暂无历史记录'):tr('Earlier English views as of '+readingDate(reads.asOf),'旧英文版阅读，截至 '+readingDate(reads.asOf))
   const label=cn?'阅读':count===1?'view':'views'
   return `<span class="view-count" data-view-count="${i}" title="${esc(message)}">${eyeIcon}<b>${fmt(count)}</b><span>${label}</span></span>`
 }
 function summary(i){
   const count=number(i),v=stored(i),old=history(i)
   const totals=statNumber(tr('Total views','阅读合计'),fmt(count),tr('All recorded editions','含各版已记录阅读'))
   const now=['en','zh'].map(k=>statNumber(k==='en'?tr('English','新版英文'):tr('Chinese','新版中文'),fmt(v?.[k]),tr('New site','本站新版本'))).join('')
   const before=statNumber(tr('Earlier English','旧英文版'),fmt(old),old==null?tr('No data','暂无记录'):readingDate(reads.asOf))
   return `<div class="rm-summary rm-all-editions">${totals}${now}${before}</div>`
 }
 function overview(){
   const N=A.length,all=records.size===N
   return `<div class="rm-summary">${statNumber(tr('Total views','阅读合计'),fmt(sum(number)),tr('All recorded editions','含各版已记录阅读'))}${statNumber(tr('English','新版英文'),all?fmt(sum(i=>stored(i)?.en)):'—',tr('New site','本站新版本'))}${statNumber(tr('Chinese','新版中文'),all?fmt(sum(i=>stored(i)?.zh)):'—',tr('New site','本站新版本'))}${statNumber(tr('Earlier English','旧英文版'),fmt(sum(history)),tr(Object.keys(reads.articles).length+' of '+N+' stories',N+' 篇中有 '+Object.keys(reads.articles).length+' 篇有记录'))}</div>`
 }
 function note(){
   const status=failed&&!synced?tr('Updated counts are unavailable. Only recorded figures are shown. ','新版计数暂时无法获取，合计只含已有记录。 '):''
   return `<p class="rm-note count-note">${status}${tr('Includes earlier English views through '+readingDate(reads.asOf)+'. Each tab counts a story once per language. A dash means data is unavailable.','含截至 '+readingDate(reads.asOf)+' 的旧英文版记录。同一标签页内，每篇跑记的中英文各计一次。横线表示暂无数据。')} ${ext(ROOT+'/visitors/',tr('Previous site','旧站统计')+ico('external',13))}</p>`
 }
 function repaint(){
   for(const el of $$('[data-view-count]'))el.outerHTML=print(+el.dataset.viewCount)
   if(!localReads()&&route==='reading'){
     const one=$('.single-read')
     const box=$('.readership .rm-summary'),info=$('.readership .count-note')
     if(box)box.outerHTML=one?summary(+param):overview()
     if(info)info.outerHTML=note()
     if($('#read-search'))$('#read-search').oninput?.()
   }
 }
 const api=(method,body)=>fetch(base+':'+method,{method:'POST',credentials:'omit',referrerPolicy:'no-referrer',headers:{'Content-Type':'application/json'},body:JSON.stringify(body),signal:AbortSignal.timeout(8500)})
 const asInt=v=>Number.isSafeInteger(+v)&&+v>=0?+v:0
 function keep(i,en,zh,date){
   const prev=stored(i)
   if(prev&&(en<prev.en||zh<prev.zh))return
   records.set(i,{en,zh,date})
 }
 async function load(){
  if(!site||!document.querySelector('[data-view-count],.readership')||loading||Date.now()-synced<60000||Date.now()-failed<20000)return
  loading=true
  try{
    const resp=await api('runQuery',{structuredQuery:{from:[{collectionId:'zzJournalViews'}],limit:100}})
    if(!resp.ok)throw Error()
    const rows=await resp.json()
    if(!Array.isArray(rows)||!rows.length||rows.some(r=>r.error)||!rows.some(r=>r.readTime||r.document))throw Error()
    const found=new Set()
    for(const {document:d} of rows){
      if(!d?.fields)continue
      const i=names.indexOf(d.name.split('/').pop())
      if(i<0)continue
      const f=d.fields
      keep(i,asInt(f.en?.integerValue),asInt(f.zh?.integerValue),f.updatedAt?.timestampValue)
      found.add(i)
    }
    A.forEach((a,i)=>{if(!found.has(i))keep(i,0,0,null)})
    synced=Date.now();failed=0
  }catch{failed=Date.now()}
  finally{loading=null;repaint()}
 }
 async function increment(i,lang,allowed){
  if(!site||!names[i]||!['en','zh'].includes(lang)||!allowed())return
  const key='zz.journal.counter.v1.'+lang+'.'+names[i]
  if(pending.has(key)||done.has(key))return
  try{if(sessionStorage.getItem(key))return}catch{}
  pending.add(key)
  try{
   const fieldTransforms=['en','zh'].map(k=>({fieldPath:k,increment:{integerValue:k===lang?'1':'0'}}))
   fieldTransforms.push({fieldPath:'updatedAt',setToServerValue:'REQUEST_TIME'})
   const body={writes:[{transform:{document:doc+'/zzJournalViews/'+names[i],fieldTransforms}}]}
   let res=await api('commit',body)
   // An atomic denial may occur if two readers reach the same article together.
   // Never retry a network error or an uncertain commit.
   if(res.status===403){
     await new Promise(resolve=>setTimeout(resolve,2200+Math.random()*800))
     if(!allowed())return
     res=await api('commit',body)
   }
   if(!res.ok)return
   done.add(key)
   try{sessionStorage.setItem(key,'1')}catch{}
   const reply=await res.json(),fields=reply.writeResults?.[0]?.transformResults
   if(fields?.[0]?.integerValue!=null&&fields[1]?.integerValue!=null){
     keep(i,asInt(fields[0].integerValue),asInt(fields[1].integerValue),reply.commitTime)
     repaint()
   }
  }catch{}finally{pending.delete(key)}
 }
 return {print,number,summary,overview,note,last,current,load,increment}
})()
const viewLabel=i=>journalTotals.print(i)
const statsLink=i=>link('reading/'+i,viewLabel(i)+ico('right',15),'stats-link')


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
 queueMicrotask(()=>journalTotals.load())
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
 return `<section class="read-section"><h2>${tr('Reader locations for earlier English stories','旧版英文跑记的读者地区')}</h2>
 <p class="rm-note">${tr('Through '+readingDate(reads.asOf)+', '+total+' reads had a recorded location across these stories.','截至 '+readingDate(reads.asOf)+'，这些文章共有 '+total+' 次阅读带有地区信息。')}</p>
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
 const ownerReport=`<details class="rm-note"><summary>${tr('Google Analytics (site owner)','Google Analytics（站长）')}</summary><p>${tr('For readers who allow analytics, select this site in Google Analytics and open the Demographic details report. Choose Country, Region or City.','在 Google Analytics 中选择本站，打开「受众特征详情」，可按国家、省州或城市查看已允许统计的跑记读者。')} ${ext('https://analytics.google.com/analytics/web',tr('Open Google Analytics','打开 Google Analytics')+ico('external',13))}</p></details>`
 const date=readingDate(reads.asOf)
 const context=localReads()?`<p class="rm-note">${tr('Snapshot of original English stories on '+date+'. Each article counted once per browser tab session. Views do not measure unique readers or completed reads.','旧站英文版记录截至 '+date+'。同一标签页会话内，每篇最多计一次。次数不代表独立访客或读完人数。')} ${ext(ROOT+'/visitors/',tr('Source','原站统计')+ico('external',13))}</p>`:journalTotals.note()
 const overview=localReads()?`<div class="rm-summary">${statNumber(tr('Stories','跑记'),A.length,tr('English and Chinese','中英文配对'))}${statNumber(tr('Recorded','有记录'),seen.length,tr('Original English stories','旧站英文文章'))}${statNumber(tr('Views','历史阅读'),total,tr('Original English editions','旧站英文版'))}${statNumber(tr('No record','暂无记录'),A.length-seen.length,tr('History unavailable','缺少历史数据'))}</div>`:journalTotals.overview()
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
   ${localReads()?'<div class="rm-summary">'+history+byLang+'</div>':journalTotals.summary(i)}${context}
   ${localReads()?`<div class="read-section"><h2>${tr('How you reached this story','本机试读来源')}</h2>
   <p class="rm-note">${tr('This browser only. Each language counts once per tab session, separately from the live site. No location is collected.','只记录当前浏览器，每个标签页会话内，中英文各计一次。与线上数据分开，不采集位置。')}</p>
   <div class="read-split"><div><h3>${tr('Site entry','进入网站的渠道')}</h3>${split('origin')}</div><div><h3>${tr('Opened from','打开文章的入口')}</h3>${split('source')}</div></div>
   <details><summary>${tr('Daily counts','按日期查看')}</summary>${split('byDay')}</details></div>`:''}
   <p class="rm-note">${tr('Location counts for earlier English stories are available only as combined totals.','旧版英文跑记的地区统计只能查看多篇合计。')} ${link('reading',title+ico('right',13))}</p>${ownerReport}${channelPanel()}</div>`
 }
 return `<div class="wrap inside readership">${titlebar(title)}${overview}${context}
 <div id="current-reader-places"></div><div id="reader-places">${geography()}</div>${ownerReport}
 <section class="read-section"><div class="rm-ctrl"><h2>${tr('By story','每篇阅读记录')}</h2><input id="read-search" type="search" aria-label="${tr('Find a story','查找文章')}" placeholder="${tr('Title, city or series','标题、城市或系列')}"><select id="read-sort" aria-label="${tr('Sort','排序')}"><option value="popular">${tr('Most views','阅读最多')}</option><option value="recent">${tr('Last recorded','最近记录')}</option>${localReads()?`<option value="local">${tr('Preview views','本机试读')}</option>`:''}<option value="index">${tr('Series order','系列顺序')}</option></select></div>
 <div class="reading-table" id="all-reads"></div></section>${channelPanel()}</div>`
}
function startReadership(){
 if(!localReads()){
   const currentPlaces=$('#current-reader-places')
   if(currentPlaces)journalGeoReport.mountCurrent(currentPlaces)
   const places=$('#reader-places')
   if(places)journalGeoReport.mount(places)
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
   const score=i=>sort==='local'?localTotal(i):sort==='popular'?(journalTotals.number(i)??-1):sort==='recent'?Date.parse(journalTotals.last(i)||'1970-01-01'):-i
   const ids=allIds(A).filter(i=>match([A[i].series,A[i].t,A[i].region,A[i].city],input.value)).sort((a,b)=>score(b)-score(a))
   const local=localReads()
   $('#all-reads').innerHTML=`<div class="read-row read-head"><span>${tr('Story','文章')} (${ids.length})</span><span>${tr('Views','阅读合计')}</span>${local?'<span>'+tr('Preview','本机试读')+'</span>':''}<span>${tr('Last view','最近记录')}</span></div>`+ids.map(i=>{
    const a=A[i],s=records[i]
    return link('reading/'+i,`<span><small>${a.series} · ${esc(place(i))}</small>${esc(headline(i))}</span><b>${journalTotals.number(i)??'—'}</b>${local?'<span>'+ (localTotal(i)||'—')+'</span>':''}<span>${readingDate(journalTotals.last(i))}${ico('right',15)}</span>`,'read-row')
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
   !/bot\b|crawler|spider|headless|lighthouse|preview|slurp|monitoring/i.test(navigator.userAgent)
 if(!eligible)return {reset(){},open(){},settingsButton(){return ''}}
 const analyticsAvailable=!navigator.globalPrivacyControl&&navigator.doNotTrack!=='1'
 const preference='zz.journal.analytics.v1'
 const medium=(()=>{
   const params=new URLSearchParams(location.search)
   const m=(params.get('utm_medium')||'').toLowerCase()
   if(params.has('utm_source'))return ['organic','social','email','cpc','referral','video','display','paid_social'].includes(m)?m:''
   return document.referrer?'referral':''
 })()
 const sent=new Set()
 let saved=null,active=null,frame=null,ready=false,expiryTimer,canStore=true
 function sixMonthsFromNow(){
   const date=new Date(),day=date.getUTCDate()
   date.setUTCDate(1)
   date.setUTCMonth(date.getUTCMonth()+7,0)
   date.setUTCDate(Math.min(day,date.getUTCDate()))
   return date.getTime()
 }
 function currentChoice(){
   return saved&&saved.expiresAt>Date.now()?saved.value:''
 }
 function saveChoice(value){
   saved={value,expiresAt:sixMonthsFromNow()}
   try{localStorage.setItem(preference,JSON.stringify(saved));canStore=true}
   catch{canStore=false}
 }
 function restore(){
   if(!analyticsAvailable)return
   if(canStore){
     try{
       const raw=localStorage.getItem(preference)
       if(raw==='no')saveChoice('no') // Preserve an existing refusal on upgrade.
       else{
         saved=null
         const record=JSON.parse(raw)
         if(record&&['yes','no'].includes(record.value)&&Number.isFinite(record.expiresAt)){
           if(record.expiresAt>Date.now())saved=record
           else localStorage.removeItem(preference)
         }
       }
     }catch{} // If storage is unavailable, retain an explicit choice in memory.
   }
   clearTimeout(expiryTimer)
   const remaining=saved?saved.expiresAt-Date.now():0
   if(remaining>0)expiryTimer=setTimeout(restore,Math.min(remaining,2147483647))
   if(currentChoice()!=='yes')stop()
   sendAnalytics()
 }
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
   saveChoice(value)
   if(value==='no'){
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
   restore()
 }
 const settingsLabel=()=>tr('Privacy settings','隐私设置')
 const options=()=>`<button type="button" data-choice="yes">${tr('Allow','允许')}</button><button type="button" data-choice="no">${tr('Decline','拒绝')}</button>`
 const question=()=>tr('Allow Google Analytics cookies to measure traffic sources and approximate reader locations?','允许使用 Google Analytics Cookie 统计跑记的访问来源和读者大致地区吗？')
 function settingsButton(){
   if(!analyticsAvailable)return ''
   return `<button type="button" class="journal-privacy-link" data-action="journal-privacy">${settingsLabel()}</button>`
 }
 function settings(){
   if(!analyticsAvailable)return
   const dialog=document.createElement('dialog')
   dialog.className='journal-privacy-dialog'
   dialog.setAttribute('aria-labelledby','journal-privacy-heading')
   const choice=currentChoice()
   const status=choice==='yes'?tr('Analytics cookies are on.','Google Analytics 统计已开启。'):tr('Analytics cookies are off.','Google Analytics 统计已关闭。')
   dialog.innerHTML=`<h2 id="journal-privacy-heading">${settingsLabel()}</h2><p>${question()}</p><p>${status} ${tr('Your choice is saved for six months in this browser.','选择在此浏览器保存 6 个月。')}</p><div class="privacy-actions">${options()}<button type="button" data-close>${tr('Close','关闭')}</button></div>`
   document.body.append(dialog)
   journalGeoReport.endpoint().then(origin=>{
     if(!origin||!dialog.isConnected)return
     const note=document.createElement('p')
     note.textContent=tr('Article views and approximate reader locations are counted separately from Google Analytics. The location database stores aggregate counts without full IP addresses.','跑记阅读次数和大致地区单独统计。地区统计库只保存合计，不保存完整 IP 地址。')
     dialog.querySelector('.privacy-actions').before(note)
   })
   dialog.onclose=()=>dialog.remove()
   dialog.onclick=e=>{
     const button=e.target.closest('button')
     if(!button)return
     if(button.dataset.choice)choose(button.dataset.choice)
     dialog.close()
   }
   dialog.showModal()
 }
 function isVisibleStory(story){
   return story&&story===active&&route==='story'&&document.visibilityState==='visible'&&!document.prerendering
 }
 function countPublicView(){
   const story=active
   if(!isVisibleStory(story))return
   const visible=()=>isVisibleStory(story)
   journalTotals.increment(story.i,story.language,visible)
   const slug=window.ZZPaths?.['en/story/'+story.i]?.split('/').filter(Boolean).pop()
   if(slug)journalGeoReport.count(slug,story.language,visible)
 }
 function sendAnalytics(){
   if(!analyticsAvailable||currentChoice()!=='yes'||!isVisibleStory(active))return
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
     frame.onload=e=>{if(e.target===frame){ready=true;sendAnalytics()}}
     document.body.append(frame)
     return
   }
   if(!ready)return
   frame.contentWindow.postMessage({...active,kind:'zz-story-view',consent:true},location.origin)
   sent.add(key)
   try{sessionStorage.setItem(key,'1')}catch{}
 }
 function resume(){
   if(document.visibilityState!=='visible'||document.prerendering)return
   countPublicView()
   restore()
 }
 document.addEventListener('visibilitychange',resume)
 document.addEventListener('prerenderingchange',resume)
 window.addEventListener('pageshow',resume)
 window.addEventListener('storage',e=>{if(e.key===preference||e.key===null)restore()})
 restore()
 function open(i,language){
   const story=A[i],path=window.ZZPaths?.[language+'/story/'+i]
   if(!story||!path||route!=='story'||!['en','zh'].includes(language))return
   const article=path.split('/').filter(Boolean).pop()
   active={i,language,path,article,title:story.t[Number(language==='zh')],series:story.series,source:firstSource,medium,entry:currentEntry}
   countPublicView()
   sendAnalytics()
 }
 return {reset,open,settingsButton,settings}
})()


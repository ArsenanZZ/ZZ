// Place totals are shared across journal stories and the earlier English editions.
const journalGeoReport=(()=>{
 const url='https://firestore.googleapis.com/v1/projects/zhennan-website-comments/databases/(default)/documents/zzVisitorLocations'
 const fields=['countryCode','country','region','city','views']
 let cached=null,expires=0,pending=null

 async function load(){
   const query=new URLSearchParams({pageSize:'200',fields:'nextPageToken,documents(name,fields)'})
   for(const name of fields)query.append('mask.fieldPaths',name)
   const places=new Map(),tokens=new Set()
   const signal=AbortSignal.timeout(12000)
   let token=''
   do{
     if(token)query.set('pageToken',token)
     const response=await fetch(url+'?'+query,{credentials:'omit',referrerPolicy:'no-referrer',cache:'no-store',signal})
     if(!response.ok)throw Error('Location totals unavailable')
     const page=await response.json()
     if(!page||typeof page!=='object'||Array.isArray(page)||page.error||
       (page.documents!==undefined&&!Array.isArray(page.documents)))throw Error('Incomplete location totals')
     for(const doc of page.documents||[]){
       const f=doc?.fields,views=Number(f?.views?.integerValue)
       if(!doc?.name||!Number.isSafeInteger(views)||views<=0)throw Error('Invalid location total')
       const text=k=>(typeof f[k]?.stringValue==='string'?f[k].stringValue.trim():'')
       places.set(doc.name,{code:text('countryCode').toUpperCase(),name:text('country'),region:text('region'),city:text('city'),views})
     }
     token=page.nextPageToken??''
     if(typeof token!=='string'||(token&&tokens.has(token)))throw Error('Invalid location cursor')
     tokens.add(token)
   }while(token)
   return [...places.values()]
 }
 function records(){
   if(cached&&Date.now()<expires)return Promise.resolve(cached)
   if(!pending)pending=load().then(rows=>{
     cached=rows
     expires=Date.now()+300000
     return rows
   }).finally(()=>{pending=null})
   return pending
 }

 function render(places){
   const countries=new Map(),regions=new Map(),cities=new Map()
   const unknownCountry=tr('Unknown country','国家未知'),unknownRegion=tr('Unknown region','地区未知'),unknownCity=tr('Unknown city','城市未知')
   const lang=cn?'zh-CN':'en',names=typeof Intl.DisplayNames==='function'?new Intl.DisplayNames([lang],{type:'region',fallback:'none'}):null
   let total=0
   function add(map,path,label,views){
     const key=JSON.stringify(path.map(s=>s.toLowerCase()))
     const group=map.get(key)
     if(group)group.views+=views
     else map.set(key,{label,views})
   }
   for(const {code,name,region,city,views} of places){
     const iso=/^[A-Z]{2}$/.test(code)&&!['XX','ZZ'].includes(code)?code:''
     const territory=['HK','MO','TW'].includes(iso)
     const countryKey=territory?'CN':iso||name
     const localName=iso&&names?.of(iso)
     const country=countryLabel({code:iso,name:(cn?localName||name:name||localName)})||unknownCountry
     const territoryName=territory?(localName||name||iso):''
     const label=items=>[...new Set(items.filter(Boolean))].join(' · ')
     const regionPath=[countryKey,territory?iso:'',region]
     add(countries,[countryKey],country,views)
     add(regions,regionPath,label([region||unknownRegion,territoryName,country]),views)
     add(cities,[...regionPath,city],label([city||unknownCity,region||unknownRegion,territoryName,country]),views)
     total+=views
   }
   const sorted=groups=>[...groups.values()].sort((a,b)=>b.views-a.views||a.label.localeCompare(b.label,lang))
   const count=n=>n.toLocaleString(lang)
   const breakdown=(heading,groups)=>`<details><summary>${heading}</summary><div class="rm-cities">${sorted(groups).map(g=>`<div><span>${esc(g.label)}</span><b>${count(g.views)}</b></div>`).join('')}</div></details>`
   return `<section class="read-section"><h2>${tr('Where readers came from','访客来自哪里')}</h2>
   <p class="rm-note">${tr('This location report includes '+count(total)+' reads across journal stories and earlier English editions.','全站跑记及旧版英文跑记的地区报告共收录 '+count(total)+' 次阅读。')}</p>
   <h3>${tr('By country','按国家')}</h3><div class="region-bars">${statBars(sorted(countries).map(g=>[g.label,g.views]))}</div>
   ${breakdown(tr('By region','按地区'),regions)}${breakdown(tr('By city','按城市'),cities)}</section>`
 }
 async function mount(container){
   if(!container)return
   if(!container.childElementCount)container.innerHTML=geography()
   if(location.origin!==ROOT)return
   try{
     const places=await records()
     if(places.length&&container.isConnected)container.innerHTML=render(places)
   }catch{} // Keep the historical snapshot when the complete collection is unavailable.
 }
 return {mount}
})()

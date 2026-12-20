// Add one confirmed journal read to the site's existing city totals.
const journalGeoCounter=(()=>{
 const docs='projects/zhennan-website-comments/databases/(default)/documents'
 const api='https://firestore.googleapis.com/v1/'+docs+':commit'
 const options={credentials:'omit',referrerPolicy:'no-referrer',cache:'no-store'}
 let lookup,expires=0
 const clean=(s,n)=>typeof s==='string'?s.trim().replace(/\s+/g,' ').slice(0,n):''
 function coordinate(raw,limit){
  if(!['number','string'].includes(typeof raw)||String(raw).trim()==='')return null
  const n=Number(raw)
  // The existing map needs a point. Keep it to a one-degree grid.
  return Number.isFinite(n)&&Math.abs(n)<=limit?Math.round(n):null
 }
 async function place(){
  if(lookup&&Date.now()<expires)return lookup
  expires=Date.now()+300000
  lookup=(async()=>{
   const res=await fetch('https://get.geojs.io/v1/ip/geo.json',{...options,signal:AbortSignal.timeout(5000)})
   if(!res.ok)return null
   const {country,country_code,region,city,latitude,longitude}=await res.json()
   const code=clean(country_code,3).toUpperCase(),lat=coordinate(latitude,90),lon=coordinate(longitude,180)
   if(!/^[A-Z]{2}$/.test(code)||lat===null||lon===null)return null
   return {country:clean(country,80)||code,countryCode:code,region:clean(region,100),
    city:clean(city,100),latitude:lat,longitude:lon}
  })().catch(()=>null)
  return lookup
 }
 async function record(allowed){
  if(location.origin!=='https://zhennanzhang.com'||!allowed())return
  try{
   const loc=await place()
   if(!loc||!allowed())return
   const key=[loc.countryCode,loc.region,loc.city].map(s=>s.toLowerCase().normalize('NFC'))
   // Use only geographic names. A city's label or punctuation may be non-ASCII.
   const digest=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(JSON.stringify(key)))
   const id='journal-'+Array.from(new Uint8Array(digest),b=>b.toString(16).padStart(2,'0')).join('')
   const name=docs+'/zzVisitorLocations/'+id
   const fieldTransforms=[{fieldPath:'views',increment:{integerValue:'1'}},{fieldPath:'updatedAt',setToServerValue:'REQUEST_TIME'}]
   const commit=write=>fetch(api,{...options,method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({writes:[write]}),signal:AbortSignal.timeout(7000)})
   const fields={}
   for(const [k,v] of Object.entries(loc))fields[k]=typeof v==='number'?{doubleValue:v}:{stringValue:v}
   if(!allowed())return
   const res=await commit({update:{name,fields},currentDocument:{exists:false},updateTransforms:fieldTransforms})
   if(res.ok)return
   // Only retry a definite create conflict, never a write with an unknown outcome.
   const status=(await res.json()).error?.status
   if(['ALREADY_EXISTS','FAILED_PRECONDITION'].includes(status)&&allowed()){
    await commit({transform:{document:name,fieldTransforms},currentDocument:{exists:true}})
   }
  }catch{}
 }
 return {record}
})()

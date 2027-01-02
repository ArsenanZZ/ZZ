// Each URL also has a static index.html. The aliases only resolve old in-app links.
const journalRoutes = new Map()
for(const [key,path] of Object.entries(window.ZZPaths)){
 if(!journalRoutes.has(path))journalRoutes.set(path,key)
}
const sitePath=p=>p.replace(/index\.html$/,'').replace(/\/*$/,'/').replace(/^(\/(?:zh\/)?maps\/world\/)original\/$/,'$1')
function routeKey(to,zh=cn){
 let key=/^(en|zh)\//.test(to)?to:(zh?'zh/':'en/')+to
 if(Object.hasOwn(ZZPaths,key))return key
 if(/^en\/story\/\d+\/\d+$/.test(key))key=key.split('/').slice(0,3).join('/')
 if(Object.hasOwn(ZZPaths,key))return key
 if(key.match(/\/voice\/race-\d+$/))return key.slice(0,3)+'voice'
 return ''
}
function pathFor(to,zh=cn){
 const key=routeKey(to,zh)
 if(!key){console.warn('Unregistered journal page',to);return zh?'/zh/':'/'}
 return window.ZZPaths[key]
}
function syncUrlMetadata(){
 const path=sitePath(location.pathname)
 const key=journalRoutes.get(path)
 if(!key)return
 const routeName=key.slice(3)
 const canonical=document.querySelector('link[rel=canonical]')
 if(canonical)canonical.href=ROOT+path
 const og=document.querySelector('meta[property="og:url"]')
 if(og)og.content=ROOT+path
 document.querySelectorAll('link[hreflang]').forEach(el=>el.remove())
 for(const [code,lang] of [['en','en'],['zh-CN','zh'],['x-default','en']]){
   const p=ZZPaths[lang+'/'+routeName]
   if(p){
    const el=document.createElement('link')
    el.rel='alternate';el.hreflang=code;el.href=ROOT+p
    document.head.append(el)
   }
 }
}
function routeHere(){
 const old=location.hash.slice(1)
 let path=sitePath(location.pathname)
 let key=journalRoutes.get(path)||'en/home'
 if(old){
  const aliases={'run50-series':'run50','runcn-series':'runcn','travel-series':'life','runworld-series':'runworld',more:'others',score:'map',featured:'stories','runcn-map':'map/cn','run50-us-card':'map/us'}
  const k=routeKey(Object.hasOwn(aliases,old)?aliases[old]:old,key.startsWith('zh/'))
  if(k){path=ZZPaths[k];key=journalRoutes.get(path);history.replaceState(null,'',path+location.search)}
 }else if(path!==location.pathname)history.replaceState(null,'',path+location.search)
 cn=key.startsWith('zh/')
 syncUrlMetadata()
 return key.slice(3)
}
function navigatePath(path,keep=false){
 if(!journalRoutes.has(path))return
 if(path===location.pathname&&!location.hash){
   if(!keep)window.scrollTo(0,0)
   return
 }
 history.pushState(null,'',path)
 render(keep)
}
function visitPage(to){navigatePath(pathFor(to))}
function changeLanguage(){
 const to=route+(param?'/'+param:'')
 navigatePath(pathFor(to,!cn),true)
}
function followJournalLink(event,el){
 if(event.defaultPrevented||event.button!==0||event.ctrlKey||event.altKey||event.shiftKey||event.metaKey||!el.matches('a[href]')||el.hasAttribute('target')||el.hasAttribute('download'))return false
 const raw=el.getAttribute('href')
 if(!raw.startsWith('/')||!journalRoutes.has(raw))return false
 event.preventDefault()
 navigatePath(raw)
 return true
}
function applyHistory(){
 if(location.hash&&location.hash!=='#'&&!/^(?:#(zh\/|en\/|home|voice|run|story|script|map|stories|life|others|reading|vertical|watch|score|more|featured))/.test(location.hash))return
 render()
}
window.addEventListener('popstate',applyHistory)
window.addEventListener('hashchange',()=>{if(location.hash)applyHistory()})


// The two editorial titles can differ. The archive uses the catalog's version.
function cardTitle(i){
 const raw=esc(headline(i))
 if(!cn)return raw
 if(i===18){
   const q=raw.split('｜')
   return '<span class="seriesStart">'+q[0]+'｜</span><span class="title-chunk">'+q[1]+'｜</span><span class="title-chunk">'+q[2]+'</span>'
 }
 return raw.replace(/^(.+?(?:｜| \| ))/, '<span class="seriesStart">$1</span>')
}
function storyBiliLink(i,lead=false){
 const a=A[i],city=a.city[1],video=a.v==null?null:biliMatch(a.v)
 if(!video)return lead?'':biliChannel('阿森男的 B 站主页'+ico('external',14))
 const duration=lead&&video.duration?' <small>'+esc(video.duration)+'</small>':''
 return biliLink(video,ico('play',15)+(lead?'看'+esc(city)+'比赛视频':'B 站视频')+duration)
}
function originalStory(i,n=i){
 const a=A[i],source=data.cnEditions[n],area=['us','cn','world'][['Run50','RunCN','RunWorld'].indexOf(a.series)]
 const split=(data.splits||[]).some(s=>s.doc===n),alternate=n!==i
 return `<article class="zh-reader">
  <div class="zh-actions"><div class="wrap">
  ${link(alternate&&!split?'story/'+i:homeOf(i,n),ico('back',16)+(alternate&&!split?([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,48,49,50,51,52,53,62,63,64,65,66,67,68,69].includes(i)?'素白版':'摄影杂志版'):dirs()[homeOf(i,n)]))}
  ${statsLink(i)}
  ${storyBiliLink(i)}
  ${voiceLinks(i)}
  ${link('map/'+area,ico('map',16)+'地图')}
  <button type="button" data-jump-comments aria-haspopup="dialog" aria-controls="story-comments">评论</button>
  ${ext(alternate?ROOT+source.path:a.cn,'原网页'+ico('external',14),'canonical')}
  <button type="button" data-story-tools aria-expanded="false" hidden>文章工具 <span aria-hidden="true">▾</span></button>
  </div></div>
  <iframe id="zh-source" data-doc="${n}" data-origin="${i}" title="${esc(source.title)}" sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox" allow="clipboard-write" referrerpolicy="no-referrer"></iframe>
 </article>${storyComments.section(true)}`
}
async function mountOriginalStory(frame){
 const i=Number(frame.dataset.doc),source=data.cnEditions[i],k='zh'+i
 document.title=source.title+' | Arsenan ZZ'
 try{
  const raw=contents[k]?Uint8Array.from(atob(contents[k]),s=>s.charCodeAt(0)):await (await fetch('/journal/reader/'+k+'.bin')).arrayBuffer()
  const stream=new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))
  let doc=await new Response(stream).text()
  if(!frame.isConnected)return
  // Keep image paths intact for the original WeChat exporter. Provide a local
  // source for the matching race-day map, with the published file as fallback.
  doc=doc.replace(/<img\b[^>]*?\ssrc=["']([^"']+)["'][^>]*>/gi,(tag,src)=>{
    if(!/map/i.test(src)||/\ssrcset=/i.test(tag))return tag
    const path=new URL(src,ROOT+source.path).pathname
    const key=A.findIndex(a=>new URL(a.zhMap).pathname===path)
    if(key<0||!images['history'+key])return tag
    const local=new URL(images['history'+key],location.href).href
    return tag.replace(/^<img/i,'<img srcset="'+esc(local)+'"')
  })
  // The archived Chinese article scrolls inside its sandbox. Leave its copy/export area untouched.
  const endLink='<p style="text-align:center;margin:24px"><button type="button" style="font:inherit;color:inherit;background:transparent;border:0;text-decoration:underline;cursor:pointer" onclick="parent.postMessage({kind:\'zz-cn-comments\'},\'*\')">查看评论或留言</button></p>'
  // Resolve against the reader, since each archive sets its own base URL.
  const assets=new URL('/assets/',location.href).href
  const toolsTag='<link rel="stylesheet" href="'+esc(assets+'zz-article-tools.css?v=1')+'"><script data-journal src="'+esc(assets+'zz-article-tools.js?v=1')+'"></script>'
  doc=doc.replace(/<\/head\s*>/i,toolsTag+'</head>')
  frame.srcdoc=/<\/body\s*>/i.test(doc)?doc.replace(/<\/body\s*>/i,endLink+'</body>'):doc+endLink
  registerArticle(Number(frame.dataset.origin),'zh')
 }catch{
  frame.outerHTML=`<p class="wrap">${ext(ROOT+source.path,'打开中文原文 '+ico('external',14),'solid')}</p>`
 }
}
window.addEventListener('message',event=>{
 const frame=$('#zh-source')
 if(!frame||event.source!==frame.contentWindow)return
 if(event.data?.kind==='zz-tools-state'){
   const button=document.querySelector('[data-story-tools]')
   if(!button||typeof event.data.open!=='boolean')return
   button.hidden=false
   button.setAttribute('aria-expanded',String(event.data.open))
   if(event.data.focusTrigger)button.focus({preventScroll:true})
   return
 }
 if(event.data?.kind==='zz-cn-comments'){storyComments.jump();return}
 if(event.data?.kind==='zz-cn-esc'){closePanel();return}
 if(event.data?.kind!=='zz-cn-link')return
 const u=new URL(event.data.url)
 if(u.origin!==ROOT)return
 const i=Number(frame.dataset.origin)
 if(u.pathname==='/'){visitPage('home');return}
 if(u.pathname.startsWith('/CN')||u.pathname.endsWith('/wechat/')||u.pathname.endsWith('/wechat-new/')){
  visitPage(A[i].series.toLowerCase());return
 }
 if(u.pathname==='/run50/running-map.html'){visitPage('map');return}
 let j=data.cnEditions.findIndex(d=>d.path===u.pathname)
 if(u.searchParams.get('v')==='20260917-clear-colors'&&u.pathname.includes('michigan-meadows-marathon-modern-rail'))j=data.cnEditions.findIndex(d=>d.path.endsWith('/michigan-meadows-marathon-rail-clear-colors.html'))
 if(j<0){window.open(u.href,'_blank','noopener');return}
 const id=j<148?j%74:ZZParents[j-148]
 if(id==null){window.open(u.href,'_blank','noopener');return}
 if(j===Number(frame.dataset.doc)){window.open(u.href,'_blank','noopener');return}
 visitPage('story/'+id+(j===id?'':'/'+j))
})

function setStoryTools(open){
 const frame=document.getElementById('zh-source')
 // An opaque-origin sandbox needs '*' here; only the current story frame is addressed.
 frame?.contentWindow?.postMessage({kind:'zz-tools-set',open},'*')
}
document.addEventListener('click',event=>{
 const button=event.target.closest('[data-story-tools]')
 if(button)setStoryTools(button.getAttribute('aria-expanded')!=='true')
})
document.addEventListener('pointerdown',event=>{
 if(!event.target.closest('[data-story-tools]')&&document.querySelector('[data-story-tools][aria-expanded="true"]'))setStoryTools(false)
})
document.addEventListener('keydown',event=>{
 if(event.key==='Escape'&&document.querySelector('[data-story-tools][aria-expanded="true"]'))setStoryTools(false)
})

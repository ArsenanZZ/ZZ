/* The archive itself runs in an isolated document to keep the original CSS,
   scripts, recording controls, and both embedded timelines together. */
function zhVoiceTitle(i){
  return ZZVoices.current[ZZVoices.home[i]]?.[2] || S[i]?.name || ''
}

function voiceLinks(i){
  const targets=ZZVoices.links[i] || []
  return targets.map((target,part)=>{
    const title=targets.length===1?dirs().voice:tr('Voiceover '+(part+1),'口播'+(part?'下篇':'上篇'))
    return link('voice/'+(part?target:'race-'+i),ico('mic')+title)
  }).join('')
}

function voiceSearch(q){
  if(!String(q).trim())return []
  const rows=[]
  for(const catalog of ['current','legacy']){
    const earlier=catalog==='legacy'
    for(const [key,[i,labelText,title]] of Object.entries(ZZVoices[catalog])){
      if(earlier&&labelText==='阿森男原稿')continue
      const edition=earlier?tr('CR7 archive','早期 CR7'):labelText
      const a=A[i]
      if(match([title,edition,'口播','voiceovers',a?.t,a?.series,a?.city,a?.region,a?.terms].filter(Boolean),q)){
        rows.push(link('voice/'+(earlier?'legacy/':'')+key,label('Voiceover · '+edition,'口播 · '+edition)+esc(title),'textlink'))
      }
    }
  }
  return rows
}

function voices(){
  const legacy=param==='legacy'||param.startsWith('legacy/')
  const key=param.replace(/^legacy\/?/,'')
  const article=key.match(/^race-(\d+)$/)
  const target=article?ZZVoices.links[+article[1]]?.[0]:key
  return voiceScreen(target,legacy)
}
function script(i){return voiceScreen(ZZVoices.home[i],false)}

function voiceScreen(request,legacy){
  const table=legacy?ZZVoices.legacy:ZZVoices.current
  const active=Object.hasOwn(table,request)?request:'welcome'
  return `<style>
  .voice-shell{display:flex;flex-direction:column;height:calc(100vh - var(--header));height:calc(100dvh - var(--header));min-height:420px}
  .voice-shell iframe{width:100%;flex:1;min-height:0;display:block;border:0;background:#151923}
  .voice-wrap{border-bottom:1px solid #d1d1d1}
  .voice-links{display:flex;align-items:center;gap:18px;font-size:14px;flex-wrap:wrap;row-gap:0;padding:3px 0}
  .voice-links a,.voice-links button{display:inline-flex;align-items:center;gap:5px;min-height:38px;font:inherit;font-weight:600;white-space:nowrap}
  .voice-links a:hover,.voice-links button:hover{text-decoration:underline}
  .voice-links .voice-current{color:var(--red)}
  .voice-links .voice-origin{margin-left:auto}
  .voice-links .voice-counts{font-size:13px;color:var(--muted)}
  @media(max-width:900px){.voice-links .voice-counts{display:none}}
  @media(max-width:700px){
   .voice-shell{height:calc(100vh - var(--header) - 42px);height:calc(100dvh - var(--header) - 42px)}
   .voice-links{font-size:13px;gap:0 14px}
   .voice-links .voice-copy span,.voice-links .voice-origin span{display:none}
  }
  </style>
  <section class="voice-shell">
   <div class="voice-wrap"><div id="voice-nav" class="wrap voice-links">${voiceToolbar(legacy,active)}</div></div>
   <iframe id="voice-source" title="${tr('Mandarin voiceover library','中文口播库')}" data-key="${active}" data-library="${Number(legacy)}" referrerpolicy="no-referrer"></iframe>
  </section>`
}

function voiceToolbar(legacy,key){
  const row=(legacy?ZZVoices.legacy:ZZVoices.current)[key]
  const i=row?.[0]
  const url=ROOT+'/run50/'+(legacy?'run50-scripts.html':'run50.html')+(row?'#'+key:'')
  const base=key.replace(/--(?:claude|et|cr7|g4)$|-et$/,'')
  const earlier=[base+'--cr7',base].find(id=>Object.hasOwn(ZZVoices.legacy,id))
  const newer=legacy&&row&&Object.hasOwn(ZZVoices.current,key)
  const copy=tr('Copy script','复制口播')
  const original=tr('Original site','打开原站')
  return link(newer?'voice/'+key:'voice',ico('mic',16)+(newer?tr('Race editions','本场各版本'):tr('Voiceovers','多版本口播')),legacy?'':'voice-current')
    +(!legacy&&earlier?link('voice/legacy/'+earlier,tr('Earlier edition','本场旧稿')):link('voice/legacy',tr('Earlier scripts','早期口播'),legacy?'voice-current':''))
    +(i!=null?link('story/'+i,ico('back',15)+tr('Story','阅读跑记')):'')
    +(row?`<button type="button" class="voice-copy" aria-label="${copy}" title="${copy}">${ico('copy',16)}<span>${copy}</span></button>`
      :`<small class="voice-counts">${legacy?tr('11 original scripts · 55 earlier CR7 scripts','阿森男原稿 11 篇 · 早期 CR7 55 篇'):tr('74 entries · 284 scripts','74 个条目 · 284 份口播稿')}</small>`)
    +`<a href="${esc(url)}" class="voice-origin" target="_blank" rel="noopener" aria-label="${original}" title="${original}"><span>${original}</span>${ico('external',16)}</a>`
}

async function mountVoices(){
  const frame=$('#voice-source')
  if(!frame)return
  const legacy=frame.dataset.library==='1'
  const table=legacy?ZZVoices.legacy:ZZVoices.current
  const filter=legacy?'voice/legacy':'voice'
  const requested=frame.dataset.key
  const toolbar=$('#voice-nav')
  let previous=requested
  const activate=key=>{
    if(!frame.isConnected||!(key==='welcome'||Object.hasOwn(table,key)))return
    if(key!==previous){
      const path=filter+(key==='welcome'?'':'/'+key)
      history.pushState(null,'',pathFor(path));syncUrlMetadata()
      route='voice'
      param=path.slice(6)
      previous=key
    }
    frame.dataset.key=key
    document.title=(table[key]?.[2]||dirs().voice)+' | Arsenan ZZ'
    toolbar.innerHTML=voiceToolbar(legacy,key)
    const copy=toolbar.querySelector('.voice-copy')
    if(copy)copy.onclick=async()=>{
      const panel=frame.contentDocument?.getElementById(key)
      if(!panel)return
      const lines=Array.from(panel.querySelectorAll('.content-body:not([hidden]) .script-row,.voice-manuscript section,.content-body:not([hidden]) .break-line'),n=>n.innerText)
      const text=[panel.querySelector('h1')?.innerText,...lines].filter(Boolean).join('\n\n')
      try{
        if(!lines.length)throw new Error()
        await navigator.clipboard.writeText(text)
        copy.textContent=tr('Copied','已复制')
      }catch{
        copy.textContent=tr('Select to copy','请选中文字复制')
      }
    }
  }
  frame.addEventListener('voicechange',e=>activate(e.detail))
  try{
    const bytes=await (await fetch('/journal/reader/voices-'+Number(legacy)+'.bin')).arrayBuffer()
    const stream=new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))
    const source=await new Response(stream).text()
    if(!frame.isConnected)return
    // Share the same historical map files as the articles. The HTML template
    // keeps its original public URLs and never embeds duplicate image bytes.
    const mapsByPath=new Map()
    A.forEach((a,i)=>{
      if(!a.zhMap)return
      const path=new URL(a.zhMap,ROOT).pathname
      if(!mapsByPath.has(path))mapsByPath.set(path,'history'+i)
    })
    frame.attachRaceMap=(img,[url,alt])=>{
      img.alt=alt
      const key=mapsByPath.get(new URL(url,ROOT).pathname)
      const local=key&&images[key]
      if(local){
        img.addEventListener('error',()=>{img.src=url},{once:true})
        img.src=local.startsWith('data:')?local:new URL(local,location.href).href
      }else img.src=url
    }
    frame.srcdoc=source.replace('__ZZ_LANG__',tr('en','zh')).replace('__ZZ_REQUEST__',requested)
      .replace('[img.src,img.alt]=maps[script.id];','window.frameElement.attachRaceMap(img,maps[script.id]);')
  }catch{
    frame.replaceWith(document.createTextNode(tr('Open the original site to view this library.','请点击「打开原站」阅读口播稿。')))
  }
}

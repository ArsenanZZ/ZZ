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
  .voice-shell iframe{width:100%;flex:1;min-height:0;display:block;border:0;background:white}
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
    if(key==="welcome")syncVoiceAtlas(frame,legacy)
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
    frame.srcdoc=source
      .replace('<html lang="zh-CN">','<html lang="zh-CN" data-theme="light">')
      .replace("const savedTheme = localStorage.getItem('run50-scripts-theme') || 'dark';","let savedTheme='light';try{if(localStorage.getItem('zz-voice-theme-v2')==='dark')savedTheme='dark'}catch{}")
      .replace("localStorage.setItem('run50-scripts-theme', next);","try{localStorage.setItem('zz-voice-theme-v2',next)}catch{}")
      .replace('</head>',()=>'<style>'+voiceLibraryStyle+'</style></head>')
      .replace('__ZZ_LANG__',tr('en','zh')).replace('__ZZ_REQUEST__',requested)
      .replace('[img.src,img.alt]=maps[script.id];','window.frameElement.attachRaceMap(img,maps[script.id]);')
  }catch{
    frame.replaceWith(document.createTextNode(tr('Open the original site to view this library.','请点击「打开原站」阅读口播稿。')))
  }
}

const voiceLibraryStyle=`:root{--pac-chn:#51bb97;--pac-usa:#f8b54b;--pac-ita:#ec785f;--pac-tha:#a3c94f;--pac-sgp:#0288be;--pac-mex:#a687cd}
.atlas-holder{position:relative;isolation:isolate}
.atlas-holder .map-viewport{background:#b7e1f6;overscroll-behavior-x:contain;scrollbar-width:thin}
.pacific-full{display:block;width:100%;height:auto}
.sc-world.scorecard{--wash:#d4effd}
.scorecard.sc-world .pacific-mini{--pac-chn:var(--fill);--pac-usa:var(--fill);--pac-ita:var(--fill);--pac-tha:var(--fill);--pac-mex:var(--fill);--pac-sgp:var(--fill)}
.scorecard.sc-world .pacific-mini [data-country]:not([fill]){fill:#d3dce4;stroke:white;stroke-width:1.05}
.scorecard.sc-world .pacific-mini [data-country][fill],.scorecard.sc-world .pacific-mini .lake{stroke:white;stroke-width:1.4}
.sc-world .mini-atlas{aspect-ratio:2.15}
.pacific-full .lake{fill:#b7e1f6}
.pacific-mini .lake{fill:#d4effd}
.atlas-legend .us-short{display:none}
.pacific .atlas-ink{font-family:AtlasHand,cursive;font-weight:500;text-anchor:middle;fill:#1c333d}
.pacific .name{font-weight:500;letter-spacing:1px;stroke-width:.8;stroke:currentColor;fill:currentColor}
.pacific .cn-name{color:#083d35}
.pacific .us-name{color:#512d11}
.pacific .continent,.pacific .ocean{fill:#40505c;letter-spacing:2px;opacity:.78}
.pacific .ocean{fill:#2d5669}
.pacific .detail{paint-order:stroke;stroke:#b7e1f6;stroke-width:4;stroke-linejoin:round}
.pacific .city-name{stroke-width:5;fill:#172e38}
.pacific .atlas-compass text{stroke:none;fill:#1d4254}
.pacific-mini .continent{display:none}
.pacific-mini .ocean{font-size:24px}
.pacific-mini .atlas-compass{display:none}
.pacific-full a{cursor:pointer}
.pacific-full .atlas-country:hover path,.pacific-full .atlas-country:focus-visible path{filter:brightness(1.06)}
.atlas-pin:hover .pac-pin,.atlas-pin:focus-visible .pac-pin{fill:#7b193c;stroke-width:2.6}
.atlas-tip,.atlas-nearby{position:absolute;z-index:2;max-width:94%;font-size:14px;line-height:1.3}
.atlas-tip{padding:6px 10px;background:#14252f;color:white;pointer-events:none;font-weight:650}
.atlas-nearby{background:white;max-height:min(230px,92%);width:242px;overflow:auto;box-shadow:0 3px 20px #0e2c4255;overscroll-behavior:contain}
.atlas-nearby>div,.atlas-nearby>a{display:flex;justify-content:space-between;align-items:center;padding:10px 12px;border-bottom:1px solid #dfe3e5}
.atlas-nearby>div{position:sticky;top:0;font-weight:bold;background:#f2f8fc}
.atlas-nearby>a:hover{background:var(--wash)}
.atlas-legend,.atlas-legend a,.atlas-note,.atlas-switch{display:flex;align-items:center}
.atlas-note{justify-content:space-between;gap:5px 16px;flex-wrap:wrap;font-size:14px;color:#47525a;line-height:1.35;margin-top:10px}
.atlas-note span+span:before{content:"";display:inline-block;vertical-align:middle;width:8px;height:8px;border-radius:50%;background:#f44834;margin:0 7px 2px 0}
.atlas-legend{gap:5px 30px;flex-wrap:wrap;margin:16px 0 5px;padding:9px 0;border-block:1px solid #d9dfe1}
.atlas-legend a{font-weight:650;gap:4px;font-size:16px;padding-block:7px}
.atlas-legend i{width:14px;height:14px;display:block;margin-right:4px}
.atlas-legend a:hover{text-decoration:underline;color:var(--mark)}
.atlas-legend svg{stroke-width:2.5}
html[data-theme="light"]{--page:#fff;--text:#15191f;--muted:#415265;--soft:#4d6073;--line:#dce2e8;--shadow:none;color-scheme:only light}
html[data-theme="light"] body,html[data-theme="light"] .topbar,html[data-theme="light"] .container,html[data-theme="light"] .welcome-header,html[data-theme="light"] .race-card{background:white;box-shadow:none}
html[data-theme="light"] .rail{background:#f6fafc;border-color:var(--line)}
html[data-theme="light"] .rail a.active,html[data-theme="light"] .rail a:hover{background:#ddecf7;color:#123e66}
html[data-theme="light"] .race-card:hover{background:#f5fafe;border-color:#91adc4}
html[data-theme="light"] .welcome-header{border:0;padding:8px 0 12px}
.zz-maps{margin-bottom:20px}
.zz-pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.zz-maps details{margin-top:16px;border-block:1px solid var(--line)}
.zz-maps summary{cursor:pointer;font-size:16px;font-weight:700;padding:12px 2px}
.zz-maps summary:hover{text-decoration:underline}
.zz-atlas .pacific-full{background:#b7e1f6}
.zz-atlas .atlas-nearby,.zz-atlas .atlas-nearby a{color:#18212c}
.zz-atlas .atlas-legend a{color:var(--text);text-decoration:none}
.zz-atlas .atlas-note{color:var(--muted)}
.zz-atlas .atlas-ink{font-family:"Segoe UI","Microsoft YaHei",sans-serif}
@media(max-width:880px){.zz-pair{grid-template-columns:minmax(0,1fr)}}

html[data-theme="light"] .welcome-title{font-size:clamp(22px,6.8vw,38px);line-height:1.25}
html[data-theme="light"] .rail{padding-top:0}
html[data-theme="light"] .year-divider{font-size:16px;color:#304c68;border-color:var(--line)}
html[data-theme="light"] .rc-num{color:#355370!important}
html[data-theme="light"] .container .header-banner{background:#f2f8fc!important;color:#162b40!important;border-bottom-color:#c2d9ed!important}
html[data-theme="light"] .container .header-banner h1{color:#172637!important;font-size:clamp(24px,3.2vw,38px)}
html[data-theme="light"] .container .header-tag{background:#d8ecf9!important;color:#123e62!important}
html[data-theme="light"] .container .header-subtitle{color:#42566b!important}
html[data-theme="light"] .header-banner :is(a,button):not([aria-current="page"]){background:white!important;color:#164769!important;border:1px solid #c3d6e2!important}
html[data-theme="light"] .header-banner :is(a,button):focus-visible{outline:3px solid #1d729c;outline-offset:1px}
html[data-theme="light"] .container .cue-tag{background:#e0f2f4!important;color:#105657!important;border:1px solid #bee2e4}
html[data-theme="light"] .container .footer{background:#f6f9fc!important;color:#475665!important}
@media(max-width:600px){html[data-theme="light"] .container .header-banner{padding-inline:18px}html[data-theme="light"] .welcome-sub{font-size:14px}}
`

// Only the library home uses current footprints. Maps in the manuscripts are dated.
function syncVoiceAtlas(frame,legacy){
 const doc=frame.contentDocument,html=doc.documentElement
 const board=doc.querySelector('#welcome .voiceover-map-board,#welcome .zz-maps')
 if(!board)return
 if(!board.dataset.watching){
   board.dataset.watching='1'
   new MutationObserver(()=>{if(frame.isConnected&&frame.dataset.key==='welcome')syncVoiceAtlas(frame,legacy)})
     .observe(html,{attributes:true,attributeFilter:['data-lang','data-theme']})
 }
 const {lang,theme}=html.dataset,zh=lang==='zh'
 doc.querySelector('.welcome-sub').textContent=zh?'点选地图上的城市，查看口播、跑记或视频。':'Select a city for voiceovers, stories or films.'
 const mode=lang+':'+theme
 if(board.dataset.mode===mode)return
 const expanded=!!board.querySelector('details[open]')
 board.dataset.mode=mode
 board.className='zz-maps'
 board.setAttribute('aria-label',zh?'跑步足迹':'Running maps')
 board.innerHTML=`<div class="zz-pair"><div data-voice-area="us"></div><div data-voice-area="cn"></div></div>
   <details ${expanded?'open':''}><summary>RunWorld · ${zh?'6 个国家 · '+G.dots.length+' 座城市':'6 countries · '+G.dots.length+' cities'}</summary>
   <div class="zz-atlas"></div></details>`
 const go=path=>{if(typeof visitPage==='function')visitPage(path);else location.hash=path}
 const openVoice=id=>{
   const key=ZZVoices.links[id]?.[0]
   if(!key)return false
   const earlier=legacy&&[key,key+'--cr7'].find(k=>Object.hasOwn(ZZVoices.legacy,k))
   go(earlier?'voice/legacy/'+earlier:'voice/'+key)
   return true
 }
 for(const area of ['us','cn']){
   const box=board.querySelector('[data-voice-area="'+area+'"]')
   mountOriginalMap(box,area,lang,(href,id)=>{if(!openVoice(id))mapClick(href,id,area)},theme,area==='cn'?'paired':'original','updated').then(map=>{
     if(!map)return
     const sync=()=>{
       const d=map.contentDocument
       if(!d?.querySelector('.map-window')||d.getElementById('voice-style'))return
       const style=d.createElement('style')
       style.id='voice-style'
       style.textContent='.run-map-card>div:first-child p,.eyebrow{display:none!important}'+(theme==='light'?'.map-foot b{color:#86500a!important}.run-map-card{background:white!important}':'')
       d.head.append(style)
     }
     map.addEventListener('load',sync,{once:true})
     sync()
   })
 }
 const details=board.querySelector('details'),atlas=board.querySelector('.zz-atlas')
 function draw(){
   if(!details.open||atlas.firstChild)return
   const was=cn
   try{cn=zh;atlas.innerHTML=atlasBlock()}finally{cn=was}
   setupAtlas(atlas.querySelector('.map-space'))
   atlas.addEventListener('click',e=>{
     const anchor=e.target.closest('a')
     if(!anchor||e.defaultPrevented)return
     e.preventDefault()
     const href=anchor.getAttribute('href'),dot=anchor.dataset.dot
     const k=dot??G.dots.findIndex((_,i)=>href===(typeof pathFor==='function'?pathFor('map/world/'+i):'#map/world/'+i))
     if(k>=0){
       const id=G.dots[k].ids.find(id=>ZZVoices.links[id]?.length)
       if(!openVoice(id))go('map/world/'+k)
     }else {
       const path=['map/cn','map/us'].find(p=>href===(typeof pathFor==='function'?pathFor(p):'#'+p))
       go(path||'map/world')
     }
   })
 }
 details.addEventListener('toggle',draw)
 draw()
}

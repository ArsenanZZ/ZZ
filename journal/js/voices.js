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
   .voice-links .voice-copy span{display:none}.voice-links .voice-origin{gap:3px}.voice-links a,.voice-links button{font-size:12px}.voice-links{column-gap:9px}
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
  const original=tr('Race maps','跑步地图')
  return link(newer?'voice/'+key:'voice',ico('mic',16)+(newer?tr('Race editions','本场各版本'):tr('Voiceovers','多版本口播')),legacy?'':'voice-current')
    +(!legacy&&earlier?link('voice/legacy/'+earlier,tr('Earlier edition','本场旧稿')):link('voice/legacy',tr('Earlier scripts','早期口播'),legacy?'voice-current':''))
    +(i!=null?link('story/'+i,ico('back',15)+tr('Story','阅读跑记')):'')
    +(row?`<button type="button" class="voice-copy" aria-label="${copy}" title="${copy}">${ico('copy',16)}<span>${copy}</span></button>`
      :`<small class="voice-counts">${legacy?tr('11 original scripts · 55 earlier CR7 scripts','阿森男原稿 11 篇 · 早期 CR7 55 篇'):tr('74 entries · 284 scripts','74 个条目 · 284 份口播稿')}</small>`)
     +link('map',ico('map',16)+'<span>'+original+'</span>','voice-origin')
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
    else voiceSection(frame,key,legacy)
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
  frame.addEventListener('load',()=>{
    const doc=frame.contentDocument
    if(!doc?.querySelector('#welcome'))return
    const current=()=>doc.querySelector('.main-content .container.active')?.id||'welcome'
    activate(current())
    const observer=new MutationObserver(()=>{
      if(!frame.isConnected){observer.disconnect();return}
      if(current()==='welcome')syncVoiceAtlas(frame,legacy)
      else voiceSection(frame,current(),legacy)
    })
    observer.observe(doc.documentElement,{attributes:true,attributeFilter:['data-lang','data-theme']})
  })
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
      .replace("const savedTheme = localStorage.getItem('run50-scripts-theme') || 'dark';","let savedTheme='light';try{if(localStorage.getItem('zz-voice-theme-v3')==='dark')savedTheme='dark'}catch{}")
      .replace("localStorage.setItem('run50-scripts-theme', next);","try{localStorage.setItem('zz-voice-theme-v3',next)}catch{}")
      .replace('</head>',()=>'<style>'+voiceLibraryStyle+' .voiceover-map-board{display:none!important}</style></head>')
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
.atlas-legend,.atlas-legend a,.atlas-note{display:flex;align-items:center}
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

html[data-theme="light"] .welcome-header{padding-bottom:8px}
.welcome-header .welcome-title{letter-spacing:-.025em}
#voice-facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px;padding:14px 0 20px;margin-bottom:16px;border-bottom:1px solid var(--line)}
#voice-facts button{cursor:pointer;background:none;color:var(--text);font:inherit;font-weight:600;border:0;padding:0;text-align:left}
#voice-facts span{display:flex;justify-content:space-between;align-items:baseline;font-size:18px;gap:4px}
#voice-facts span:last-child{font-size:14px;color:var(--ink)}
#voice-facts strong{font:800 30px/1.1 Arial,sans-serif;letter-spacing:-.035em;color:var(--ink)}
#voice-facts small{font-size:14px;color:var(--muted);font-weight:500;letter-spacing:0}
#voice-facts i,#voice-facts em{display:block;background:#e3e9ef;height:6px;margin:10px 0}
#voice-facts em{margin:0;background:var(--bar)}
#voice-facts button:hover b{text-decoration:underline;text-underline-offset:4px}
.metric-us{--ink:#9b5103;--bar:#ea9b31}
.metric-cn{--ink:#106449;--bar:#43aa88}
.metric-world{--ink:#215f9f;--bar:#4696ec}
[data-theme="dark"] .footprint{--ink:var(--bar)}
.zz-maps .zz-pair>div{min-width:0}
.zz-maps .places{display:flex;align-items:center;flex-wrap:wrap;gap:6px 16px;margin:10px 0 2px}
.zz-maps .places a{display:inline-flex;align-items:center;gap:5px;font-weight:600;font-size:14px;color:var(--text);text-decoration:none;line-height:1.7}
.zz-maps .places a:hover{text-decoration:underline}
.zz-maps .places small{font-weight:600;color:var(--muted)}
.zz-maps .places a:before{content:"";height:8px;width:8px;border-radius:50%;background:#eb5039}
.zz-maps details{margin-top:16px}
.zz-maps summary{font-size:18px;color:var(--text)}
.zz-maps [data-voice-area],.zz-maps details{scroll-margin-top:85px}
.zz-race-tools{margin:0 auto;padding:12px 0 8px;color:var(--text);background:var(--page)}
.header-banner+.zz-race-tools{padding:12px clamp(12px,4%,36px);border-bottom:1px solid var(--line)}
.zz-race-controls{display:flex;flex-wrap:wrap;align-items:center;gap:6px}
.zz-race-controls strong{margin-right:auto;font-size:15px}
.zz-race-controls button{cursor:pointer;background:transparent;color:var(--text);font-size:14px;padding:7px 10px;font-weight:bold;border:1px solid #abbac5}
.zz-race-controls button[aria-expanded=true]{background:#235779;color:#fff;border-color:#235779}
.zz-race-focus{max-width:680px;margin:14px auto 4px}
.zz-race-focus[hidden],.zz-race-tools+.map-section[hidden]{display:none!important}
html[data-theme="light"] .container .dashboard-section{background:#fff!important}
html[data-theme="light"] .header-banner button[data-mode].active,html[data-theme="light"] .header-banner button[data-mode][aria-pressed="true"]{color:white!important;background:#20577f!important}
@media(max-width:650px){
 #voice-facts{gap:12px;padding:10px 0 14px}
 #voice-facts span{font-size:15px;display:block}
 #voice-facts strong{display:block;margin-top:5px;font-size:25px}
 #voice-facts span:last-child{font-size:0}
 #voice-facts small{font-size:12px}
 .zz-race-controls strong{display:none}
 .zz-race-controls button{font-size:13px;padding:8px}
}


`

// The library home and race panels use the same current footprints.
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
 doc.querySelector('.welcome-title').textContent=zh?(legacy?'早期口播':'口播脚本库'):(legacy?'Earlier voiceovers':'Voiceovers')
 doc.querySelector('.welcome-sub').textContent=zh?'点城市读口播稿，也可以按年份选比赛。':'Choose a city on the map or find a race by year.'
 const back=doc.querySelector('a.back');if(back)back.textContent=zh?'返回跑记':'Back to Run50'
 const mode=lang+':'+theme
 if(board.dataset.mode===mode)return
 const expanded=!!board.querySelector('details[open]')
 board.dataset.mode=mode
 board.className='zz-maps'
 board.setAttribute('aria-label',zh?'跑步足迹':'Running maps')
 board.innerHTML=`<div id="voice-facts">${voiceNumbers(zh)}</div>
   <div class="zz-pair"><section><div data-voice-area="us"></div><nav class="places" data-places="us"></nav></section>
   <section><div data-voice-area="cn"></div><nav class="places" data-places="cn"></nav></section></div>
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
   mountFootprintMap(box,area,lang,(href,id)=>{if(!openVoice(id))mapClick(href,id,area)},theme).then(map=>{
     if(!map)return
     const sync=()=>{
       const d=map.contentDocument
       if(!d?.querySelector('.map-window')||d.getElementById('voice-style'))return
       const style=d.createElement('style')
       style.id='voice-style'
       style.textContent='.run-map-card{box-shadow:none!important;border:0!important;border-radius:0!important;padding:0!important}.map-window{margin:6px auto!important}.run-map-card h2{font-size:18px!important}.map-foot{padding-top:5px!important}.map-foot b{font-size:14px!important}'+(theme==='light'?'.map-foot b{color:#86500a!important}.run-map-card{background:white!important}':'')
       d.head.append(style);voiceMilestones(d,zh)
     }
     map.addEventListener('load',sync,{once:true})
     sync()
   })
 }
 const details=board.querySelector('details'),atlas=board.querySelector('.zz-atlas')
 for(const button of board.querySelectorAll('[data-area-choice]')){
   button.onclick=()=>{
    const code=button.dataset.areaChoice
    if(code==='world')details.open=true
    const block=code==='world'?details:board.querySelector('[data-voice-area="'+code+'"]')
    block.scrollIntoView({block:'start',behavior:'instant'})
   }
 }
 const shortcuts={us:[['v0',40],['v2',39],[45,38]],cn:[[69,31],[68,30],[67,29]]}
 for(const [area,places] of Object.entries(shortcuts)){
   const row=board.querySelector('[data-places="'+area+'"]')
   for(const [id,n] of places){
     const city=G.dots.find(d=>d.ids.includes(id))?.city[Number(zh)]
     if(!city)continue
     const item=doc.createElement('a')
     const film=typeof id==='string',seq=zh?'第'+n+(area==='us'?'州':'站'):'#'+n
     if(film&&zh){
       const video=biliMatch(Number(id.slice(1)))
       item.href=video?biliUrl(video):biliSpace
       item.target='_blank';item.rel='noopener'
       item.innerHTML=video?`<small>${seq}</small>${esc(city)}${ico('play',13)}`:`<small>${seq} · ${esc(city)}</small>阿森男的 B 站主页${ico('external',13)}`
       if(video)item.onclick=e=>{
         if(e.button!==0||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return
         e.preventDefault();biliPlay(video)
       }
     }else{
       item.href=film?'https://www.youtube.com/watch?v='+V[Number(id.slice(1))].id:(typeof pathFor==='function'?pathFor('voice/'+ZZVoices.links[id][0]):'#voice/'+ZZVoices.links[id][0])
       item.innerHTML=`<small>${seq}</small>${esc(city)}${film?ico('play',13):''}`
       item.onclick=e=>{e.preventDefault();e.stopPropagation();if(film)movie(Number(id.slice(1)));else openVoice(id)}
     }
     row.append(item)
   }
 }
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

// Use the same race and city indexes for all voiceover editions.
function voicePick(legacy,id,href,area){
 const key=ZZVoices.links[id]?.[0]
 if(!key){if(href)mapClick(href,id,area);return}
 const earlier=legacy&&[key,key+'--cr7'].find(k=>Object.hasOwn(ZZVoices.legacy,k))
 const path=earlier?'voice/legacy/'+earlier:'voice/'+key
 if(typeof visitPage==='function')visitPage(path);else location.hash=path
}
function voiceNumbers(zh){
 const m=raceMetrics(),cityCount=G.dots.length
 return ['us','cn','world'].map((code,j)=>{
   const {done,goal}=m[code]
   const name=(zh?['美国','中国','世界']:['U.S.','China','World'])[j]
   const unit=(zh?['个州','个地区','个国家']:[' states',' regions',' countries'])[j]
   const sub=code==='world'?cityCount+(zh?' 座城市':' cities'):(goal-done)+(zh?(code==='us'?' 州待跑':' 地区待跑'):' to go')
   return `<button type="button" class="footprint metric-${code}" data-area-choice="${code}" aria-label="${name} · ${done}${unit} · ${sub}"><span><b>${name}</b><strong>${done}<small> / ${goal}</small></strong></span><i><em style="width:${done*100/goal}%"></em></i><span>${m[code].title}<small>${sub}</small></span></button>`
 }).join('')
}
function voiceSection(frame,key,legacy){
 const doc=frame.contentDocument
 const id=(legacy?ZZVoices.legacy:ZZVoices.current)[key]?.[0]
 const panel=doc?.getElementById(key)
 if(!panel)return
 // The 2022 Derby has its own five scripts but no paired journal article.
 const derby=id==null&&key.startsWith('script-ky-d2022--')
 if(id==null&&!derby)return
 const where=derby?['Louisville','路易斯维尔']:A[id].city
 const area=derby?'us':({Run50:'us',RunCN:'cn',RunWorld:'world'})[A[id].series]
 if(!area)return
 const back=doc.querySelector('a.back');if(back)back.textContent=doc.documentElement.dataset.lang==='zh'?'返回跑记':'Back to Run50'
 const header=panel.querySelector('.header-banner')||panel.querySelector('h1')?.parentElement
 if(!header)return
 const original=panel.querySelector('.dashboard-section .map-section,.map-section[data-map-slot]')
 const active=panel.querySelector('.zz-race-tools')
 // Some editions clone an earlier panel. DOM cloning does not copy event handlers.
 if(typeof active?.refresh==='function'){active.refresh();return}
 active?.remove()
 const wrap=doc.createElement('section')
 wrap.className='zz-race-tools'
 const region=doc.createElement('div')
 region.className='zz-race-focus'
 const tabs=doc.createElement('div')
 tabs.className='zz-race-controls'
 const place=doc.createElement('strong'),toggle=doc.createElement('button')
 toggle.type='button'
 tabs.append(place,toggle)
 wrap.append(tabs,region)
 if(original){
   original.hidden=true
   original.before(wrap)
 }else header.after(wrap)
 let expanded=!!original,mode=''
 const highlight=()=>{
   const {lang,theme}=doc.documentElement.dataset,zh=lang==='zh'
   const title=zh?'最新足迹':'Latest map'
   const m=raceMetrics()[area]
   const done=m.done+' / '+m.goal
   const name=where[zh?1:0]
   place.textContent=name
   toggle.textContent=title+' · '+done+(expanded?' −':' ＋')
   toggle.setAttribute('aria-expanded',String(expanded))
   region.hidden=!expanded
   if(!expanded||mode===lang+theme&&region.firstChild)return
   mode=lang+theme
   if(area==='world'){
     const prev=cn
     try{cn=zh;region.innerHTML=atlasBlock()}finally{cn=prev}
     setupAtlas(region.querySelector('.map-space'))
     region.addEventListener('click',onWorld)
   }else{
     mountFootprintMap(region,area,lang,(href,i)=>voicePick(legacy,i,href,area),theme).then(map=>{
       if(!map)return
       const update=()=>{
         const d=map.contentDocument
         if(!d?.querySelector('.map-window')||d.querySelector('#race-custom'))return
         const style=d.createElement('style')
         style.id='race-custom'
         style.textContent='.run-map-card>div:first-child,.map-foot{display:none!important}.run-map-card{padding:0!important;background:transparent!important;border:0!important;box-shadow:none!important}'
         d.head.append(style)
         const dots=[...d.querySelectorAll('circle.city-dot')]
         const cities=derby?where:G.dots.filter(x=>x.area===(area==='us'?0:1)&&x.ids.includes(id)).flatMap(x=>x.city)
         for(const el of dots)if(cities.some(v=>v&&el.dataset.mapCity?.includes(v))){
           el.style.cssText+=';stroke:#152332!important;stroke-width:3px!important;fill:#ffc64d!important;'
           const v=el.ownerSVGElement.viewBox.baseVal
           const left=Number(el.getAttribute('cx'))-v.x>v.width*.68
           voicePin(el,name,[left?-36:36,-46])
         }
       }
       map.addEventListener('load',update,{once:true});update()
     })
   }
 }
 function onWorld(e){
   const a=e.target.closest('a')
   if(!a||e.defaultPrevented)return
   e.preventDefault()
   const k=a.dataset.dot,entry=G.dots[+k]?.ids.find(i=>ZZVoices.links[i]?.length)
   if(entry!=null)voicePick(legacy,entry)
   else if(typeof visitPage==='function')visitPage('map/world')
   else location.hash='map/world'
 }
 toggle.onclick=()=>{
   expanded=!expanded
   highlight()
 }
 wrap.refresh=highlight
 highlight()
}



function voicePin(dot,name,direction){
 const d=dot.ownerDocument,svg=dot.ownerSVGElement,ns=svg.namespaceURI
 const create=(tag,attrs,parent)=>{
  const el=d.createElementNS(ns,tag)
  for(const [k,v] of Object.entries(attrs))el.setAttribute(k,v)
  parent.append(el)
  return el
 }
 const x=Number(dot.getAttribute('cx')),y=Number(dot.getAttribute('cy')),vw=svg.viewBox.baseVal
 const scale=vw.width/1000
 const tx=Math.min(vw.x+vw.width-10*scale,Math.max(vw.x+10*scale,x+direction[0]*scale))
 const ty=Math.max(vw.y+23*scale,Math.min(vw.y+vw.height-27*scale,y+direction[1]*scale))
 const g=create('g',{'class':'voice-location','aria-hidden':'true',style:'cursor:pointer'},dot.parentNode)
 const stroke='#123d53',outline='#f8fcff'
 for(const [c,n]of [[outline,4],[stroke,2]])create('path',{d:`M${x} ${y}L${tx} ${ty}`,stroke:c,'stroke-width':n*scale,fill:'none'},g)
 create('circle',{cx:x,cy:y,r:8.8*scale,style:`fill:#ffcd53;stroke:${stroke};stroke-width:${2.7*scale}`},g)
 const readable=name.length>13?18:21
 const label=create('text',{x:tx,y:ty+6*scale,'text-anchor':direction[0]>0?'start':'end',style:`fill:${stroke};stroke:#fff;stroke-width:${6*scale}px;stroke-linejoin:round;paint-order:stroke;font:700 ${readable*scale}px Arial,"Microsoft YaHei",sans-serif;text-shadow:none;letter-spacing:0`},g)
 label.textContent=name
 g.addEventListener('click',event=>{
   event.stopPropagation()
   dot.dispatchEvent(new d.defaultView.MouseEvent('click',{bubbles:true,cancelable:true}))
 })
}
function voiceMilestones(d,zh){
 for(const [key,n,en,title,dx,dy] of [
   ['OK:Tulsa',39,'Tulsa','塔尔萨',-58,26],
   ['MS:Biloxi',40,'Biloxi','比洛克西',-30,54],
   ['cn_heilongjiang:哈尔滨',31,'Harbin','哈尔滨',37,-71],
   ['cn_qinghai:西宁',30,'Xining','西宁',-48,-48]
 ]){
  const dot=d.querySelector('circle.city-dot[data-map-city="'+key+'"]')
  if(dot)voicePin(dot,'#'+n+' '+(zh?title:en),[dx,dy])
 }
}

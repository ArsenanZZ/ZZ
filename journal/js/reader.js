function story(i){
 const a=A[i],to=a.series.toLowerCase(),pos=order.indexOf(i)
 const area=['us','cn','world'][['run50','runcn','runworld'].indexOf(to)]
 const dot=G.dots.findIndex(d=>d.ids.includes(i)&&(d.area!==0||d.n===a.n))
 return `<article class="reader journal">
 <div class="crumb">${link(to,ico('back')+a.series)}<span>${esc(place(i))}${place(i)===pair(a.region)||i===46||i===47?'':' · '+esc(pair(a.region))}</span></div>
 <h1>${esc(headline(i))}</h1>
 <div class="by"><span>By Zhennan Zhang · ${a.words} words</span>${statsLink(i)}</div>
 ${heroimg(i,place(i),'readimg','',true)}${i===18?'<figcaption>Venetian Causeway, Miami · Official race photo</figcaption>':''}
 <div class="readtools">${a.v!=null?vlink(a.v,ico('play')+'Video'):''}${voiceLinks(i)}${link('map/'+area+(dot<0?'':'/'+dot),ico('map')+'Map')}${link('zh/story/'+i,'中文原文')}${fontBtn()}</div>
 <div class="prose" id="article"></div>
 <div class="further">${a.en?ext(a.en,'Earlier English edition '+ico('external',14),'earlier-en'):''}${kicker('Read next','下一篇')}${link('story/'+order[(pos+1)%order.length],esc(headline(order[(pos+1)%order.length]))+ico('arrow',22))}</div></article>`
}

// Preserve the Chinese edition's photo order in the normal document flow.
function photoReader(i,blocks,root){
 const pics=[]
 const article=root.closest('.reader')
 const first=blocks[0]?.photos&&typeof blocks[1]==='string'?[blocks[1],blocks[0],...blocks.slice(2)]:blocks
 function photo(d){
   const n=pics.push(d)-1
   const label=d.caption||place(i)+' · '+(n+1)
   const display=d.local&&images[d.local]||ROOT+(d.small||d.src)
   const full=ROOT+d.src
   const dims=d.w&&d.h?`width="${d.w}" height="${d.h}" style="--shape:${d.w}/${d.h}"`:''
   const still=d.still?`<source media="(prefers-reduced-motion: reduce)" srcset="${esc(ROOT+d.still)}">`:''
   const link=`<a class="snap ${d.kind||''}" href="${esc(full)}" target="_blank" rel="noopener" data-image="${n}" aria-label="Open image ${n+1} · ${esc(label)}"><picture>${still}<img decoding="async" loading="lazy" ${dims} src="${esc(display)}" alt="${esc(label)}" data-full="${esc(full)}"></picture></a>`
   if(d.kind==='emblem'){
     article.querySelector('.by span').insertAdjacentHTML('afterbegin',link)
     return ''
   }
   const caption=d.caption?`<figcaption>${esc(d.caption)}</figcaption>`:''
   return `<figure class="photo-print">${link}${caption}</figure>`
 }
 root.innerHTML=first.map((block,k)=>{
   if(typeof block==='string')return `<p${k===0?' class="opening"':''}>${esc(block)}</p>`
   const photos=block.photos.map(photo).join('')
   return block.archive?`<section class="archive-photos"><h2>From the earlier edition</h2>${photos}</section>`:photos
 }).join('')
 article.addEventListener('click',e=>{
   const open=e.target.closest('[data-image]')
   if(!open||open.classList.contains('unavailable')||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return
   e.preventDefault()
   openPhoto(pics[+open.dataset.image],i)
 })
}
function openPhoto(img,i){
 const d=document.createElement('dialog')
 const full=ROOT+img.src,caption=img.caption||place(i)
 const note=img.original||img.alt||''
 d.className='en-lightbox'
 d.setAttribute('aria-label','Photo viewer')
 d.innerHTML=`<div class="lbbar"><a href="${esc(full)}" target="_blank" rel="noopener">Open original ${ico('external',14)}</a><button aria-label="Close viewer" autofocus>${ico('close',25)}</button></div>
 <div class="lb-image"><img src="${esc(img.local&&images[img.local]||full)}" alt="${esc(caption)}" ${img.small?'data-backup="'+esc(ROOT+img.small)+'"':''}></div>
 <div class="lb-note"><strong>${esc(caption)}</strong>${note&&note!==caption?'<span lang="zh">'+esc(note)+'</span>':''}</div>`
 d.onclick=e=>{if(!e.target.closest('a,.lb-note'))d.close()}
 d.onclose=()=>d.remove()
 document.body.append(d)
 d.showModal()
}
function imageFallback(img){
 const full=img.dataset.full
 const still=img.closest('picture')?.querySelector('source')
 still?.remove()
 if(img.dataset.backup){const url=img.dataset.backup;delete img.dataset.backup;img.src=url;return}
 if(full&&(still||img.src!==full)&&!img.dataset.retried){
   img.dataset.retried='1';img.src=full;return
 }
 if(img.src.split('?')[0].endsWith('.png')&&!img.dataset.jpg){
   img.dataset.jpg='1';img.src=img.src.replace(/\.png(?=$|\?)/,'.jpg');return
 }
 img.classList.add('offline-image');img.closest('.snap')?.classList.add('unavailable')
 img.alt='Image unavailable · '+img.alt
}
async function fillStory(i,v){
 const k='en'+i
 try{
  const raw=contents[k]?Uint8Array.from(atob(contents[k]),s=>s.charCodeAt(0)):await (await fetch('/journal/reader/'+k+'.bin')).arrayBuffer()
  const stream=new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))
  const doc=await new Response(stream).json()
  if(v!==version)return
  photoReader(i,doc,$('#article'))
  registerArticle(i,'en')
 }catch(err){
  if(v===version)$('#article').innerHTML=ext(A[i].en||A[i].cn,'Open the original story','solid')
  console.error('Story unavailable',err)
 }
}

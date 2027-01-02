function story(i){
 const a=A[i],to=a.series.toLowerCase(),pos=order.indexOf(i)
 const area=['us','cn','world'][['run50','runcn','runworld'].indexOf(to)]
 const dot=G.dots.findIndex(d=>d.ids.includes(i)&&(d.area!==0||d.n===a.n))
 return `<article class="reader journal">
 <div class="crumb">${link(homeOf(i),ico('back')+dirs()[homeOf(i)])}<span>${esc(place(i))}${place(i)===pair(a.region)||i===46||i===47?'':' · '+esc(pair(a.region))}</span></div>
 <h1>${esc(headline(i))}</h1>
 <div class="by"><span>By Zhennan Zhang · ${a.words} words</span>${statsLink(i)}</div>
 ${heroimg(i,place(i),'readimg','',true)}${i===18?'<figcaption>Venetian Causeway, Miami · Official race photo</figcaption>':''}
 <div class="readtools">${a.v!=null?vlink(a.v,ico('play')+'Video'):''}${voiceLinks(i)}${link('map/'+area+(dot<0?'':'/'+dot),ico('map')+'Map')}${link('zh/story/'+i,'中文原文')}<button type="button" data-jump-comments>Comments</button>${fontBtn()}</div>
 <div class="prose" id="article"></div>${storyComments.section()}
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

// The legacy English editions already host public Firestore threads. Use the
// same path for all translations and editions, independent of readership consent.
const storyComments=(()=>{
 const root='projects/zhennan-website-comments/databases/(default)/documents'
 const api='https://firestore.googleapis.com/v1/'
 const threadFor=i=>{
   const article=A[i]
   const slug=window.ZZPaths['en/story/'+i].split('/').filter(Boolean).pop()
   const path=article.en?new URL(article.en).pathname:'/run50/wechat-en/'+slug+'.html'
   const key=path.replace(/^\/+|\/+$/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,120)
   return {path,collection:root+'/zzArticleStats/'+key+'/comments'}
 }
 const section=(dialog=false)=>`<${dialog?'dialog':'section'} id="story-comments" class="story-comments" aria-labelledby="comments-heading">
 <h2 id="comments-heading" tabindex="-1">${tr("Comments","评论")}</h2>
 ${dialog?`<button type="button" class="comment-close" aria-label="${tr('Close comments','关闭评论')}">${ico('close',20)}</button>`:''}
 <details class="comment-compose"><summary>${tr("Write a comment","写评论")}</summary>
 <form><fieldset><label>${tr("Nickname","昵称")}<input name="nickname" required maxlength="40" autocomplete="nickname"></label>
 <label>${tr("Public comment","公开留言")}<textarea name="message" rows="3" maxlength="800" required></textarea></label>
 <button type="submit">${tr("Post comment","发表评论")}</button></fieldset></form></details>
 <p class="comment-result" role="status"></p><ol class="comment-list"></ol>
 <p class="comment-list-status" role="status"></p><button type="button" class="comment-more" hidden></button></${dialog?'dialog':'section'}>`
 function jump(){
   document.querySelector('[data-jump-comments]')?.click()
 }
 function mount(i){
   const section=document.getElementById('story-comments')
   if(!section)return
   const select=selector=>section.querySelector(selector)
   const list=select('ol'),form=select('form'),fieldset=select('fieldset')
   const status=select('.comment-list-status'),result=select('.comment-result'),more=select('.comment-more')
   const thread=threadFor(i),shown=new Set(),locale=cn?'zh-CN':'en'
   const send=async(url,options={})=>{
     const res=await fetch(api+url,{credentials:'omit',referrerPolicy:'no-referrer',signal:AbortSignal.timeout(12000),...options})
     if(!res.ok){const error=new Error('Firestore '+res.status);error.status=res.status;throw error}
     return res.json()
   }
   function display(key,name,message,time,first=false){
     if(shown.has(key))return
     shown.add(key)
     const row=document.createElement('li'),author=document.createElement('strong'),when=document.createElement('time'),body=document.createElement('p')
     author.textContent=name
     if(time){
       const date=new Date(time)
       if(Number.isFinite(date.getTime())){when.dateTime=time;when.textContent=date.toLocaleDateString(locale,{year:'numeric',month:'short',day:'numeric'})}
     }
     body.textContent=message
     row.append(author,when,body)
     if(first)list.prepend(row);else list.append(row)
   }
   let next='',loading=false,loaded=false,pending=null
   async function load(){
     if(loading||(loaded&&!next))return
     loading=true;more.hidden=true
     status.textContent=tr('Loading comments…','正在加载评论…')
     try{
       const query=new URLSearchParams({pageSize:'20',orderBy:'createdAt desc'})
       if(next)query.set('pageToken',next)
       const page=await send(thread.collection+'?'+query)
       if(!section.isConnected)return
       for(const doc of page.documents||[]){
         const f=doc.fields
         if(f?.name?.stringValue&&f.message?.stringValue)display(doc.name,f.name.stringValue,f.message.stringValue,f.createdAt?.timestampValue)
       }
       next=page.nextPageToken||'';loaded=true
       status.textContent=shown.size?'':tr('No comments yet.','还没有评论。')
       more.textContent=tr('Older comments','更早的评论');more.hidden=!next
     }catch{
       status.textContent=tr('Comments could not be loaded.','评论暂时无法加载。')
       more.textContent=tr('Try again','重试');more.hidden=false
     }finally{loading=false}
   }
   more.onclick=load
   select('details').ontoggle=e=>{if(e.target.open&&!loaded)load()}
   const dialog=section.tagName==='DIALOG'
   document.querySelector('[data-jump-comments]')?.addEventListener('click',()=>{
     if(dialog){
       if(!section.open)section.showModal()
       if(!loaded)load()
     }
     const heading=select('#comments-heading')
     heading.focus({preventScroll:true})
     if(!dialog)heading.scrollIntoView({block:'start'})
   })
   if(location.origin!=='https://zhennanzhang.com'){
     fieldset.disabled=true
     result.textContent=tr('Posting is available on the live site.','请到正式网站发表评论。')
   }
   form.onsubmit=async event=>{
     event.preventDefault()
     if(fieldset.disabled)return
     const nick=form.elements.nickname,text=form.elements.message
     const name=nick.value.trim(),message=text.value.trim()
     if(!name||!message){result.textContent=tr('Enter a nickname and a comment.','请填写昵称和留言。');(name?text:nick).focus();return}
     if(!pending||pending.name!==name||pending.message!==message)pending={name,message,id:crypto.randomUUID()}
     const doc=thread.collection+'/'+pending.id
     const fields={name:{stringValue:name},message:{stringValue:message},pageTitle:{stringValue:A[i].t[0].slice(0,180)},pagePath:{stringValue:thread.path}}
     const write={update:{name:doc,fields},currentDocument:{exists:false},updateTransforms:[{fieldPath:'createdAt',setToServerValue:'REQUEST_TIME'}]}
     fieldset.disabled=true;result.textContent=tr('Posting…','正在发表…')
     try{
       let time
       try{
         const reply=await send(root+':commit',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({writes:[write]})})
         time=reply.commitTime
       }catch(error){
         // A previous request may have committed even if its reply was lost.
         const existing=await send(doc).catch(()=>null)
         if(existing?.fields?.name?.stringValue!==name||existing?.fields?.message?.stringValue!==message)throw error
         time=existing.fields.createdAt?.timestampValue
       }
       if(!section.isConnected)return
       display(doc,name,message,time,true)
       pending=null;text.value='';result.textContent=tr('Comment posted.','评论已发表。')
       if(loaded&&!next)status.textContent=''
     }catch{
       result.textContent=tr('Posting could not be confirmed. Your text is still here. Try again.','暂未确认发表成功。留言已保留，可以重试。')
     }finally{fieldset.disabled=false}
   }
   if(dialog){
     select('.comment-close').onclick=()=>section.close()
     return
   }
   if('IntersectionObserver' in window){
     const observer=new IntersectionObserver(entries=>{
       if(entries.some(e=>e.isIntersecting)){observer.disconnect();load()}
     },{rootMargin:'250px'})
     observer.observe(section)
     return ()=>observer.disconnect()
   }
   load()
 }
 return {section,jump,mount}
})()

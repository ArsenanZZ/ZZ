// GA4 report reader. The only retained data is a per-tab rollup, cleared on request or reload.
function channelPanel(){
  return `<section class="import-traffic" aria-labelledby="it-head">
<style>
.import-traffic{width:min(100%,1280px);margin:42px auto;padding:20px 0;color:#151c24;background:white;border-top:3px solid #182536;line-height:1.45;--it-blue:#155b9d}
.import-traffic h2{margin:0;font-size:clamp(24px,2.2vw,32px);color:#151c24}
.import-traffic p{font-size:15px;color:#485361;margin:8px 0;max-width:850px}
.import-traffic .it-head,.import-traffic .it-controls,.import-traffic .it-page{display:flex;align-items:center;gap:12px;flex-wrap:wrap;justify-content:space-between}
.import-traffic .it-buttons{display:flex;align-items:center;gap:16px}
.import-traffic .it-file{display:inline-flex;position:relative;overflow:hidden;cursor:pointer;background:var(--it-blue);color:white;padding:10px 18px;font-size:15px;font-weight:bold;border-radius:4px}
.import-traffic .it-file:focus-within{outline:3px solid #67aff2;outline-offset:3px}
.import-traffic .it-file:hover{background:#0a427a}
.import-traffic input[type=file]{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:pointer}
.import-traffic button,.import-traffic a{color:var(--it-blue);font-size:15px;font-weight:bold}
.import-traffic button:disabled{color:#6b7480;cursor:default}
.import-traffic .it-controls:empty{display:none}
.import-traffic .it-controls{margin:20px 0 12px;align-items:flex-end;justify-content:flex-start}
.import-traffic .it-controls label{display:grid;gap:4px;font-size:14px;font-weight:bold;min-width:0;max-width:100%}
.import-traffic select{padding:9px 24px 9px 10px;max-width:min(100%,480px);min-width:0;line-height:1.3;font-family:inherit;font-weight:400;font-size:16px;color:inherit;background:#fff;border:1px solid #b6c1cb;border-radius:4px;text-overflow:ellipsis}
.import-traffic table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:15px;text-align:right;font-variant-numeric:tabular-nums}
.import-traffic td,.import-traffic th{border:0;border-bottom:1px solid #dce3e8;padding:11px 8px;overflow-wrap:anywhere;text-align:right}
.import-traffic th:first-child{text-align:left}
.import-traffic thead,.import-traffic tfoot{background:#eff5fa;font-weight:bold}
.import-traffic tbody th{font-weight:400}
.import-traffic th:not(:first-child){width:clamp(78px,22%,185px)}
.import-traffic .it-bar{display:block;height:4px;margin-top:6px;background:#eaf1f8}
.import-traffic .it-bar i{display:block;height:100%;background:#3281c0}
.import-traffic .it-page{margin:10px 0;font-size:14px}
.import-traffic .it-message:not(:empty){color:#844000;margin:10px 0}
@media(max-width:540px){.import-traffic .it-controls label,.import-traffic select{width:100%}.import-traffic table{font-size:14px}.import-traffic td,.import-traffic th{padding:9px 5px}}
</style>
<div class="it-head"><h2 id="it-head">${tr('Traffic sources','读者从哪里来')}</h2>
<div class="it-buttons"><label class="it-file">${tr('Choose GA4 CSV','选择 GA4 报表')}<input type="file" accept=".csv,text/csv"></label>
<button class="it-clear" type="button" hidden>${tr('Clear','清除')}</button></div></div>
<p>${tr('Choose a Google Analytics CSV with a channel, source or location and Sessions or Views. Add a page path to filter by story. This browser reads the file locally. Nothing is uploaded or saved.','选择含渠道、来源或地区，以及会话数或浏览量的 Google Analytics CSV 报表。加入网页路径可按文章查看。文件只在本机读取，不上传、不保存。')}</p>
<div class="it-message" role="status"></div>
<div class="it-controls"></div><div class="it-result" aria-live="polite"></div></section>`
}

// Only these two entry points are used by the router. No raw CSV, filenames or query strings in the UI.
function startChannels(){trafficCSV.mount()}

const trafficCSV=(()=>{
  let report=null, serial=0
  const base='https://zhennanzhang.com/'
  const norm=x=>String(x||'').normalize('NFKC').toLowerCase().replace(/[\s_\-]/g,'')
  function column(value){
    const h=norm(value).replace(/\((?:defaultchannelgroup|默认渠道组|預設管道群組)\)$/,'')
    if(/^(?:sessions|会话数|会话次数|工作阶段|工作階段|工作階段數|訪問次數)$/.test(h))return 'sessions'
    if(/^(?:views|pageviews|浏览次数|浏览量|浏览数|网页浏览量|页面浏览量|查看次数|瀏覽量|瀏覽次數|觀看次數)$/.test(h))return 'views'
    if(/^(?:pagepath(?:andscreenclass|\+querystring(?:andscreenclass)?)?|pagelocation|(?:页面|网页|網頁)路径(?:[和与及]屏幕(?:类|类别|名称)|\+查询字符串)?|网页位置|網頁路徑(?:和畫面類別|\+查詢字串)?)$/.test(h))return 'path'
    if(/^(?:landingpage(?:\+querystring)?|(?:着陆页|落地页|到达网页|登陆页面|到達網頁|登陸網頁)(?:[+和与](?:查询字符串|查询字串|查詢字串))?)$/.test(h))return 'landing'
    const d=h.replace(/^(?:session|会话(?:级别|级)?(?:的)?|工作階段(?:的)?)/,'')
    if(/^(?:country|国家|国家\/地区|國家\/地區)$/.test(d))return 'country'
    if(/^(?:region|地区|地區|区域|省份)$/.test(d))return 'region'
    if(/^(?:city|城市)$/.test(d))return 'city'
    if(/^(?:source|来源|來源)$/.test(d))return 'from'
    if(/^(?:source\/medium|来源\/(?:广告)?(?:媒介|媒体|媒介类型)|來源\/媒介)$/.test(d))return 'source'
    if(/^(?:primarychannelgroup|主要渠道组|主渠道组|主要管道群組)$/.test(d))return 'primary'
    if(/^(?:defaultchannelgroup|默认渠道组|預設管道群組)$/.test(d))return 'default'
    return ''
  }
  // Decode fields after the header only for columns used in the rollup.
  function* rows(text){
    const keep=new Set()
    let i=text.charCodeAt(0)===0xfeff?1:0
    while(i<text.length){
      if(text[i]==='#'&&!/^#(?:(?:zh|en)\/)?story\//i.test(text.slice(i,i+12))){
        while(i<text.length&&!/[\r\n]/.test(text[i]))i++
      }
      const row=[]
      let n=0
      while(i<text.length){
        const take=!keep.size||keep.has(n)
        let s=''
        if(text[i]==='"'){
          i++
          while(true){
            const end=text.indexOf('"',i)
            if(end<0)throw Error('quotes')
            if(take)s+=text.slice(i,end)
            i=end+1
            if(text[i]!=='"')break
            if(take)s+='"'
            i++
          }
          while(text[i]===' '||text[i]==='\t')i++
          if(i<text.length&&!',\r\n'.includes(text[i]))throw Error('delimiter')
        }else{
          const start=i
          while(i<text.length&&!',\r\n'.includes(text[i]))i++
          if(take)s=text.slice(start,i)
        }
        if(take)row[n]=s.trim()
        n++
        if(text[i]!==',')break
        i++
      }
      if(text[i]==='\r')i++
      if(text[i]==='\n')i++
      if(row.some(Boolean))yield {row,keep}
    }
  }
  function storyLookup(){
    const paths=new Map()
    function parse(s){
      if(!s)return null
      try{
        const u=new URL(s,base)
        const p=decodeURIComponent(u.pathname).replace(/\/+$/,'')
        const hash=decodeURIComponent(u.hash)
        const story=(hash||p).match(/^[#\/](?:(?:zh|en)\/)?story\/(\d+)(?:[/?#]|$)/i)
        if(story&&A[+story[1]])return +story[1]
        if(!/^(?:www\.)?zhennanzhang\.com$/i.test(u.hostname))return null
        return p||null
      }catch{return null}
    }
    A.forEach((a,id)=>{
      for(const s of [a.en,a.cn]){
        const key=parse(s)
        if(typeof key==='string')paths.set(key,id)
      }
    })
    for(const [route,url] of Object.entries(window.ZZPaths||{})){
      const m=/^(?:en|zh)\/story\/(\d+)(?:\/|$)/.exec(route)
      if(!m||!A[+m[1]]||typeof url!=='string')continue
      const key=parse(url)
      if(typeof key==='string')paths.set(key,+m[1])
    }
    return s=>{
      const key=parse(s)
      return typeof key==='number'?key:paths.get(key)??-1
    }
  }
  function count(value){
    const n=(value||'').normalize('NFKC')
    if(!/^(?:\d+|\d{1,3}(?:[,\s]\d{3})+)(?:\.0+)?$/.test(n))return null
    const x=Number(n.replace(/[,\s]/g,''))
    return Number.isSafeInteger(x)?x:null
  }
  function aggregate(text){
    const lookup=storyLookup(), totals=new Map(), ids=new Set()
    let cols,groups,metrics,path,skipped=0,multiple=false,hasChannel=false,hasMetric=false
    const isTotal=s=>/^(?:grandtotals?|totals?|subtotals?|totalresult|totalrow|总计|总数|总和|总计行|合计|小计|總計|合計|總和)$/.test(norm(s).replace(/^\((.*)\)$/,'$1'))
    for(const {row,keep} of rows(text)){
      if(!cols){
        const found={}
        row.forEach((v,i)=>{const k=column(v);if(k)found[k]=i})
        groups=['primary','default','source','from','country','region','city'].filter(k=>k in found)
        path='path' in found?'path':'landing' in found?'landing':''
        metrics=(path==='path'?['views','sessions']:['sessions','views']).filter(k=>k in found)
        if(groups.length)hasChannel=true
        if(metrics.length)hasMetric=true
        if(!groups.length||!metrics.length)continue
        cols=found
        Object.values(cols).forEach(i=>keep.add(i))
        continue
      }
      const names=groups.map(k=>row[cols[k]]||'')
      const page=path?row[cols[path]]:''
      if(!names.some(Boolean)||names.some(isTotal)||isTotal(page))continue
      // A second report block may repeat the same date range or use different columns.
      if(metrics.some(k=>column(row[cols[k]])===k)){multiple=true;break}
      const values=metrics.map(k=>count(row[cols[k]]))
      if(values.some(x=>x===null)){skipped++;continue}
      const id=path?lookup(page):-1
      if(id>=0)ids.add(id)
      const key=JSON.stringify([id,...names])
      if(!totals.has(key))totals.set(key,{names,id,values})
      else{
        const r=totals.get(key)
        values.forEach((v,j)=>r.values[j]+=v)
      }
    }
    if(!cols)return {error:hasMetric&&!hasChannel?'channel':hasChannel&&!hasMetric?'metric':'headers'}
    if(!totals.size)return {error:'empty'}
    return {groups,metrics,path,skipped,multiple,ids:[...ids],rows:[...totals.values()],group:0,id:-1,page:0}
  }
  function message(error){
    switch(error){
      case 'channel':return tr('Add Session source / medium, Session primary channel group or Session default channel group to the export.','此报表缺少来源维度。请在导出时加入会话来源 / 媒介、会话主要渠道组或会话默认渠道组。')
      case 'metric':return tr('Include Sessions or Views in the same report.','请在同一份报表中加入会话数或浏览量。')
      case 'headers':return tr('No matching columns. Export a GA4 CSV with a session channel or source / medium and Sessions or Views.','未找到匹配表头。请从 GA4 导出包含会话渠道或来源 / 媒介，以及会话数或浏览量的 CSV 文件。')
      case 'empty':return tr('No channel rows with valid counts. Check the date range and include detail rows.','没有可汇总的渠道明细。请检查日期范围、明细行和数字格式。')
      default:return tr('Could not read this file. Choose a UTF-8 CSV with comma-separated columns.','无法读取此文件。请选择 UTF-8 编码且用逗号分隔的 CSV 文件。')
    }
  }
  const label=k=>({
    country:tr('Country or region','国家或地区'),region:tr('Region','地区'),city:tr('City','城市'),from:tr('Source','来源'),
    primary:tr('Primary channel group','主要渠道组'),default:tr('Default channel group','默认渠道组'),
    source:tr('Source / medium','来源 / 媒介'),sessions:tr('Sessions','会话数'),views:tr('Views','浏览量')
  })[k]
  function display(panel){
    const get=q=>panel.querySelector(q)
    const controls=get('.it-controls'), result=get('.it-result'), status=get('.it-message')
    controls.onchange=result.onclick=null
    controls.innerHTML=result.innerHTML=status.textContent=''
    get('.it-clear').hidden=!report
    if(!report)return
    if(report.error){status.textContent=message(report.error);return}
    const r=report
    if(typeof param==='string'&&/^\d+$/.test(param)){
      const active=Number(param)
      if(!r.ids.includes(active)){
        status.textContent=tr('This file has no matching path for this story. View the full report under Readership.','文件中没有这篇文章的对应路径。可在阅读统计总览查看整份报表。')
        return
      }
      r.id=active
      r.page=0
    }else if(typeof param==='string'){r.id=-1;r.page=0}
    const option=(i,v,selected)=>`<option value="${i}"${i===selected?' selected':''}>${esc(v)}</option>`
    let html=''
    if(r.groups.length>1)html+=`<label>${tr('Group by','按维度汇总')}<select class="it-group">${r.groups.map((k,i)=>option(i,label(k),r.group)).join('')}</select></label>`
    if(r.ids.length){
      const title=id=>tr(A[id].t[0],A[id].t[1])
      const ids=r.ids.slice().sort((a,b)=>title(a).localeCompare(title(b),tr('en','zh')))
      html+=`<label>${tr('Story','文章')}<select class="it-story">${option(-1,tr('All pages in report','报表中所有页面'),r.id)}${ids.map(i=>option(i,title(i),r.id)).join('')}</select></label>`
    }
    controls.innerHTML=html
    controls.hidden=!html
    controls.onchange=e=>{
      if(e.target.matches('.it-story'))r.id=Number(e.target.value)
      if(e.target.matches('.it-group'))r.group=Number(e.target.value)
      r.page=0
      draw()
    }
    function draw(){
      const fmt=n=>n.toLocaleString(tr('en-US','zh-CN'))
      const map=new Map(),sum=r.metrics.map(()=>0)
      for(const row of r.rows){
        if(r.id!==-1&&row.id!==r.id)continue
        const key=row.names[r.group]||tr('(not set)','（未设置）')
        if(!map.has(key))map.set(key,r.metrics.map(()=>0))
        const counts=map.get(key)
        row.values.forEach((x,i)=>{counts[i]+=x;sum[i]+=x})
      }
      const all=[...map.entries()].sort((a,b)=>b[1][0]-a[1][0]||a[0].localeCompare(b[0]))
      const n=10,first=n*r.page,last=Math.min(first+n,all.length)
      const cells=values=>values.map(x=>`<td>${fmt(x)}</td>`).join('')
      const body=all.slice(first,last).map(([name,v])=>{
        const pct=sum[0]?100*v[0]/sum[0]:0
        return `<tr><th scope="row"><bdi>${esc(name)}</bdi><span aria-hidden="true" class="it-bar"><i style="width:${pct}%"></i></span></th>${cells(v)}</tr>`
      }).join('')
      let output=r.id<0?'':`<p>${link('story/'+r.id,tr('Read this story','阅读这篇文章')+' →')}</p>`
      output+=`<table aria-label="${tr('Traffic by channel','按渠道统计')}"><thead><tr><th scope="col">${label(r.groups[r.group])}</th>${r.metrics.map(k=>`<th scope="col">${label(k)}</th>`).join('')}</tr></thead><tbody>${body}</tbody><tfoot><tr><th scope="row">${tr('Sum of rows','明细合计')}</th>${cells(sum)}</tr></tfoot></table>`
      if(all.length>n)output+=`<div class="it-page"><button type="button" value="-1" ${first?'':'disabled'}>← ${tr('Previous','上一页')}</button>${first+1}–${last} / ${fmt(all.length)}<button type="button" value="1" ${last===all.length?'disabled':''}>${tr('Next','下一页')} →</button></div>`
      const notes=[tr(`Bars show each share of total ${label(r.metrics[0]).toLowerCase()}.`,`横条显示各项占总${label(r.metrics[0])}的比例。`)]
      if(!r.path)notes.push(tr('This report has no page path or landing page, so stories cannot be separated.','报表没有网页路径或着陆页，无法按文章筛选。'))
      else if(!r.ids.length)notes.push(tr('No paths match a story. Export the full story path from the old or new site.','没有路径匹配到文章。请导出新版或旧版文章的完整路径。'))
      else if(r.path==='landing')notes.push(tr('Story filters use the first page of each session.','按文章筛选时，只看以该文为着陆页的会话。'))
      if(r.path==='path'&&r.metrics.includes('sessions'))notes.push(tr('A session that visits several pages may count in several rows.','一次会话访问多个页面时，可能计入多行。'))
      if(r.multiple)notes.push(tr('A second header was found. Only the first table is included.','检测到重复表头，仅汇总第一张表。'))
      if(r.skipped)notes.push(tr(`Skipped ${fmt(r.skipped)} rows with missing or invalid counts.`,`已跳过 ${fmt(r.skipped)} 行缺失或无效的数字。`))
      result.innerHTML=output+`<p>${notes.join(tr(' ',''))}</p>`
    }
    result.onclick=e=>{
      const button=e.target.closest('.it-page button')
      if(!button||button.disabled)return
      r.page+=Number(button.value)
      draw()
      result.querySelector('.it-page button[value="'+button.value+'"]:enabled')?.focus({preventScroll:true})
    }
    draw()
  }
  function mount(){
    const panel=$('.import-traffic')
    if(!panel)return
    const file=panel.querySelector('input[type=file]')
    file.onchange=async()=>{
      const item=file.files[0]
      if(!item)return
      const run=++serial
      file.value=''
      report=null
      display(panel)
      panel.querySelector('.it-message').textContent=tr('Reading report…','正在读取报表…')
      let next
      try{next=aggregate(await item.text())}catch{next={error:'read'}}
      if(serial!==run)return
      report=next
      const current=$('.import-traffic')
      if(current)display(current)
    }
    panel.querySelector('.it-clear').onclick=()=>{
      serial++
      report=null
      display(panel)
      file.focus()
    }
    display(panel)
  }
  return {mount}
})()

const special={
0:['Wind, rain and my 40th state on the Mississippi Gulf Coast','顶风冒雨，在密西西比海岸拿下第 40 州'],
1:['A different cut of my Route 66 marathon','换个方式剪塔尔萨 66 号公路马拉松'],
2:['Running Route 66 in Tulsa, my 39th state','第 39 州，在塔尔萨跑过 66 号公路'],
3:['From the salt flats to a marathon in Xining','从茶卡盐湖到西宁高原马拉松'],
4:['A cold morning in Rocket City','火箭城的冷早晨'],
5:['The slow train to the Lhasa Half Marathon','坐慢火车去跑拉萨半马'],
6:['Above the fall colors on a Red River Gorge zipline','在红河峡谷的秋色里坐滑索'],
7:['Through the old town in Chuxiong','跑进楚雄彝人古镇'],
8:['A race in China’s summer capital','在中国凉都六盘水跑马'],
9:['A few unhurried days in Chengdu','成都，慢慢逛几天'],
10:['One last race in Harbin before flying to the US','从哈尔滨的赛道到飞往美国的航班'],
11:['Rain on the Songhua River in Harbin','雨中跑过松花江'],
12:['Lhasa at 3,650 meters','海拔 3650 米的拉萨半马'],
13:['Road trip to Omaha','自驾去奥马哈跑马拉松'],
14:['A half marathon on the Tibetan Plateau','在青藏高原跑半马'],
15:['From the finish line to the airport in Qinghai','在青海跑完马拉松就去赶飞机'],
16:['A long weekend in Qinghai','青海高原跑马周末'],
17:['Along the Songhua in autumn','秋天的松花江'],
18:['Omaha, my 36th state','第 36 州，内布拉斯加奥马哈'],
19:['Day 20 in the boxing gym','第 20 天，双人打拳'],
20:['Day 13 on a bike in Louisville','第 13 天，在路城骑车'],
21:['Miami at five in the morning','迈阿密早上五点的日出'],
23:['No signal, no Uber and a ride back to Mexico City with strangers','没信号，叫不到车，搭陌生人的车回到墨西哥城'],
24:['I got dragged around Central Park by a New York running club','在中央公园被纽约跑团带着跑'],
25:['Running into the new year in Rome','在罗马跑进新年'],
26:['From the Zócalo to Frida Kahlo’s Blue House','从宪法广场到弗里达的蓝房子'],
27:['Inside the Colosseum in Rome','走进罗马斗兽场'],
28:['A visit to St. Peter’s Basilica','走访圣彼得大教堂'],
29:['A ten-mile run changed my mood','十英里之后，心情好多了'],
34:['A Ronaldo shirt in Messi’s city','穿着C罗球衣跑梅西的主场'],
38:['Into the tunnels and out onto the bridges of Hong Kong','在香港穿隧道、上大桥'],
81:['Chicago in ten minutes, from Grant Park to the finish','十分钟跑芝加哥，从格兰特公园到终点'],
117:['Every mile of Route 66 in two minutes','两分钟看完塔尔萨的每一英里'],
118:['Day 21 under the trees in Beckley Creek Park','第 21 天，贝克利溪公园的树荫'],
121:['A neighborhood gym in Shawnee','肖尼社区的露天健身房'],
124:['An awkward moment at the gym','健身房的尴尬瞬间'],
130:['Miami heat, paella and a beach run','迈阿密热浪、海鲜饭和海滩跑']
}
const vtitle=i=>cn&&/[一-鿿]/.test(V[i].title)?V[i].title:special[i]?pair(special[i]):V[i].title
const voiceName=i=>({33:'Two finishes, one medal in Chicago',18:'When the Leaning Tower finally came into view',10:'A late start at the halfway point in Fargo',28:'Mile 16, mile 19, mile 24. You again?',16:'I ran through the tunnel before the cars did',58:'A Ronaldo shirt in Messi’s backyard',23:'From a baseball field to a soccer stadium by way of the racetrack',37:'After the rain at Disney, where are my keys?',38:'Stopping for photos all the way through Disney World'})[i]||headline(S[i].a)
const allIds=arr=>arr.map((_,i)=>i)
const order=[45,44,43,69,68,67,66,65,42,41,40,39,38,37,36,73,35,64,63,62,72,34,33,32,31,30,29,28,27,26,25,24,23,22,21,20,19,18,17,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1,0,61,60,59,58,57,56,55,54,53,52,51,50,49,48,47,46,71,70]
function titlebar(name,sub=''){return `<div class="titlebar"><h1>${name}</h1>${sub}</div>`}
function tabs(list,sel){return `<div class="tabs">${list.map(([k,t])=>link(k,t,sel===k?'selected':'')).join('')}</div>`}
// Long lists carry on by themselves: this empty mark sits under the cards and growList() in nav.js adds the next ones as it comes near.
const listEnd=max=>page<max?'<div class="listend"></div>':''
// The small number over a RunCN card follows its title: 第3省, and 第14站 for Hong Kong.
const zhNumber=a=>{const n=a.series==='RunCN'&&a.zhTitle.match(/#(第\d+[省站])/);return a.travel?'Travel':n?'RunCN · '+n[1]:esc(a.zhNumber)}
function archiveCard(i){
 const a=A[i]
 return link('story/'+i,heroimg(picMode==='medals'?(cn?a.zhCover:ROOT+a.medal):posterOf(a.cn)||i,place(i),picMode==='medals'?'medal':posterOf(a.cn)?'poster':'')+`<div class="meta"><span>${cn?zhNumber(a):(a.travel?'Travel':a.series)+' / '+place(i)}</span>${viewLabel(i)}</div><h3>${cn?cardTitle(i):headline(i)}</h3>${cn?'<p class="zh-deck">'+esc(a.desc)+'</p>':''}`,'tile')
}
// Combined stories that now have one Chinese article per race: the lists show those articles, the combined page stays at its address.
const splitsOf=i=>(data.splits||[]).filter(s=>s.parent===i)
// "more": some races of that story are not separate yet, so its own card stays too.
const keepsCard=i=>splitsOf(i).some(s=>s.more)
function splitCard(s,small=false){
 const title=esc(s.title).replace(/^(.+?｜)/,'<span class="seriesStart">$1</span>'),to='story/'+s.parent+'/'+s.doc
 if(small)return link(to,title,'textlink')
 return link(to,heroimg(picMode==='medals'?s.cover:posterOf(ROOT+s.path)||s.photo,s.city,picMode==='medals'?'medal':posterOf(ROOT+s.path)?'poster':'')+`<div class="meta"><span>${esc(s.number)}</span></div><h3>${title}</h3><p class="zh-deck">${esc(s.desc)}</p>`,'tile')
}
// RunCN holds finished full marathons and Lhasa; the races marked "travel" (halves, a night run, a tower) are listed on the travel page instead.
const homeOf=(i,doc)=>(doc!=null&&(data.splits||[]).find(s=>s.doc===+doc)||A[i]).travel?'life':A[i].series.toLowerCase()
// RunWorld counts countries. China and the United States stand there with the first city I raced in; those two cards open the same articles as in RunCN and Run50.
function firstCard(f){
 const s=f.doc&&cn?data.splits.find(s=>s.doc===f.doc):null,html=s?splitCard(s):archiveCard(f.art)
 return html.replace(/(<div class="meta"><span>)[^<]*/,(_,a)=>a+(cn?'RunWorld · 第'+f.country+'国':'RunWorld / '+(f.art===46?'China':place(f.art)))).replace(/<h3>.*?<\/h3>/,h=>cn?'<h3>'+esc(f.title).replace(/^(.+?｜)/,'<span class="seriesStart">$1</span>')+'</h3>':h)
}
function listed(section){
 if(section==='runworld')return [...A.flatMap((a,i)=>a.series==='RunWorld'?[[a.n,()=>archiveCard(i)]]:[]),...(data.firsts||[]).map(f=>[f.country,()=>firstCard(f)])].sort((x,y)=>y[0]-x[0]).map(x=>x[1])
 const fits=(i,doc)=>section==='stories'||homeOf(i,doc)===section
 return order.flatMap(i=>[
  ...((!cn||!splitsOf(i).length||keepsCard(i))&&fits(i)?[()=>archiveCard(i)]:[]),
  ...(cn?(data.splits||[]).filter(s=>(s.after??s.parent)===i&&fits(s.parent,s.doc)).reverse().map(s=>()=>splitCard(s)):[])])
}
const coverTabs=()=>`<div class="covertabs" role="group" aria-label="${tr('Cover pictures','封面样式')}">${[['photos',tr('Photos','实拍照片')],['medals',tr('Medal covers','勋章封面')],...(cn?[['posters','海报封面']]:[])].map(([k,t])=>`<button data-action="artwork" data-covers="${k}" aria-pressed="${k===(cn||picMode!=='posters'?picMode:'photos')}">${t}</button>`).join('')}</div>`
function archive(){
 const additions=freshStories.filter(s=>route==='stories'||s.series.toLowerCase()===route)
 const cards=listed(route)
 return `<div class="wrap inside">${titlebar(dirs()[route],coverTabs())}
 ${tabs(['stories','run50','runcn','runworld'].map((k,i)=>[k,dirs()[k]+' '+(listed(k).length+freshStories.filter(s=>i===0||s.series.toLowerCase()===k).length)]),route)}
 ${sectionMeter()}<div class="row3 archive">${additions.map(s=>newsCard(s)).join('')}${cards.slice(0,page).map(card=>card()).join('')}</div>${listEnd(cards.length)}</div>`
}
function biliDirectory(){
 const vertical=route==='vertical'
 const topic=param==='run'?'running':param==='life'?'life':''
 const videos=biliList(topic,vertical?true:null)
 const categories=[['','全部'],['run','跑步'],['life','生活与旅行']]
 const cards=videos.length
  ? `<div class="${vertical?'vgrid':'row3'} archive">${videos.slice(0,page).map(v=>biliCard(v)).join('')}</div>${listEnd(videos.length)}`
  : '<p>此分类暂无已收录的 B 站视频。</p>'
 return `<div class="wrap inside">${titlebar(dirs().watch,biliChannel('阿森男的 B 站空间 '+ico('external',14),'ytdir'))}
 ${tabs([['watch','全部视频 · '+biliList().length],['vertical','竖屏视频 · '+biliList('',true).length]],route)}
 <div class="cat">${categories.map(([key,name])=>link(route+(key?'/'+key:''),name,key===param?'sel':'')).join('')}</div>
 ${cards}
 ${biliChannel('去 B 站浏览全部'+ico('external',16),'solid')}</div>`
}
function watch(){
 if(cn)return biliDirectory()
 const vert=route==='vertical'
 const ids=videoOrder().filter(i=>!V[i].unknown&&V[i].vertical===vert&&(!param||V[i].topic===param))
 const c=tr('All','全部'),r=tr('Running','跑步'),l=tr('Life & travel','生活与旅行')
 return `<div class="wrap inside">${titlebar(dirs().watch,ext(YT,yt+' ArsenanRunRun '+ico('external',14),'ytdir'))}
 ${tabs([['watch',tr('Landscape','横屏')+' · '+V.filter(v=>!v.vertical&&!v.unknown).length],['vertical',tr('Portrait','竖屏')+' · '+V.filter(v=>v.vertical).length]],route)}
 ${!vert&&!param?newVideos.filter(i=>V[i].unknown).map(i=>vlink(i,label('New on YouTube','YouTube 新片')+esc(vtitle(i)),'textlink')).join(''):''}
 <div class="cat">${[[c,''],[r,'run'],[l,'life']].map(([t,p])=>link(route+(p?'/'+p:''),t,p===param?'sel':'')).join('')}</div>
 <div class="${vert?'vgrid':'row3'} archive">${ids.slice(0,page).map(i=>vcard(i)).join('')}</div>${listEnd(ids.length)}
 ${ext(YT+(vert?'/shorts':'/videos'),tr('Browse on YouTube','去 YouTube 浏览全部')+ico('external',16),'solid')}</div>`
}
function life(){
 const vertical=cn?biliList('life',true):[]
 const films=cn?biliList('life').filter(v=>!vertical.includes(v)).slice(0,6).map(v=>biliCard(v)).join(''):[9,6,26,27,52,29].map(i=>vcard(i)).join('')
 const clips=cn?vertical.slice(0,5).map(v=>biliCard(v)).join(''):[118,119,120,122,127].map(i=>vcard(i)).join('')
 return `<div class="wrap inside">${titlebar(dirs().life)}
 <div class="split"><div>${tile(69,'69-157',headline(69),cn?esc(A[69].desc):'I was due to fly out on Monday. The Harbin Marathon was on Sunday. That gave me one more night at home.')}</div>
 <div>${tile(11,11)}${textStory(42)}${textStory(63)}${textStory(73)}${ext(ROOT+'/run50/mainly-marathons-new-england-2026-guide.html',label('Guide','攻略')+tr('Six days in New England','新英格兰六日跑旅行程')+ico('external',14),'textlink')}</div></div>
 <section class="below"><div class="bar"><h2>${tr('Races along the way','路上的比赛')}</h2></div><div class="row3">${listed('life').map(card=>card()).join('')}</div></section>
 ${films?`<section class="below">${bar(tr('Travel films','旅行视频'),'watch/life')}<div class="row3">${films}</div></section>`:''}
 ${clips?`<section class="below">${bar(tr('Everyday life','生活片段'),'vertical/life')}<div class="row5">${clips}</div></section>`:''}</div>`
}
function fontBtn(){return `<button data-action="size" aria-label="${tr('Change text size','切换字号')}">Aa</button>`}
const groups=[
 ['Engineering','工程',[
 ['Structural design','结构设计','this-is-me/structural-design/'],['Battery simulation','电池仿真','battery-simulation/'],['Finite element analysis','有限元分析','this-is-me/fea-simulation/'],['Mechanical testing','力学测试','this-is-me/mechanical-testing/'],['3D printing','3D 打印','this-is-me/3d-printing/'],['Publications','学术论文','this-is-me/publications/']]],
 ['Water treatment','水处理',[
 ['Water hub','水处理资料','water/'],['Reverse osmosis','反渗透指南','ro/RO-Complete-Guide-EN.html'],['How RO systems work','反渗透系统原理','ro/ro-system-explained.html'],['NSF standards','NSF 标准','nsf/'],['Drinking water guide','饮用水指南','nsf/nsf-water-guide-codex.html'],['Water softeners','软水机','water-softener/'],['Valve study','阀门研究','water-softener/softener-valve-analysis-en.html'],['Softener comparison','软水机对比','Softener-Water/']]],
 ['WQA','WQA 展会',[
 ['2026 Expo','2026 展会报告','wqa/WQA_2026_Expo_Observation_Report_EN.html'],['Presentations','演讲摘要','wqa/WQA_2026_Presentations_Summary-V2.html'],['DROP research','DROP 调研','wqa/DROP_Research_Report_EN.html'],['EZsalt research','EZsalt 调研','wqa/EZsalt_Research_Report_2_EN.html']]],
 ['Reading','阅读',[
 ['Reading shelf','阅读书架','reading/'],['Atomic Habits','原子习惯','reading/atomic-habits-full-english.html'],['Study cards','读书卡片','reading/atomic-habits-bloom-cards.html'],['Nano IC','半导体笔记','reading/nano-ic.html'],['Manufacturing study','制造工艺','reading/nano-ic-manufacturing-study.html'],['Equipment handbook','设备手册','reading/nano-ic-manufacturing-handbook-detailed.html'],['Illustrated guide','图解手册','reading/nano-ic-pages/']]],
 ['More links','其他入口',[
 ['About Zhennan','关于我','this-is-me/'],['Training','马拉松训练','this-is-me/marathon/'],['Facebook stories','Facebook 故事','run50/facebook/'],['Chinese archive','中文原版','CN/'],['English archive','英文原版','run50/wechat-en/'],['Earlier translations','早期译文','run50/stories/english/'],['Running hub','跑步旧站','run50/'],['Trip planner','旅行计划','run50/mainly-marathons-new-england-2026-guide.html']]]]
function others(){return `<div class="wrap inside">${titlebar(dirs().others,link('reading',eyeIcon+dirs().reading+ico('right',15),'stats-link'))}<div class="row3">${groups.map(([e,z,links])=>`<section>${bar(tr(e,z))}${links.map(([en,zh,p])=>ext(ROOT+'/'+p,tr(en,zh)+ico('external',15),'out')).join('')}</section>`).join('')}</div></div>`}

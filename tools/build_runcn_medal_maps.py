"""RunCN article maps in the look of the site's own China map (RunCN · 中国马拉松地图, user 2026-12-31):
warm paper provinces, six flat colours for the ones already run, LXGW WenKai hand lettering, red city dots,
plus the race's cartoon medal on its ribbon and an arrow, as on the Run50 maps.

Source map: journal/reader/map-18622e9d7709.bin (page) and map-cb86d9e164d9.bin (lettering and colours).
Usage: python tools/build_runcn_medal_maps.py [key ...]     Output: assets/runcn-medal-maps-20261231/<key>.jpg
"""
import base64,gzip,json,math,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
import build_medal_maps as m
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/runcn-medal-maps-20261231'
git=lambda p:subprocess.run(['git','show','HEAD:'+p],cwd=ROOT,capture_output=True,check=True).stdout
# key: station, caption (province, city), arrow, arrow ink, ribbon, ribbon edge, medal side (left for the western races), route in map units (x,y = the city)
MAPS={
 'liupanshui':(27,('贵州','六盘水'),'road','#1f5fae','#1f63c8','#ffffff','left','M239 965 C420 1024 605 926 ${x-28} ${y+2}'),
 'hongkong':(26,('中国','香港'),'diamond','#c22a55','#23242e','#ffffff','right','M1480 1000 C1420 1150 1215 1118 ${x+26} ${y+24}'),
 'yuanan':(1,('湖北','远安'),'rope','#d4461e','#f0652b','#ffd84a','right','M1525 614 C1440 730 1400 742 1330 752 S1150 872 ${x+30} ${y+12}'),
 'wuhan17':(2,('湖北','武汉'),'plank','#1f5fd0','#ffd21f','#1f5fd0','right','M1525 614 C1470 732 1400 740 1330 742 C1230 748 1180 860 ${x+34} ${y+24}'),
 'changzhi17':(4,('山西','长治'),'kernel','#c2501a','#2f9a4e','#ffffff','right','M1525 614 C1440 668 1330 672 1220 660 S1080 634 ${x+34} ${y+14}'),
 'wuhan18':(12,('湖北','武汉'),'plank','#d6412e','#ffd21f','#1f54bd','right','M1525 614 C1470 732 1400 740 1330 742 C1230 748 1180 860 ${x+34} ${y+24}'),
 'xian':(13,('陕西','西安'),'plank','#8a2f5c','#2450c8','#8fc63a','left','M239 940 C330 752 600 716 ${x-34} ${y+3}'),
 'guiyang':(15,('贵州','贵阳'),'bounce','#1d7a4f','#d8282c','#ffffff','left','M239 965 C400 1050 620 1010 ${x-30} ${y+6}'),
 'lanzhou':(14,('甘肃','兰州'),'wave','#b8651a','#2a7fd0','#f4c23a','left','M239 940 C420 985 560 800 ${x-30} ${y+14}'),
 'wuxi':(11,('江苏','无锡'),'dots','#c2407e','#1f4fb8','#f4d84a','right','M1526 722 C1470 736 1400 733 ${x+34} ${y+1}'),
 'xiamen':(10,('福建','厦门'),'wave','#1c5f9e','#3a9fd0','#f29a2c','right','M1529 712 C1568 930 1420 892 ${x+36} ${y-16}'),
 'harbin17':(6,('黑龙江','哈尔滨'),'dash','#d8262c','#f2b52e','#ffffff','right','M1562 448 C1571 282 1445 224 ${x+36} ${y-2}'),
 'harbin18':(6,('黑龙江','哈尔滨'),'dash','#1c6fb0','#d8262c','#ffffff','right','M1562 448 C1571 282 1445 224 ${x+36} ${y-2}'),
 'hefei17':(3,('安徽','合肥'),'zigzag','#c8282e','#5cc01e','#1f4fb4','right','M1525 606 C1440 586 1330 600 1280 660 S1220 744 ${x+34} ${y+2}'),
 'ordos17':(5,('内蒙古','鄂尔多斯'),'bounce','#b8323c','#3a424e','#ffc83a','right','M1525 600 C1450 480 1330 444 1190 438 S1070 462 ${x+32} ${y-8}'),
 'guangan':(7,('四川','广安'),'road','#b3262f','#f2b91e','#ffffff','left','M239 965 C420 1080 640 1010 ${x-26} ${y+20}'),
 'yichang':(8,('湖北','宜昌'),'wave','#1a6f86','#d9323c','#2458b0','right','M1525 614 C1440 730 1400 742 1330 752 S1150 872 ${x+30} ${y+12}'),
 'changsha':(9,('湖南','长沙'),'stripe','#c2410f','#d8303a','#ffffff','right','M1529 712 C1470 862 1300 800 ${x+32} ${y-6}'),
 'guilin':(25,('广西','桂林'),'dots','#15707a','#ffffff','#1e9aa6','right','M1529 712 C1519 1141 1201 975 ${x+32} ${y+2}'),
 'xiangyang':(24,('湖北','襄阳'),'lane','#1c6b4a','#c8242c','#ffd24a','right','M1525 614 C1318 624 1132 619 ${x+30} ${y-10}'),
 'harbin26':(31,('黑龙江','哈尔滨'),'rail','#6b3fb8','#f2602a','#ffd24a','right','M1562 448 C1571 282 1445 224 ${x+36} ${y-2}'),
 'xining':(30,('青海','西宁'),'wave','#1f63c8','#1f63c8','#ffd24a','left','M239 926 C547 956 605 770 ${x-10} ${y+34}'),
 'lhasa':(29,('西藏','拉萨'),'road','#1f4fae','#d8a21c','#ffffff','left','M239 951 C322 975 390 926 ${x-6} ${y+34}'),
 'chuxiong':(28,('云南','楚雄'),'road','#1d7a4f','#d8282c','#ffffff','left','M239 965 C390 1043 547 1004 ${x-30} ${y+2}'),
}
RAN=(4,5,6,7,9,10,11,12,14,15,17,18,20,23,24,25,26,27,28,29,30,31) # old station ids that stay in RunCN
FULL={'guiyang':(4,5,6,7,9,10,11,12,14,15),'harbin18':(4,5,6,7,9,10,11,12,14)} # finished full marathons only, in the order he ran them (user 2027-01-02: RunCN keeps full marathons and Lhasa)
STATIONS=json.loads(git('tools/data/runcn-map-timeline.json'))['stations']
# Albers conic projection (25N, 47N, 105E), the one on Chinese wall maps. The site's own map plots raw longitude and latitude, which makes the country look wide and flat (user 2027-01-01)
SCALE,X0,Y0=17.3,374,353 # map units per degree, where 105E 36N lands
_n=(math.sin(math.radians(25))+math.sin(math.radians(47)))/2;_c=math.cos(math.radians(25))**2+2*_n*math.sin(math.radians(25))
def project(lon,lat):
    rho=lambda f:math.sqrt(_c-2*_n*math.sin(math.radians(f)))/_n
    a=_n*math.radians(lon-105);return X0+SCALE*math.degrees(rho(lat)*math.sin(a)),Y0+SCALE*math.degrees(rho(lat)*math.cos(a)-rho(36))
PROJ='''const SC=@SC,rad=Math.PI/180,pn=@PN,pc=@PC,rho=f=>Math.sqrt(pc-2*pn*Math.sin(f*rad))/pn,P=(X,Y)=>{const a=pn*(70+X/11.8-105)*rad,q=rho(55-Y/15);return [@X0+SC*q*Math.sin(a)/rad,@Y0+SC*(q*Math.cos(a)-rho(36))/rad];};
 svg.querySelectorAll('path').forEach(p=>/[a-zC]/.test(p.getAttribute('d'))||p.setAttribute('d',p.getAttribute('d').replace(/(-?[\\d.]+)[ ,]+(-?[\\d.]+)/g,(m,a,b)=>P(+a,+b).map(v=>v.toFixed(1)).join(' '))));
 svg.querySelectorAll('circle').forEach(c=>{const q=P(+c.getAttribute('cx'),+c.getAttribute('cy'));c.setAttribute('cx',q[0].toFixed(1));c.setAttribute('cy',q[1].toFixed(1));});
 svg.querySelectorAll('text').forEach(e=>{const q=P(+e.getAttribute('x'),+e.getAttribute('y')),n=NUDGE[e.dataset.label||e.textContent.trim()]||[0,0],a=/rotate\\((-?[\\d.]+)/.exec(e.getAttribute('transform')||'');q[0]+=n[0];q[1]+=n[1];
  for(const z of [e,...e.querySelectorAll('tspan')]){z.setAttribute('x',q[0]);z.setAttribute('y',q[1]);}if(a)e.setAttribute('transform','rotate('+a[1]+' '+q[0]+' '+q[1]+')');
  if(e.dataset.label)for(const k of ['font-size','textLength'])if(e.hasAttribute(k))e.setAttribute(k,parseFloat(e.getAttribute(k))*1.1);});
 svg.querySelectorAll('rect').forEach(e=>{for(const [k,v] of [['x',-300],['y',-300],['width',1500],['height',1400]])e.setAttribute(k,v);});
'''
NUDGE={'heilongjiang':(9,0),'henan':(-12,-3),'jiangsu':(3,7),'taiwan':(-12,-4),'渤海':(-15,-52),'黄海':(-131,-36),'东海':(-90,16)} # label: shift in map units
K=934/1722 # the medal, arrow and caption are drawn in Run50 map units (1722 wide)
def html(key):
    n,cap,style,ink,rib,edge,side,path=MAPS[key];done=[s for s in STATIONS if s['station'] in (FULL.get(key) or [x for x in RAN if x<=n])];here=next(s for s in STATIONS if s['station']==n)
    photo=ROOT/f'tools/data/runcn-medals/{key}-medal.png';im=Image.open(photo);k=min(250/im.width,235/im.height);href='data:image/png;base64,'+base64.b64encode(photo.read_bytes()).decode()
    m.LOOK[key]=(style,cap,m.INK,rib,edge);art=f'<path id="route" d="{path}" fill="none"/>'+f'<g transform="translate({-1490 if side=="left" else 0} {222 if side=="left" else -82})">'+m.badge(key,href,im.width*k,im.height*k)+'</g>'
    arrow=m.ARROW.replace('@NEW',"['trail','dots','diamond','rail','strings','wind','rope','wave','zigzag','bounce','dashdot','kernel','stripe','plank','lane','chute']").replace('@STYLE',style).replace('@INK',ink)
    x,y=project(here['lon'],here['lat']);x,y=(x+64)/K,(y-18)/K
    js='''window.addEventListener('load',()=>{const svg=document.querySelector('#runcn-china-map-mini svg'),keep=@KEEP,cities=@CITIES,NUDGE=@NUDGE;
 @PROJ svg.querySelectorAll('path[id^="cn_"]').forEach(p=>{if(!keep.includes(p.id))p.setAttribute('fill','#fff8e6');});
 // China has to stand out at phone size (user 2027-01-01): pale neighbours, cream provinces, one thick dark line round the whole country
 svg.querySelectorAll('path[id^="bg_"]').forEach(p=>{p.setAttribute('fill','#d5dfe2');p.setAttribute('stroke','#b9c6cb');});
 const first=svg.querySelector('path[id^="cn_"]'),rim=document.createElementNS('http://www.w3.org/2000/svg','g');
 svg.querySelectorAll('path[id^="cn_"]').forEach(p=>{const q=p.cloneNode(true);q.removeAttribute('id');q.removeAttribute('class');q.removeAttribute('style');q.setAttribute('fill','#2b2f3a');q.setAttribute('stroke','#2b2f3a');q.setAttribute('stroke-width','4.6');q.setAttribute('stroke-dasharray','none');rim.appendChild(q);});first.parentNode.insertBefore(rim,first);
 svg.querySelectorAll('[data-map-city]').forEach(c=>{if(!cities.includes(c.dataset.mapCity))c.remove();});
 const near=new Set([...svg.querySelectorAll('.city-dot')].map(c=>c.getAttribute('cx')+','+c.getAttribute('cy')));
 svg.querySelectorAll('.city-dot-glow').forEach(c=>{if(!near.has(c.getAttribute('cx')+','+c.getAttribute('cy')))c.remove();});svg.querySelectorAll('.city-hit').forEach(c=>c.remove());svg.querySelectorAll('.city-dot-glow').forEach(c=>{c.setAttribute('fill','#ff3b30');c.setAttribute('fill-opacity','.3');});
 const x=@X,y=@Y,g=document.createElementNS('http://www.w3.org/2000/svg','g');g.setAttribute('transform','translate(-64 18) scale(@K)');g.innerHTML=`@ART`;svg.appendChild(g);
 // the South China Sea goes into a small box in the corner, as on printed maps, so the country itself fills the picture (user 2027-01-01: not so much sea)
 if(@RIGHT)svg.querySelectorAll('text').forEach(t=>{if(t.textContent.trim()==='日本')t.remove();}); // the medal hangs there
 const sea=[...svg.querySelectorAll('text')].filter(t=>/^(南海|South China Sea)$/.test(t.textContent.trim())),hand=sea[0].cloneNode(true);sea.forEach(t=>t.remove());
 const NS='http://www.w3.org/2000/svg',mk=(n,o,to)=>{const e=document.createElementNS(NS,n);for(const k in o)e.setAttribute(k,o[k]);to.appendChild(e);return e;};
 const ix=748,iy=544,iw=110,ih=146,vw=17.4*SC,vh=vw*ih/iw,box=mk('svg',{x:ix,y:iy,width:iw,height:ih,viewBox:[P((114-70)*11.8,0)[0]-vw/2,P((114-70)*11.8,(55-23.4)*15)[1],vw,vh].join(' ')},svg);
 mk('rect',{x:-500,y:-500,width:3000,height:3000,fill:'#a9d8f0'},box);
 svg.querySelectorAll('path[id^="bg_"]').forEach(p=>{const q=p.cloneNode(true);q.removeAttribute('id');q.setAttribute('stroke-width','2');box.appendChild(q);});
 box.appendChild(rim.cloneNode(true));svg.querySelectorAll('path[id^="cn_"]').forEach(p=>{const q=p.cloneNode(true);q.removeAttribute('id');box.appendChild(q);});
 svg.querySelectorAll('circle[fill="#5588aa"]').forEach(c=>{c.setAttribute('r','5');c.setAttribute('fill','#2b2f3a');c.setAttribute('opacity','.85');box.appendChild(c);});
 mk('rect',{x:ix,y:iy,width:iw,height:ih,fill:'none',stroke:'#2b2f3a','stroke-width':2.2},svg);
 hand.textContent='南海诸岛';for(const [k,v] of [['x',ix+iw-6],['y',iy+ih-7],['text-anchor','end'],['font-size',13]])hand.setAttribute(k,v);hand.removeAttribute('transform');hand.style.fontSize='13px';svg.appendChild(hand);
 svg.setAttribute('viewBox','-64 12 934 690');svg.setAttribute('preserveAspectRatio','none');svg.removeAttribute('class');svg.setAttribute('style','position:fixed;left:0;top:0;width:1200px;height:886px;z-index:9');
 document.body.replaceChildren(svg);document.body.style.cssText='margin:0;background:#a9d8f0';@ARROW
 const star=document.createElementNS('http://www.w3.org/2000/svg','path');let d='';for(let i=0;i<10;i++){const r=i%2?8.5:21,a=Math.PI*i/5;d+=(i?'L':'M')+(x+r*Math.sin(a)).toFixed(1)+' '+(y-r*Math.cos(a)).toFixed(1);}
 star.setAttribute('d',d+'Z');star.setAttribute('fill','#ff3b30');star.setAttribute('stroke','#fff');star.setAttribute('stroke-width','4');star.setAttribute('stroke-linejoin','round');star.setAttribute('paint-order','stroke');g.appendChild(star);});'''
    for a,b in(('@KEEP',json.dumps(sorted({s['province'] for s in done}))),('@CITIES',json.dumps([f"{s['province']}:{s['city']}" for s in done],ensure_ascii=False)),('@X',f'{x:.1f}'),('@Y',f'{y:.1f}'),('@K',f'{K:.5f}'),('@RIGHT',json.dumps(side=='right')),('@NUDGE',json.dumps(NUDGE)),('@PROJ',PROJ.replace('@SC',str(SCALE)).replace('@PN',repr(_n)).replace('@PC',repr(_c)).replace('@X0',str(X0)).replace('@Y0',str(Y0))),('@ARROW',arrow),('@ART',art)):js=js.replace(a,b)
    page=gzip.decompress(git('journal/reader/map-18622e9d7709.bin')).decode();look=gzip.decompress(git('journal/reader/map-cb86d9e164d9.bin')).decode()
    return page.replace('</body>','<script>'+look+'</script><script>'+js+'</script></body>')
def main(key):
    OUT.mkdir(exist_ok=True);tmp=Path(tempfile.mkdtemp());page=html(key)
    page=page.replace('ZZLANG','zh').replace('ZZTHEME','light').replace('ZZPROGRESS','updated');(tmp/'map.html').write_text(page,'utf8')
    subprocess.run([str(m.maps.CHROME),'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run',f'--user-data-dir={tmp/"profile"}','--force-device-scale-factor=2','--window-size=1200,886','--virtual-time-budget=6000',f'--screenshot={tmp/"map.png"}',(tmp/'map.html').as_uri()],check=True,timeout=60,capture_output=True)
    im=Image.open(tmp/'map.png').convert('RGB').resize((1764,1303),Image.LANCZOS);im.save(OUT/f'{key}.jpg',quality=95,subsampling=0);return key,im.size
if __name__=='__main__':
    with ThreadPoolExecutor(3) as e:
        for r in e.map(main,sys.argv[1:] or MAPS):print(*r)

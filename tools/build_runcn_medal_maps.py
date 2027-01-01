"""RunCN article maps in the look of the site's own China map (RunCN · 中国马拉松地图, user 2026-12-31):
warm paper provinces, six flat colours for the ones already run, LXGW WenKai hand lettering, red city dots,
plus the race's cartoon medal on its ribbon and an arrow, as on the Run50 maps.

Source map: journal/reader/map-18622e9d7709.bin (page) and map-cb86d9e164d9.bin (lettering and colours).
Usage: python tools/build_runcn_medal_maps.py [key ...]     Output: assets/runcn-medal-maps-20261231/<key>.jpg
"""
import base64,gzip,json,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
import build_medal_maps as m
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/runcn-medal-maps-20261231'
git=lambda p:subprocess.run(['git','show','HEAD:'+p],cwd=ROOT,capture_output=True,check=True).stdout
# key: station, caption (province, city), arrow, arrow ink, ribbon, ribbon edge, medal side (left for the western races), route in map units (x,y = the city)
MAPS={
 'liupanshui':(27,('贵州','六盘水'),'road','#1f5fae','#1f63c8','#ffffff','left','M256 800 C470 860 660 700 ${x-28} ${y-2}'),
 'guilin':(25,('广西','桂林'),'dots','#15707a','#ffffff','#1e9aa6','right','M1480 738 C1440 846 1200 808 ${x+36} ${y-4}'),
 'xiangyang':(24,('湖北','襄阳'),'lane','#1c6b4a','#c8242c','#ffd24a','right','M1500 690 C1485 500 1283 589 ${x+30} ${y-2}'),
 'harbin26':(31,('黑龙江','哈尔滨'),'rail','#6b3fb8','#f2602a','#ffd24a','right','M1490 690 C1560 560 1540 330 ${x+38} ${y+12}'),
 'xining':(30,('青海','西宁'),'wave','#1f63c8','#1f63c8','#ffd24a','left','M256 850 C520 870 690 700 ${x-12} ${y+32}'),
 'lhasa':(29,('西藏','拉萨'),'road','#1f4fae','#d8a21c','#ffffff','left','M256 850 C400 905 500 880 ${x-16} ${y+28}'),
 'chuxiong':(28,('云南','楚雄'),'road','#1d7a4f','#d8282c','#ffffff','left','M256 850 C420 930 560 900 ${x-28} ${y+4}'),
}
STATIONS=json.loads(git('tools/data/runcn-map-timeline.json'))['stations']
K=934/1722 # the medal, arrow and caption are drawn in Run50 map units (1722 wide)
def html(key):
    n,cap,style,ink,rib,edge,side,path=MAPS[key];done=[s for s in STATIONS if s['station']<=n];here=next(s for s in STATIONS if s['station']==n)
    photo=ROOT/f'tools/data/runcn-medals/{key}-medal.png';im=Image.open(photo);k=min(250/im.width,235/im.height);href='data:image/png;base64,'+base64.b64encode(photo.read_bytes()).decode()
    m.LOOK[key]=(style,cap,m.INK,rib,edge);art=f'<path id="route" d="{path}" fill="none"/>'+f'<g transform="translate({-1490 if side=="left" else 0} -82)">'+m.badge(key,href,im.width*k,im.height*k)+'</g>'
    arrow=m.ARROW.replace('@NEW',"['trail','dots','diamond','rail','strings','wind','rope','wave','zigzag','bounce','dashdot','kernel','stripe','plank','lane','chute']").replace('@STYLE',style).replace('@INK',ink)
    x=((here['lon']-70)*11.8+64)/K;y=((55-here['lat'])*15-18)/K
    js='''window.addEventListener('load',()=>{const svg=document.querySelector('#runcn-china-map-mini svg'),keep=@KEEP,cities=@CITIES;
 svg.querySelectorAll('path[id^="cn_"]').forEach(p=>{if(!keep.includes(p.id))p.setAttribute('fill','#fff8e6');});
 // China has to stand out at phone size (user 2027-01-01): pale neighbours, cream provinces, one thick dark line round the whole country
 svg.querySelectorAll('path[id^="bg_"]').forEach(p=>{p.setAttribute('fill','#d5dfe2');p.setAttribute('stroke','#b9c6cb');});
 const first=svg.querySelector('path[id^="cn_"]'),rim=document.createElementNS('http://www.w3.org/2000/svg','g');
 svg.querySelectorAll('path[id^="cn_"]').forEach(p=>{const q=p.cloneNode(true);q.removeAttribute('id');q.removeAttribute('class');q.removeAttribute('style');q.setAttribute('fill','#2b2f3a');q.setAttribute('stroke','#2b2f3a');q.setAttribute('stroke-width','4.6');q.setAttribute('stroke-dasharray','none');rim.appendChild(q);});first.parentNode.insertBefore(rim,first);
 svg.querySelectorAll('[data-map-city]').forEach(c=>{if(!cities.includes(c.dataset.mapCity))c.remove();});
 const near=new Set([...svg.querySelectorAll('.city-dot')].map(c=>c.getAttribute('cx')+','+c.getAttribute('cy')));
 svg.querySelectorAll('.city-dot-glow').forEach(c=>{if(!near.has(c.getAttribute('cx')+','+c.getAttribute('cy')))c.remove();});svg.querySelectorAll('.city-hit').forEach(c=>c.remove());svg.querySelectorAll('.city-dot-glow').forEach(c=>{c.setAttribute('fill','#ff3b30');c.setAttribute('fill-opacity','.3');});
 const x=@X,y=@Y,g=document.createElementNS('http://www.w3.org/2000/svg','g');g.setAttribute('transform','translate(-64 18) scale(@K)');g.innerHTML=`@ART`;svg.appendChild(g);
 // the whole country: Hainan uncut and the South China Sea down to the Nansha islands (user 2027-01-01); Chinese lettering only
 const sea=[...svg.querySelectorAll('text')].filter(t=>/^(南海|South China Sea)$/.test(t.textContent.trim())),hand=sea.find(t=>getComputedStyle(t).fontStyle!=='italic'||+t.getAttribute('x')>600);
 sea.forEach(t=>{if(t!==hand)t.remove();});
 const word=(s,x,y,z)=>{const t=hand.cloneNode(true);t.textContent=s;t.removeAttribute('transform');t.setAttribute('x',x);t.setAttribute('y',y);t.setAttribute('text-anchor','start');t.style.fontSize=z+'px';t.setAttribute('font-size',z);t.setAttribute('opacity','.62');svg.insertBefore(t,g);};
 word('东沙群岛',571,531.5,9);word('西沙群岛',504,581.5,9);word('中沙群岛',521.5,622,9);word('南沙群岛',529,671.5,9);word('南海',546,603,15);hand.remove();
 svg.setAttribute('viewBox','-64 12 934 690');svg.setAttribute('preserveAspectRatio','none');svg.removeAttribute('class');svg.setAttribute('style','position:fixed;left:0;top:0;width:1200px;height:886px;z-index:9');
 document.body.replaceChildren(svg);document.body.style.cssText='margin:0;background:#a9d8f0';@ARROW
 const star=document.createElementNS('http://www.w3.org/2000/svg','path');let d='';for(let i=0;i<10;i++){const r=i%2?8.5:21,a=Math.PI*i/5;d+=(i?'L':'M')+(x+r*Math.sin(a)).toFixed(1)+' '+(y-r*Math.cos(a)).toFixed(1);}
 star.setAttribute('d',d+'Z');star.setAttribute('fill','#ff3b30');star.setAttribute('stroke','#fff');star.setAttribute('stroke-width','4');star.setAttribute('stroke-linejoin','round');star.setAttribute('paint-order','stroke');g.appendChild(star);});'''
    for a,b in(('@KEEP',json.dumps(sorted({s['province'] for s in done}))),('@CITIES',json.dumps([f"{s['province']}:{s['city']}" for s in done],ensure_ascii=False)),('@X',f'{x:.1f}'),('@Y',f'{y:.1f}'),('@K',f'{K:.5f}'),('@ARROW',arrow),('@ART',art)):js=js.replace(a,b)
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

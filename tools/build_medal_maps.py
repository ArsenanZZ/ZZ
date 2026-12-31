"""Redraw the map half of finished poster-map.jpg files with the race's real medal.

The poster half and its frame stay untouched; only the picture inside the map frame changes.
Medals: tools/data/<state>-medal.png, cut out of the author's own photos.
Usage: build_medal_maps.py [state ...]      (default: every state in STATES)
"""
import base64,io,glob,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
import build_wechat_run50_maps as maps
ROOT=Path(__file__).resolve().parents[1]
extra=[('DE','Wilmington',39.7391,-75.5398),('MN','Rochester',44.0121,-92.4802),('CT','Simsbury',41.8759,-72.8012),('RI','Woonsocket',42.0029,-71.5148),('MA','Holyoke',42.2043,-72.6162),('ME','Sanford',43.4392,-70.7742),('NE','Omaha',41.2565,-95.9345),('MD','Baltimore',39.2904,-76.6122),('NJ','Atlantic City',39.3643,-74.4229),('OK','Tulsa',36.1540,-95.9928),('MS','Biloxi',30.3960,-88.8853)]
maps.RUN50_ORDER[:]=maps.RUN50_ORDER[:29]+[x[0] for x in extra];maps.CITY_DOTS.extend(extra)
maps.COLORS.update(DE='#dba55b',MN='#7ea8bb',CT='#aa91c4',RI='#c97863',MA='#74aab1',ME='#dba28b',NE='#dbbc68',MD='#ab672f',NJ='#278e6e',OK='#d4614a',MS='#f0b030')
def albers(lat,lon):
    from math import radians as R,sin,cos,sqrt
    n=.5*(sin(R(29.5))+sin(R(45.5)));C=cos(R(29.5))**2+2*n*sin(R(29.5));q=lambda v:sqrt(C-2*n*sin(R(v)))/n;t=n*R(lon+96)
    return 1798.5*q(lat)*sin(t)+935.11,-1851.29*(q(37.5)-q(lat)*cos(t))+579.07
for code,city,lat,lon in extra: # the drawn New England states sit a little off the projection
    if code in(D:={'CT':(18,16),'RI':(21,13),'MA':(26,0),'ME':(21,-24)}):x,y=albers(lat,lon);maps.SPECIAL_POSITIONS[f'{code}:{city}']={'x':x+D[code][0],'y':y+D[code][1]}
LABEL={'WV':(1310,540,'#101820'),'TN':(1232,625,'#101820'),'TX':(855,794,'#101820'),'MO':(1050,592,'#101820'),'IL':(1107,526,'#101820'),'ME':(1550,242,'#101820'),'MN':(970,305,'#101820'),'NE':(850,462,'#101820'),'MS':(1106,733,'#101820'),'OK':(905,676,'#101820')} # labels hidden under the coloured state
# state: folder, code, number, city, caption, date, arrow colour, arrow path from the medal to the city (x,y)
STATES={
 'st-joseph':('st-joseph-plain-20261227','MO',10,'St. Joseph','密苏里·圣约瑟夫','2023.09.23','#a8242c','M1486 668 C1390 622 1206 596 ${x+24} ${y+8}'),
 'chicago':('chicago-plain-20261227','IL',11,'Chicago','','','#c4202f','M1512 560 C1300 590 1132 622 ${x+8} ${y+26}'),
 'nashville':('nashville-plain-20261227','TN',12,'Nashville','','','#5b3a9e','M1500 640 C1390 600 1230 675 ${x+7} ${y+27}'),
 'west-virginia':('west-virginia-plain-20261226','WV',13,'Huntington','','','#1f6b45','M1520 585 C1400 562 1290 590 ${x+5} ${y+27}'),
 'san-antonio':('san-antonio-plain-20261226','TX',14,'San Antonio','','','#9a4a1c','M1488 760 C1360 800 1100 850 ${x+26} ${y+2}'),
 'delaware':('delaware-plain-20261225','DE',30,'Wilmington','','','#1f4f9e','M1650 505 C1620 475 1570 474 ${x+107} ${y+24}'),
 'minnesota':('minnesota-plain-20261225','MN',31,'Rochester','','','#1d6f8f','M1512 560 C1300 590 1030 625 ${x+30} ${y+26}'),
 'connecticut':('connecticut-plain-20261225','CT',32,'Simsbury','','','#d9531e','M1664 512 C1690 470 ${x+165} ${y+42} ${x+59} ${y+29}'),
 'rhode-island':('rhode-island-plain-20261225','RI',33,'Woonsocket','','','#1765a8','M1672 512 C1710 440 ${x+170} ${y+24} ${x+74} ${y+14}'),
 'massachusetts':('massachusetts-plain-20261226','MA',34,'Holyoke','','','#2b3fc4','M1672 512 C1725 420 ${x+205} ${y-6} ${x+93} ${y-22}'),
 'maine':('maine-plain-20261226','ME',35,'Sanford','','','#0f5c46','M1676 512 C1730 390 ${x+170} ${y+2} ${x+24} ${y+4}'),
 'omaha':('omaha-plain-20261226','NE',36,'Omaha','','','#c07a00','M1512 560 C1280 625 1110 560 ${x+20} ${y+8}'),
 'baltimore':('baltimore-plain-20261226','MD',37,'Baltimore','','','#b3261e','M1494 640 C1484 590 ${x+60} ${y+84} ${x+14} ${y+24}'),
 'atlantic-city':('atlantic-city-plain-20261226','NJ',38,'Atlantic City','','','#b5562c','M1664 512 C1690 470 ${x+180} ${y+2} ${x+92} ${y-7}'),
 'buckeye':('buckeye-plain-20261231','AZ',29,'Buckeye','','','#7a2f63','M1486 760 C1100 712 760 730 ${x+24} ${y+10}'),
 'tulsa':('tulsa-plain-20261231','OK',39,'Tulsa','','','#33323c','M1486 760 C1330 836 1090 800 ${x+18} ${y+22}'),
 'mississippi':('mississippi-plain-20261226','MS',40,'Biloxi','','','#0a6a70','M1486 758 C1400 758 1230 800 ${x+24} ${y-2}')}
STYLE='road'
# Newer look (user, 2026-12-27): medal on a drawn ribbon, state and city in the map's own thin hand lettering, no date,
# and an arrow of its own for every state, kept clear of the medal.
CAP=('DengXian',.64,84,1.7) # caption font, width, size, extra weight: tall thin strokes, wobbled like the map's own hand lettering
# state: arrow style, two caption lines, outline, ribbon colour, ribbon edge
INK='#143a2e'
LOOK={ # medal ribbon colours follow the race's medal or poster
 'st-joseph':('trail',('密苏里','圣约瑟夫'),INK,'#8e1f33','#ffffff'),
 'chicago':('rail',('伊利诺伊','芝加哥'),INK,'#b3202e','#ffffff'),
 'nashville':('strings',('田纳西','纳什维尔'),INK,'#23274f','#35b4e0'),
 'west-virginia':('road',('西弗吉尼亚','亨廷顿'),INK,'#1c6b45','#ffffff'),
 'san-antonio':('rope',('德克萨斯','圣安东尼奥'),INK,'#c2341f','#f3c64a'),
 'delaware':('diamond',('特拉华','威尔明顿'),INK,'#7c1c33','#ffffff'),
 'minnesota':('dots',('明尼苏达','罗切斯特'),INK,'#1c4c93','#ffffff'),
 'connecticut':('zigzag',('康涅狄格','辛斯伯里'),INK,'#d86a94','#ffffff'),
 'rhode-island':('wave',('罗得岛','文索基特'),INK,'#1765a8','#ffffff'),
 'massachusetts':('bounce',('马萨诸塞','霍利奥克'),INK,'#40307f','#6fd0e0'),
 'maine':('dashdot',('缅因','桑福德'),INK,'#d97a16','#ffffff'),
 'omaha':('kernel',('内布拉斯加','奥马哈'),INK,'#1d3f9e','#f3dc3c'),
 'baltimore':('stripe',('马里兰','巴尔的摩'),INK,'#16161a','#f0b51f'),
 'atlantic-city':('plank',('新泽西','大西洋城'),INK,'#0f7f8c','#ffffff'),
 'buckeye':('chute',('亚利桑那','巴克艾'),INK,'#e39a1c','#ffffff'),
 'tulsa':('lane',('俄克拉荷马','塔尔萨'),INK,'#cf2a30','#ffffff'),
 'mississippi':('wind',('密西西比','比洛克西'),INK,'#2f8f4e','#ffffff')}
def badge(s,href,w,h):
    _,(a,b),ink,rib,edge=LOOK[s];X,Y=1624,842;k=min(196/h,228/w);w,h=w*k,h*k;T=Y-h;o=''
    for q in(-1,1): # two straps meeting at the ring
        f=lambda *v:'M'+' L'.join(f'{X+q*x:.1f} {T+y:.1f}' for x,y in v)+'Z'
        o+=f'<path d="{f((22,-4),(-8,-4),(24,-112),(62,-112))}" fill="{edge}" stroke="{ink}" stroke-width="2.4" stroke-linejoin="round"/><path d="{f((16.5,-4),(-2.5,-4),(30.5,-111),(55.5,-111))}" fill="{rib}"/>'
    o+=f'<rect x="{X-27}" y="{T-12:.1f}" width="54" height="15" rx="4" fill="#c79a3a" stroke="{ink}" stroke-width="2.4"/>'
    o+=f'<image href="{href}" x="{X-w/2:.1f}" y="{T:.1f}" width="{w:.1f}" height="{h:.1f}"/>'
    o+='<filter id="hand" color-interpolation-filters="sRGB" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".011" numOctaves="1" seed="5"/><feDisplacementMap in="SourceGraphic" scale="13" xChannelSelector="R" yChannelSelector="G"/></filter><g filter="url(#hand)">'
    F,sx,z0,sw=CAP;n=0
    for txt,y,z in((a,Y+76,z0),(b,Y+76+z0*.98,z0*.84)):
        q=1 if len(txt)<5 else .86 if len(txt)<6 else .62;step=(z*sx+4)*q
        for i,ch in enumerate(txt):
            n+=1;o+=f'<text transform="translate({X+(i-(len(txt)-1)/2)*step:.1f} {y+(-2,2.5,-1)[n%3]:.1f}) rotate({(-1.6,1.2,.4,-.8)[n%4]}) scale({sx*q:.3f} 1)" text-anchor="middle" fill="#0c0f12" stroke="#0c0f12" stroke-width="{sw}" stroke-linejoin="round" font-size="{z:.1f}" font-family="{F}">{ch}</text>'
    o+='</g>'
    return o
# Arrow drawn along the #route curve: a widening ribbon with a white edge and a swept head.
ARROW=r'''(()=>{const R=document.getElementById('route'),L=R.getTotalLength(),NS='http://www.w3.org/2000/svg',S='@STYLE',C='@INK';
 const pt=s=>{const a=R.getPointAtLength(Math.max(0,s-1)),b=R.getPointAtLength(Math.min(L,s+1)),p=R.getPointAtLength(s),n=Math.hypot(b.x-a.x,b.y-a.y);return [p.x,p.y,(b.x-a.x)/n,(b.y-a.y)/n];};
 const H=S=='brush'?38:42,W=S=='brush'?19:23,neck=L-H*.72,g=document.createElementNS(NS,'g');
 const w=t=>S=='brush'?2+11*Math.pow(t,1.15):S=='road'?11+7*t:S=='dash'?8:3+8*t;
 const add=(d,f,st,sw,x)=>{const e=document.createElementNS(NS,'path');e.setAttribute('d',d);e.setAttribute('fill',f);if(st){e.setAttribute('stroke',st);e.setAttribute('stroke-width',sw);e.setAttribute('stroke-linejoin','round');e.setAttribute('stroke-linecap','round');}for(const k in x||{})e.setAttribute(k,x[k]);g.appendChild(e);};
 const l=[],r=[];for(let i=0;i<=80;i++){const [x,y,a,b]=pt(neck*i/80),h=w(i/80)/2;l.push([x-b*h,y+a*h]);r.push([x+b*h,y-a*h]);}
 const poly=q=>'M'+q.map(v=>v[0].toFixed(1)+' '+v[1].toFixed(1)).join(' L');
 const [ex,ey]=pt(L),[bx,by]=pt(L-H),n=Math.hypot(ex-bx,ey-by),u=(ex-bx)/n,v=(ey-by)/n,at=(f,s)=>[ex-u*f-v*s,ey-v*f+u*s];
 const q=a=>a[0].toFixed(1)+' '+a[1].toFixed(1);
 const head=`M${q(at(0,0))} Q${q(at(H*.55,W*.42))} ${q(at(H,W))} Q${q(at(H*.74,W*.4))} ${q(at(H*.7,0))} Q${q(at(H*.74,-W*.4))} ${q(at(H,-W))} Q${q(at(H*.55,-W*.42))} ${q(at(0,0))}Z`;
 const line=poly([...Array(81)].map((_,i)=>pt(neck*i/80))),body=poly(l.concat(r.reverse()))+'Z';
 if(@NEW.includes(S)){
  const sh=[],P=s=>pt(Math.max(0,Math.min(neck,s))),off=(s,o)=>{const [x,y,a,b]=P(s);return [x-b*o,y+a*o];},
   seg=(s0,s1,w0,w1)=>{const a=[],b=[];for(let j=0;j<=6;j++){const u=s0+(s1-s0)*j/6,w=(w0+(w1-w0)*j/6)/2;a.push(off(u,w));b.push(off(u,-w));}sh.push([poly(a.concat(b.reverse()))+'Z',1]);},
   line=(f,w,s0=0,s1=neck)=>{const a=[];for(let s=s0;s<=s1;s+=1.5)a.push(off(s,f(s)));sh.push([poly(a),0,w]);},
   disc=(s,q,o=0)=>{const [x,y]=off(s,o);sh.push([`M${x-q} ${y}a${q} ${q} 0 1 0 ${2*q} 0a${q} ${q} 0 1 0 ${-2*q} 0Z`,1]);},T=s=>s/neck;
  if(S=='trail')for(let s=0;s<neck-14;s+=neck/Math.max(4,Math.round(neck/46)))seg(s,s+neck*.0+28,6+4*T(s),7+4*T(s));
  if(S=='dots')for(let n=Math.max(4,Math.round(neck/25)),i=0;i<n;i++)disc(neck*i/n+4,3.4+3*i/n);
  if(S=='diamond')for(let n=Math.max(3,Math.round(neck/26)),i=0;i<n;i++){const s=neck*i/n+8,q=8.5;sh.push([poly([off(s-q,0),off(s,q*.72),off(s+q,0),off(s,-q*.72)])+'Z',1]);}
  if(S=='rail'){for(const o of [-5.5,5.5])line(()=>o,2.8);for(let s=5;s<neck-2;s+=13)seg(s,s+3.4,20,20);}
  if(S=='strings')for(const o of [-7,0,7])line(s=>o*(1-.55*T(s)),2.9);
  if(S=='wind'){line(()=>0,4.6);line(s=>-9*(1-T(s)*.8),3.4,neck*.16,neck*.8);line(s=>9*(1-T(s)*.8),3.4,neck*.3,neck*.92);}
  if(S=='rope'){line(s=>3.4*Math.sin(s/7),4);line(s=>-3.4*Math.sin(s/7),4);}
  if(S=='wave')line(s=>6.5*Math.sin(s/9.5)*Math.min(1,(neck-s)/14+.1),5.6);
  if(S=='zigzag')line(s=>{const q=s/15%2;return (q<1?q:2-q)*13-6.5;},5.2,0,neck);
  if(S=='bounce'){const n=Math.max(2,Math.round(neck/46));for(let i=0;i<n;i++){const s0=neck*i/n,h=22-6*i/n;for(let k=0;k<6;k++){const v=k/6;disc(s0+v*neck/n,3.7,-h*4*v*(1-v));}}}
  if(S=='dashdot')for(let s=0;s<neck-8;s+=38){seg(s,Math.min(neck,s+20),7.5,7.5);if(s+29<neck)disc(s+29,3.8);}
  if(S=='kernel')for(let s=5,i=0;s<neck-3;s+=12,i++){disc(s,4.4,i%2?4.6:-4.6);}
  if(S=='stripe'){seg(0,neck,10,14);}
  if(S=='chute')for(let n=Math.max(4,Math.round(neck/44)),i=0;i<n;i++){const [x,y]=off(neck*(i+.35)/n,0),q=11+3*i/n;sh.push([`M${x-q} ${y}A${q} ${q} 0 0 1 ${x+q} ${y}Q${x+q*.66} ${y-q*.35} ${x+q*.33} ${y}Q${x} ${y-q*.35} ${x-q*.33} ${y}Q${x-q*.66} ${y-q*.35} ${x-q} ${y}Z`,1]);sh.push([`M${x-q*.9} ${y}L${x} ${y+q*1.1}L${x+q*.9} ${y}`,0,2.2]);sh.push([`M${x-2.4} ${y+q*1.2}a2.4 2.4 0 1 0 4.8 0a2.4 2.4 0 1 0 -4.8 0Z`,1]);} // skydivers coming down on the airfield
  if(S=='lane'){const q=[[],[]];for(let i=0;i<=40;i++){const s=neck*i/40;q[0].push(off(s,7+2.5*T(s)));q[1].push(off(s,-7-2.5*T(s)));}sh.push([poly(q[0].concat(q[1].reverse()))+'Z',1]);} // old Route 66 with its yellow centre line
  if(S=='plank')for(let s=3;s<neck-3;s+=10.5)seg(s,s+6.4,16+4*T(s),16+4*T(s));
  const put=(c,m)=>{sh.forEach(q=>q[1]?add(q[0],c,c,m):add(q[0],'none',c,q[2]+m-1.4));add(head,c,c,m);};put('#fff',7.4);put(C,1.6);
  if(S=='lane')for(let s=6;s<neck-10;s+=21)add(poly([off(s,1.7),off(s+12,1.7),off(s+12,-1.7),off(s,-1.7)])+'Z','#f6bc3a');
  if(S=='stripe')for(let s=8;s<neck-4;s+=15){const a=poly([off(s,6),off(s+6,6),off(s+1,-6),off(s-5,-6)])+'Z';add(a,'#f0b51f');}}
 else if(S=='dash'){add(line,'none','#fff',15,{'stroke-dasharray':'17 18'});add(head,'#fff','#fff',8);add(line,'none',C,8.5,{'stroke-dasharray':'17 18'});add(head,C,C,2);}
 else{add(body,'#fff','#fff',7);add(head,'#fff','#fff',7);add(body,C,C,1);add(head,C,C,2);
  if(S=='road')add(line,'none','#fff',2.8,{'stroke-dasharray':'13 11','stroke-dashoffset':'-8'});}
 R.parentNode.insertBefore(g,R);})();'''
def render(s,style=None):
    _,code,num,city,cap,date,ink,path=STATES[s]
    q=ROOT/f"tools/data/{s}-medal.png";m=Image.open(q if q.exists() else ROOT/f"tools/data/{s}.png");k=min(250/m.width,235/m.height);w,h=m.width*k,m.height*k;b=io.BytesIO();m.save(b,'PNG')
    href='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode();X,Y=1600,862
    art=f'''<path id="route" d="{path}" fill="none"/>
      <image href="{href}" x="{X-w/2:.1f}" y="{Y-h:.1f}" width="{w:.1f}" height="{h:.1f}"/>
      <text x="{X}" y="{Y+38}" text-anchor="middle" fill="#244450" font-size="28" font-weight="bold" font-family="KaiTi,serif">{cap}</text>
      <text x="{X}" y="{Y+72}" text-anchor="middle" fill="#516770" font-size="22" font-family="Arial,sans-serif">{date} · RUN50 {num}</text>'''
    if s in LOOK:art=f'<path id="route" d="{path}" fill="none"/>'+badge(s,href,w,h);style=style or LOOK[s][0]
    if code in LABEL and s in LOOK:lx,ly,_=LABEL[code];art+=f'<g filter="url(#hand)"><text transform="translate({lx} {ly}) scale(.8 1.12)" text-anchor="middle" fill="#0c0f12" font-size="40" letter-spacing="3" style="font-family:Bahnschrift;font-weight:300;font-stretch:75%">{code}</text></g>'
    elif code in LABEL:lx,ly,lc=LABEL[code];art+=f'<text x="{lx}" y="{ly}" text-anchor="middle" fill="{lc}" font-size="36" font-family="Arial Narrow,Arial,sans-serif">{code}</text>'
    ARR=ARROW.replace('@NEW',"['trail','dots','diamond','rail','strings','wind','rope','wave','zigzag','bounce','dashdot','kernel','stripe','plank','lane','chute']")
    js=f'''['map_STATES','map_OCEANS'].forEach(id=>document.getElementById(id)?.remove());
      const lm=document.createElementNS('http://www.w3.org/2000/svg','g');lm.innerHTML=`{art}`;master.appendChild(lm);
      document.querySelectorAll('#current-state-outline path').forEach(p=>p.setAttribute('stroke-width','{3 if code in ('MN','NE') else 0}'));
      const ml=document.getElementById('map_{code}');if(ml){{ml.style.fill='#000';master.appendChild(ml);}}'''+ARR.replace('@STYLE',style or STYLE).replace('@INK',ink)
    html=maps.build_html(maps.MapConfig('map.jpg',code,num,city));assert html.count('addCurrentLabel(dotGroup,x,y);')==1
    if code=='MS':html=html.replace('const HOLLOW_CLEANUP=[','const HOLLOW_CLEANUP=["Missisppi","Mossouri",')
    html=html.replace('addCurrentLabel(dotGroup,x,y);',js).replace('height:704px','height:690px').replace('padding:12px; background:#fff','padding:0; background:#f3efdf').replace('border-radius:10px','border-radius:0').replace('border:1px solid #dde5ec','border:0')
    tmp=Path(tempfile.mkdtemp());(tmp/'map.html').write_text(html,'utf8')
    subprocess.run([str(maps.CHROME),'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run',f'--user-data-dir={tmp/"profile"}','--force-device-scale-factor=2','--window-size=1200,690',f'--screenshot={tmp/"map.png"}',(tmp/'map.html').as_uri()],check=True,timeout=60,capture_output=True)
    M=Image.open(tmp/'map.png').convert('RGB');w,h=M.size;blue=M.getpixel((60,h//2))
    for c in((0,0),(w-1,0),(0,h-1),(w-1,h-1),(w//2,h-1)):
        if min(M.getpixel(c))>225:ImageDraw.floodfill(M,c,blue,thresh=40)
    return M.crop((4,6,w-4,h-6))
def window(im):
    """The sea-coloured rectangle inside the map frame: x0,y0,x1,y1."""
    a=np.asarray(im).astype(int);h,W=a.shape[:2];sea=(abs(a-[170,217,243]).max(2)<14)
    col=sea[:,24:32].mean(1)>.9;e=np.flatnonzero(np.diff(np.r_[0,col.astype(int),0]));y0,y1=max(zip(e[::2],e[1::2]),key=lambda q:q[1]-q[0]);y0,y1=int(y0),int(y1);assert y1-y0>.35*h,(y0,y1)
    row=sea[y0+30:y0+60].mean(0)>.9;xs=np.where(row)[0];x0,x1=int(xs[0]),int(xs[-1])+1
    if (y1-y0)/(x1-x0)<.56:y0=y1-round(.5687*(x1-x0)) # the old Omaha corn hid part of the edge
    return x0,y0,x1,y1
def main(s):
    p=ROOT/'assets'/STATES[s][0]/'poster-map.jpg';im=Image.open(p).convert('RGB');x0,y0,x1,y1=window(im)
    m=render(s);w,h=x1-x0,y1-y0;k=max(w/m.width,h/m.height);m=m.resize((round(m.width*k),round(m.height*k)),Image.LANCZOS);l,t=(m.width-w)//2,(m.height-h)//2
    a=np.asarray(m.crop((l,t,l+w,t+h))).astype(int).copy();yy,xx=np.mgrid[:h,:w];near=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy))<34
    a[near&(a[...,0]>174)&(a.min(2)>165)]=(170,217,243) # white slivers from the map's rounded corners
    im.paste(Image.fromarray(a.astype('uint8')),(x0,y0));im.save(p,quality=95,subsampling=0);return s,im.size,(x0,y0,x1,y1),round(k*m.width/w,3),(l,t)
if __name__=='__main__':
    with ThreadPoolExecutor(3) as e:
        for r in e.map(main,sys.argv[1:] or [s for s in STATES if s not in('chicago','st-joseph')]):print(*r)

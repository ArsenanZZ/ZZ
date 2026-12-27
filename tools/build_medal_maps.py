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
LABEL={'IL':(1107,526,'#101820'),'ME':(1550,242,'#101820'),'MN':(970,305,'#101820'),'NE':(850,462,'#101820'),'MS':(1106,733,'#101820')} # labels hidden under the coloured state
# state: folder, code, number, city, caption, date, arrow colour, arrow path from the medal to the city (x,y)
STATES={
 'chicago':('chicago-plain-20261227','IL',11,'Chicago','伊利诺伊·芝加哥','2023.10.08','#c4202f','M1500 690 C1450 520 ${x+260} ${y-14} ${x+24} ${y+1}'),
 'minnesota':('minnesota-plain-20261225','MN',31,'Rochester','明尼苏达·罗切斯特','2026.05.17','#1d6f8f','M1496 640 C1440 510 ${x+260} ${y+28} ${x+22} ${y+10}'),
 'connecticut':('connecticut-plain-20261225','CT',32,'Simsbury','康涅狄格·辛斯伯里','2026.06.08','#d9531e','M1604 612 C1650 560 ${x+165} ${y+42} ${x+59} ${y+29}'),
 'rhode-island':('rhode-island-plain-20261225','RI',33,'Woonsocket','罗得岛·文索基特','2026.06.09','#1765a8','M1604 612 C1660 550 ${x+185} ${y+30} ${x+74} ${y+14}'),
 'massachusetts':('massachusetts-plain-20261226','MA',34,'Holyoke','马萨诸塞·霍利奥克','2026.06.10','#2b3fc4','M1604 612 C1690 540 ${x+205} ${y-10} ${x+93} ${y-22}'),
 'maine':('maine-plain-20261226','ME',35,'Sanford','缅因·桑福德','2026.06.13','#0f5c46','M1610 612 C1680 500 ${x+170} ${y+2} ${x+24} ${y+4}'),
 'omaha':('omaha-plain-20261226','NE',36,'Omaha','内布拉斯加·奥马哈','2026.09.27','#17305e','M1492 720 C1420 560 ${x+340} ${y-30} ${x+24} ${y-3}'),
 'baltimore':('baltimore-plain-20261226','MD',37,'Baltimore','马里兰·巴尔的摩','2026.10.17','#c23a2b','M1590 636 C1580 590 ${x+105} ${y+100} ${x+17} ${y+22}'),
 'atlantic-city':('atlantic-city-plain-20261226','NJ',38,'Atlantic City','新泽西·大西洋城','2026.10.18','#d94a38','M1604 612 C1650 570 ${x+190} ${y+4} ${x+92} ${y-7}'),
 'mississippi':('mississippi-plain-20261226','MS',40,'Biloxi','密西西比·比洛克西','2026.12.13','#0a6a70','M1492 800 C1420 880 1240 890 ${x+10} ${y+24}')}
STYLE='road'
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
 if(S=='dash'){add(line,'none','#fff',15,{'stroke-dasharray':'17 18'});add(head,'#fff','#fff',8);add(line,'none',C,8.5,{'stroke-dasharray':'17 18'});add(head,C,C,2);}
 else{add(body,'#fff','#fff',7);add(head,'#fff','#fff',7);add(body,C,C,1);add(head,C,C,2);
  if(S=='road')add(line,'none','#fff',2.8,{'stroke-dasharray':'13 11','stroke-dashoffset':'-8'});}
 R.parentNode.insertBefore(g,R);})();'''
def render(s,style=None):
    _,code,num,city,cap,date,ink,path=STATES[s]
    m=Image.open(ROOT/f'tools/data/{s}-medal.png');k=min(250/m.width,235/m.height);w,h=m.width*k,m.height*k;b=io.BytesIO();m.save(b,'PNG')
    href='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode();X,Y=1600,862
    art=f'''<path id="route" d="{path}" fill="none"/>
      <image href="{href}" x="{X-w/2:.1f}" y="{Y-h:.1f}" width="{w:.1f}" height="{h:.1f}"/>
      <text x="{X}" y="{Y+38}" text-anchor="middle" fill="#244450" font-size="28" font-weight="bold" font-family="KaiTi,serif">{cap}</text>
      <text x="{X}" y="{Y+72}" text-anchor="middle" fill="#516770" font-size="22" font-family="Arial,sans-serif">{date} · RUN50 {num}</text>'''
    if code in LABEL:lx,ly,lc=LABEL[code];art+=f'<text x="{lx}" y="{ly}" text-anchor="middle" fill="{lc}" font-size="36" font-family="Arial Narrow,Arial,sans-serif">{code}</text>'
    js=f'''['map_STATES','map_OCEANS'].forEach(id=>document.getElementById(id)?.remove());
      const lm=document.createElementNS('http://www.w3.org/2000/svg','g');lm.innerHTML=`{art}`;master.appendChild(lm);
      document.querySelectorAll('#current-state-outline path').forEach(p=>p.setAttribute('stroke-width','{3 if code in ('MN','NE') else 0}'));
      const ml=document.getElementById('map_{code}');if(ml){{ml.style.fill='#000';master.appendChild(ml);}}'''+ARROW.replace('@STYLE',style or STYLE).replace('@INK',ink)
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
        for r in e.map(main,sys.argv[1:] or [s for s in STATES if s!='chicago']):print(*r)

"""Mississippi (state 40) poster-map: linocut poster above the first-40-states map.

Usage: build_mississippi_poster_map.py <poster.png from draw_mississippi_poster.py>
Then:  fill_alaska_gap.py and match_map_frame.py mississippi=<poster-map.jpg>, once each.
"""
import subprocess,sys,tempfile
from pathlib import Path
from PIL import Image,ImageDraw
import build_wechat_run50_maps as maps
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/mississippi-plain-20261226/poster-map.jpg'
extra=[('DE','Wilmington',39.7391,-75.5398),('MN','Rochester',44.0121,-92.4802),('CT','Simsbury',41.8759,-72.8012),('RI','Woonsocket',42.0029,-71.5148),('MA','Holyoke',42.2043,-72.6162),('ME','Sanford',43.4392,-70.7742),('NE','Omaha',41.2565,-95.9345),('MD','Baltimore',39.2904,-76.6122),('NJ','Atlantic City',39.3643,-74.4229),('OK','Tulsa',36.1540,-95.9928),('MS','Biloxi',30.3960,-88.8853)]
maps.RUN50_ORDER[:]=maps.RUN50_ORDER[:29]+[x[0] for x in extra];maps.CITY_DOTS.extend(extra)
maps.COLORS.update(DE='#dba55b',MN='#7ea8bb',CT='#aa91c4',RI='#c97863',MA='#74aab1',ME='#dba28b',NE='#dbbc68',MD='#ab672f',NJ='#278e6e',OK='#d4614a',MS='#f0b030')
DOLPHIN='''<g transform="translate(1444 672)" stroke="#12323a" stroke-width="4" stroke-linejoin="round">
<path d="M6 150 C40 128 70 152 104 140 C140 126 176 152 250 132 C214 168 60 176 6 150Z" fill="#3aa0b4"/>
<path d="M20 122 C24 70 70 26 132 20 C140 6 154 -2 170 -4 C164 8 164 16 168 24 C196 32 214 46 224 62 C240 64 250 70 254 78 C244 84 230 84 218 82 C196 88 172 84 152 82 C150 98 140 110 124 116 C126 104 124 94 118 88 C86 92 62 106 50 126 C54 140 50 152 42 160 C38 148 30 140 20 140 C8 140 0 146 -8 152 C-8 136 4 124 20 122Z" fill="#5fc08a"/>
<path d="M58 104 C84 80 122 74 152 82 C172 84 196 88 218 82 C196 72 170 70 140 68 C104 66 74 82 58 104Z" fill="#eef4ea" stroke="none"/><circle cx="204" cy="60" r="4.5" fill="#12323a" stroke="none"/></g>'''
def render():
    html=maps.build_html(maps.MapConfig('map.jpg','MS',40,'Biloxi'))
    pointer='''['map_STATES','map_OCEANS'].forEach(id=>document.getElementById(id)?.remove());
      const lm=document.createElementNS('http://www.w3.org/2000/svg','g');
      lm.innerHTML=`<defs><marker id="ms-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto"><path d="M1 1 L5 3.5 L1 6" fill="none" stroke="#084a52" stroke-width="1.4"/></marker></defs>
      <path d="M1428 800 C1350 868 1230 868 ${x+10} ${y+24}" fill="none" stroke="#084a52" stroke-width="3.5" stroke-linecap="round" marker-end="url(#ms-arrow)"/>
      DOLPHIN<text x="1570" y="878" text-anchor="middle" fill="#244450" font-size="32" font-weight="bold" font-family="KaiTi,serif">密西西比 · 比洛克西</text>
      <text x="1570" y="913" text-anchor="middle" fill="#516770" font-size="22" font-family="Arial,sans-serif">2026.12.13 · RUN50 40</text>`;
      master.appendChild(lm);const ml=document.getElementById('map_MS');ml.style.fill='#000';master.appendChild(ml);'''.replace('DOLPHIN',DOLPHIN)
    assert html.count('addCurrentLabel(dotGroup,x,y);')==1
    html=html.replace('const HOLLOW_CLEANUP=[','const HOLLOW_CLEANUP=["Missisppi","Mossouri",')
    html=html.replace('addCurrentLabel(dotGroup,x,y);',pointer).replace('height:704px','height:690px').replace('padding:12px; background:#fff','padding:0; background:#f3efdf').replace('border-radius:10px','border-radius:0').replace('border:1px solid #dde5ec','border:0')
    tmp=Path(tempfile.mkdtemp());(tmp/'map.html').write_text(html,'utf8')
    subprocess.run([str(maps.CHROME),'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run',f'--user-data-dir={tmp/"profile"}','--force-device-scale-factor=2','--window-size=1200,690',f'--screenshot={tmp/"map.png"}',(tmp/'map.html').as_uri()],check=True,timeout=60,capture_output=True)
    return Image.open(tmp/'map.png').convert('RGB')
def main(poster):
    P=Image.open(poster).convert('RGB');M=render();w,h=M.size;blue=M.getpixel((60,h//2))
    for c in((0,0),(w-1,0),(0,h-1),(w-1,h-1),(w//2,h-1)):
        if min(M.getpixel(c))>225:ImageDraw.floodfill(M,c,blue,thresh=40)
    M=M.crop((4,6,w-4,h-6));W,H=P.size;b=12;iw=W-2*b;ih=round(M.height*iw/M.width);M=M.resize((iw,ih),Image.LANCZOS)
    o=Image.new('RGB',(W,H+ih+b),(8,18,32));o.paste(P,(0,0));ImageDraw.Draw(o).rectangle((b-4,H-1,W-b+3,H+ih+3),fill=(196,158,98));o.paste(M,(b,H+3))
    o.save(OUT,quality=95,subsampling=0);print(o.size,blue)
if __name__=='__main__':main(sys.argv[1])

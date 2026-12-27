"""Tennessee (state 12) poster-map: simple poster above the first-12-states map.

Usage: build_nashville_poster_map.py <poster.png from draw_simple_posters.py nashville>
Then:  fill_alaska_gap.py and match_map_frame.py nashville=<poster-map.jpg>, once each.
"""
import base64,subprocess,sys,tempfile
from pathlib import Path
from PIL import Image,ImageDraw
import build_wechat_run50_maps as maps
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/nashville-plain-20261227/poster-map.jpg'
maps.COLORS.update(TN="#6a3fb0")
MEDAL='data:image/png;base64,'+base64.b64encode((ROOT/'tools/data/nashville-medal.png').read_bytes()).decode() # cut from the author's own photo
SKIRT=f'<image href="{MEDAL}" x="-22" y="-52" width="250" height="250" transform="translate(330 640)"/>'
def render():
    html=maps.build_html(maps.MapConfig('map.jpg','TN',12,'Nashville'))
    pointer='''['map_STATES','map_OCEANS'].forEach(id=>document.getElementById(id)?.remove());
      const lm=document.createElementNS('http://www.w3.org/2000/svg','g');
      lm.innerHTML=`LABEL`;master.appendChild(lm);'''
    assert html.count('addCurrentLabel(dotGroup,x,y);')==1
    label='''<defs><marker id="tn-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto"><path d="M1 1 L5 3.5 L1 6" fill="none" stroke="#2a1f5c" stroke-width="1.4"/></marker></defs>'''+SKIRT
    label=label.replace('translate(330 640)','translate(${LX} ${LY})')+'''<path d="M${LX+20} ${LY-34} C${LX-60} ${LY-120} ${x+130} ${y+110} ${x+20} ${y+16}" fill="none" stroke="#2a1f5c" stroke-width="3.5" stroke-linecap="round" marker-end="url(#tn-arrow)"/>
      <text x="${LX+103}" y="${LY+240}" text-anchor="middle" fill="#244450" font-size="28" font-weight="bold" font-family="KaiTi,serif">田纳西·纳什维尔</text>
      <text x="${LX+103}" y="${LY+275}" text-anchor="middle" fill="#516770" font-size="22" font-family="Arial,sans-serif">2023.10.28 · RUN50 12</text>
      <rect x="1181" y="598" width="24" height="30" fill="#6a3fb0"/><text x="1246" y="624" text-anchor="middle" fill="#fff" font-size="27" font-weight="bold" font-family="Arial Narrow,Arial,sans-serif">TN</text>'''
    pointer=pointer.replace('LABEL',label).replace("const lm=","const LX=1506,LY=640;const lm=")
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

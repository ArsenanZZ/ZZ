"""Texas (state 14) poster-map: simple poster above the first-14-states map.

Usage: build_san_antonio_poster_map.py <poster.png from draw_simple_posters.py san-antonio>
Then:  fill_alaska_gap.py and match_map_frame.py san-antonio=<poster-map.jpg>, once each.
"""
import base64,subprocess,sys,tempfile
from pathlib import Path
from PIL import Image,ImageDraw
import build_wechat_run50_maps as maps
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/san-antonio-plain-20261226/poster-map.jpg'
maps.COLORS.update(TX="#0a8a62")
MEDAL='data:image/png;base64,'+base64.b64encode((ROOT/'tools/data/san-antonio-medal.png').read_bytes()).decode() # cut from the author's own photo
SKIRT=f'<image href="{MEDAL}" x="-22" y="-52" width="250" height="250" transform="translate(330 640)"/>'
def render():
    html=maps.build_html(maps.MapConfig('map.jpg','TX',14,'San Antonio'))
    pointer='''['map_STATES','map_OCEANS'].forEach(id=>document.getElementById(id)?.remove());
      const lm=document.createElementNS('http://www.w3.org/2000/svg','g');
      lm.innerHTML=`LABEL`;master.appendChild(lm);'''
    assert html.count('addCurrentLabel(dotGroup,x,y);')==1
    label='''<defs><marker id="tx-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto"><path d="M1 1 L5 3.5 L1 6" fill="none" stroke="#5a1a22" stroke-width="1.4"/></marker></defs>'''+SKIRT
    label=label.replace('translate(330 640)','translate(${LX} ${LY})')+'''<path d="M${LX-40} ${LY+160} C1290 868 ${x+190} 872 ${x+24} ${y+18}" fill="none" stroke="#5a1a22" stroke-width="3.5" stroke-linecap="round" marker-end="url(#tx-arrow)"/>
      <text x="${LX+103}" y="${LY+240}" text-anchor="middle" fill="#244450" font-size="28" font-weight="bold" font-family="KaiTi,serif">德克萨斯·圣安东尼奥</text>
      <text x="${LX+103}" y="${LY+275}" text-anchor="middle" fill="#516770" font-size="22" font-family="Arial,sans-serif">2023.12.03 · RUN50 14</text>
      <text x="856" y="790" text-anchor="middle" fill="#052830" font-size="42" font-family="Arial Narrow,Arial,sans-serif">TX</text>'''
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

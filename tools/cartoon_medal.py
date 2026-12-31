"""Shared parts for the cartoon map medals: ink outline, flat colours, white glints."""
import subprocess,tempfile
from pathlib import Path
from PIL import Image
import build_medal_maps as m
K='#17202c'
F='font-family="Arial Black" text-anchor="middle"'
def ink(z,s=18):return f'{F} font-size="{z}" fill="#fff" stroke="{K}" stroke-width="{s}" stroke-linejoin="round" paint-order="stroke"'
def tx(t,x,y,z,w,s=18,c='#fff'):return f'<text x="{x}" y="{y}" {ink(z,s).replace("#fff",c)} textLength="{w}" lengthAdjust="spacingAndGlyphs">{t}</text>'
def arc(t,i,z,w,s=18):return f'<text {ink(z,s)}><textPath href="#{i}" startOffset="50%" textLength="{w}" lengthAdjust="spacingAndGlyphs">{t}</textPath></text>'
def star(x,y,r):return f'<path d="M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r}Z" fill="#fff" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
def save(body,w,h,name):
    """Render the SVG body with headless Chrome and store it, cropped, as tools/data/<name>."""
    t=Path(tempfile.mkdtemp());svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
    (t/'m.html').write_text(f'<!doctype html><meta charset="utf-8"><style>body{{margin:0;background:transparent}}svg{{display:block}}</style>{svg}','utf8')
    subprocess.run([str(m.maps.CHROME),'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run',f'--user-data-dir={t/"p"}','--default-background-color=00000000',f'--window-size={w},{h}',f'--screenshot={t/"m.png"}',(t/'m.html').as_uri()],check=True,timeout=60,capture_output=True)
    im=Image.open(t/'m.png').convert('RGBA');im=im.crop(im.getbbox());im.save(m.ROOT/'tools/data'/name);print(name,im.size)

"""Cartoon drawing of the 2023 Saint Joseph Marathon medal: bold ink outline, flat colours, white glints.

build_medal_maps.render('st-joseph') reads tools/data/st-joseph-medal.png; the photo cut-out it replaces is in git history.
"""
import subprocess,sys,tempfile
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).parent))
import build_medal_maps as m
OUT=m.ROOT/'tools/data/st-joseph-medal.png';K='#17202c'
HORSE=(m.ROOT/'tools/data/st-joseph-horse.txt').read_text() # outline of the city's Pony Express statue, from the author's photo
F='font-family="Arial Black" text-anchor="middle"'
def tx(t,x,y,z,w,s=18):return f'<text x="{x}" y="{y}" {F} font-size="{z}" textLength="{w}" lengthAdjust="spacingAndGlyphs" fill="#fff" stroke="{K}" stroke-width="{s}" stroke-linejoin="round" paint-order="stroke">{t}</text>'
star=lambda x,y,r:f'<path d="M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r}Z" fill="#fff" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1080" viewBox="0 0 1000 1080"><defs><clipPath id="c"><circle cx="500" cy="590" r="420"/></clipPath><path id="t" d="M150 590 A350 350 0 0 1 850 590"/></defs>
<path d="M330 190 V34 H670 V190" fill="none" stroke="{K}" stroke-width="62" stroke-linejoin="round"/><path d="M330 190 V34 H670 V190" fill="none" stroke="#ffc52e" stroke-width="30" stroke-linejoin="round"/>
<circle cx="500" cy="590" r="466" fill="#ffc52e" stroke="{K}" stroke-width="20"/><circle cx="500" cy="590" r="420" fill="#e0263a"/>
<g clip-path="url(#c)"><path d="M430 150 C330 300 400 420 330 560 C280 660 170 720 60 860 V1040 H960 V640 C800 640 700 520 700 400 C700 300 560 260 600 150Z" fill="#a3142a" stroke="{K}" stroke-width="12"/><path d="M130 520 A372 372 0 0 1 250 322" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round"/><path d="M112 610 v26" stroke="#fff" stroke-width="22" stroke-linecap="round"/></g>
<circle cx="500" cy="590" r="420" fill="none" stroke="{K}" stroke-width="14"/>
<text {F} font-size="80" fill="#fff" stroke="{K}" stroke-width="18" stroke-linejoin="round" paint-order="stroke"><textPath href="#t" startOffset="50%" textLength="700" lengthAdjust="spacingAndGlyphs">SAINT JOSEPH</textPath></text>
<g id="h" transform="translate(290 336) scale(.64)"><path d="{HORSE}" fill="#fff" fill-rule="evenodd" stroke="{K}" stroke-width="26" stroke-linejoin="round" paint-order="stroke"/></g>
{tx('MARATHON',500,800,122,660,24)}<path d="M190 838 H810" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M190 838 H810" stroke="#ffc52e" stroke-width="12" stroke-linecap="round"/>
{tx('9.23.23',500,942,84,330,20)}{star(880,330,44)}{star(150,900,34)}</svg>'''
t=Path(tempfile.mkdtemp());(t/'m.html').write_text(f'<!doctype html><meta charset="utf-8"><style>body{{margin:0;background:transparent}}svg{{display:block}}</style>{svg}','utf8')
subprocess.run([str(m.maps.CHROME),'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run',f'--user-data-dir={t/"p"}','--default-background-color=00000000','--window-size=1000,1080',f'--screenshot={t/"m.png"}',(t/'m.html').as_uri()],check=True,timeout=60,capture_output=True)
im=Image.open(t/'m.png').convert('RGBA');im=im.crop(im.getbbox());im.save(OUT);print(im.size)

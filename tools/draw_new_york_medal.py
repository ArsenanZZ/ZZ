"""Cartoon drawing of the 2021 New York City Marathon medal: bold ink outline, flat gold, white glints.

build_medal_maps.render() picks up tools/data/run50-medals/ny-medal.png before the photo cut-out ny.png.
"""
import subprocess,sys,tempfile
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).parent))
import build_medal_maps as m
OUT=m.ROOT/'tools/data/run50-medals/ny-medal.png';K='#17202c'
import math
ray=''.join(f'<path d="M{560+118*math.cos(a):.0f} {430+118*math.sin(a):.0f} L{410+366*math.cos(a*1.02):.0f} {440+366*math.sin(a*1.02):.0f}" stroke="{K}" stroke-width="9"/>' for a in [math.radians(v) for v in range(-62,75,11)])
crown=''.join(f'<path d="M-7 -30 L0 -66 L7 -30Z" transform="translate(560 420) rotate({v})" fill="#7fd6b8" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>' for v in(-66,-33,0,33,66))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="820" height="920" viewBox="0 0 820 920">
<circle cx="410" cy="440" r="392" fill="#e0a526" stroke="{K}" stroke-width="18"/><circle cx="410" cy="440" r="350" fill="#ffd34a" stroke="{K}" stroke-width="9"/>
<clipPath id="c"><circle cx="410" cy="440" r="346"/></clipPath><g clip-path="url(#c)"><path d="M40 420 L420 60 H540 L40 560Z" fill="#ffe693"/><path d="M40 640 L640 60 H680 L40 690Z" fill="#ffe693"/>
<path d="M560 430 L770 70 H900 V860 H640Z" fill="#f0b02c"/>{ray}</g>
<g font-family="Bahnschrift" font-weight="700" font-size="430" text-anchor="middle" transform="translate(270 590) scale(.92 1)" stroke-linejoin="round"><text stroke="{K}" stroke-width="54" fill="{K}">5</text><text stroke="#fff" stroke-width="30" fill="#fff">5</text><text stroke="{K}" stroke-width="20" paint-order="stroke" fill="#2f7be0">5</text></g>
<circle cx="560" cy="440" r="158" fill="{K}"/><circle cx="560" cy="440" r="144" fill="#fff"/><circle cx="560" cy="440" r="130" fill="#2f7be0" stroke="{K}" stroke-width="9"/>
{crown}<path d="M508 420 C508 366 612 366 612 420 L606 436 H514Z" fill="#7fd6b8" stroke="{K}" stroke-width="9" stroke-linejoin="round"/><path d="M518 436 H602 C602 500 588 530 560 532 C532 530 518 500 518 436Z" fill="#7fd6b8" stroke="{K}" stroke-width="9" stroke-linejoin="round"/><path d="M534 468 H550 M570 468 H586 M548 506 H572" stroke="{K}" stroke-width="7" stroke-linecap="round"/>
<text x="380" y="214" font-family="Arial Black" text-anchor="middle" font-size="112" fill="#fff" stroke="{K}" stroke-width="22" stroke-linejoin="round" paint-order="stroke">2021</text>
<text x="400" y="712" font-family="Arial Black" text-anchor="middle" font-size="72" textLength="430" lengthAdjust="spacingAndGlyphs" fill="#fff" stroke="{K}" stroke-width="18" stroke-linejoin="round" paint-order="stroke">NEW YORK</text>
<path d="M112 330 Q150 210 236 150" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round"/><path d="M690 92 Q690 150 748 150 Q690 150 690 208 Q690 150 632 150 Q690 150 690 92Z" fill="#fff" stroke="{K}" stroke-width="8" stroke-linejoin="round"/></svg>'''
t=Path(tempfile.mkdtemp());(t/'m.html').write_text(f'<!doctype html><meta charset="utf-8"><style>body{{margin:0;background:transparent}}svg{{display:block}}</style>{svg}','utf8')
subprocess.run([str(m.maps.CHROME),'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run',f'--user-data-dir={t/"p"}','--default-background-color=00000000','--window-size=820,920',f'--screenshot={t/"m.png"}',(t/'m.html').as_uri()],check=True,timeout=60,capture_output=True)
im=Image.open(t/'m.png').convert('RGBA');im=im.crop(im.getbbox());im.save(OUT);print(im.size,im.getpixel((2,2)))

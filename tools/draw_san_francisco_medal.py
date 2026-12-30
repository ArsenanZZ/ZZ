"""Cartoon drawing of the 2022 San Francisco Marathon medal: bold ink outline, flat colours, white glints.

build_medal_maps.render() picks up tools/data/run50-medals/ca-medal.png before the photo cut-out ca.png.
"""
import subprocess,sys,tempfile
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).parent))
import build_medal_maps as m
OUT=m.ROOT/'tools/data/run50-medals/ca-medal.png';K,R,B,L='#17202c','#f0502c','#1e8df0','#8fd0ff'
S='M196 84 C40 92 40 236 128 268 C214 300 206 408 64 420'
swoosh=f'<path d="M196 42 V126 M57 379 L71 461" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="{S}" fill="none" stroke="{K}" stroke-width="82"/><path d="{S}" fill="none" stroke="{R}" stroke-width="66"/><path d="{S}" fill="none" stroke="#ffe3c8" stroke-width="30"/><path d="{S}" fill="none" stroke="{R}" stroke-width="14"/>'
hole=lambda x,y:f'<rect x="{x}" y="{y}" width="34" height="28" rx="6" fill="#eef4f8" stroke="{K}" stroke-width="6"/>'
tower=f'<g stroke="{K}" stroke-width="9" stroke-linejoin="round" fill="{R}"><path d="M196 74 H352 V92 H342 V130 H352 V148 H196Z"/><path d="M196 166 H352 V184 H342 V214 H352 V232 H196Z"/><path d="M226 250 H292 L258 300Z"/></g>'+hole(218,97)+hole(284,97)+hole(218,185)+hole(284,185)
num='font-family="Bahnschrift" font-weight="700" font-size="452" text-anchor="middle" transform="translate(568 408) scale(.85 .97)"'
F='font-family="Arial Black" text-anchor="middle"'
def line(t,y,z,w,x=410):return f'<text x="{x}" y="{y}" {F} font-size="{z}" textLength="{w}" lengthAdjust="spacingAndGlyphs" fill="#fff" stroke="{K}" stroke-width="12" stroke-linejoin="round" paint-order="stroke">{t}</text>'
star=lambda x,y,r:f'<path d="M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r}Z" fill="#fff" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="820" height="920" viewBox="0 0 820 920"><defs><clipPath id="f"><rect x="34" y="50" width="752" height="752" rx="16"/></clipPath></defs>
<rect x="196" y="8" width="428" height="70" rx="16" fill="#aebccb" stroke="{K}" stroke-width="14"/>
<rect x="14" y="30" width="792" height="792" rx="34" fill="#aebccb" stroke="{K}" stroke-width="16"/>
<rect x="34" y="50" width="752" height="752" rx="16" fill="#dfe8ef"/>
<g clip-path="url(#f)"><path d="M34 300 L290 50 H400 L34 420Z" fill="#fff"/><path d="M34 470 L456 50 H486 L34 502Z" fill="#fff"/><path d="M786 330 V480 H610Z" fill="#fff"/>
<circle cx="668" cy="590" r="150" fill="#7cc4f5" stroke="{K}" stroke-width="10"/><circle cx="440" cy="560" r="140" fill="#2f7be0" stroke="{K}" stroke-width="10"/><circle cx="196" cy="580" r="160" fill="{K}"/>
<path d="M34 560 H786 V716 H34Z" fill="{K}"/><path d="M430 560 H786 V716 H590Z" fill="#2f7be0"/><path d="M600 560 H786 V716 H740Z" fill="#7cc4f5"/>
<rect x="34" y="716" width="752" height="90" fill="#c3d0dc"/><rect x="34" y="712" width="752" height="10" fill="{K}"/></g>
{swoosh}{tower}
<g {num} stroke-linejoin="round"><text stroke="{K}" stroke-width="58" fill="{K}">45</text><text stroke="#fff" stroke-width="34" fill="#fff">45</text><text stroke="{K}" stroke-width="22" paint-order="stroke" fill="{B}">45</text></g>
<path d="M446 272 L492 172" stroke="{L}" stroke-width="15" stroke-linecap="round"/><path d="M618 124 H690" stroke="{L}" stroke-width="15" stroke-linecap="round"/><path d="M728 288 Q734 326 714 354" stroke="{L}" stroke-width="13" stroke-linecap="round" fill="none"/>
<rect x="78" y="480" width="664" height="12" rx="6" fill="#fff" stroke="{K}" stroke-width="5"/>
{line('SAN FRANCISCO',584,86,680)}{line('MARATHON',688,108,680)}{line('2022',790,74,210,664)}
<circle cx="160" cy="792" r="116" fill="#e8eff5" stroke="{K}" stroke-width="14"/><circle cx="160" cy="792" r="88" fill="{R}" stroke="{K}" stroke-width="9"/><path d="M96 762 Q116 722 160 720" stroke="#ffc2a8" stroke-width="13" stroke-linecap="round" fill="none"/>
<text x="160" y="820" {F} font-size="72" textLength="150" lengthAdjust="spacingAndGlyphs" fill="#fff" stroke="{K}" stroke-width="11" stroke-linejoin="round" paint-order="stroke">26.2</text>
{star(770,66,46)}</svg>'''
t=Path(tempfile.mkdtemp());(t/'m.html').write_text(f'<!doctype html><meta charset="utf-8"><style>body{{margin:0;background:transparent}}svg{{display:block}}</style>{svg}','utf8')
subprocess.run([str(m.maps.CHROME),'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run',f'--user-data-dir={t/"p"}','--default-background-color=00000000','--window-size=820,920',f'--screenshot={t/"m.png"}',(t/'m.html').as_uri()],check=True,timeout=60,capture_output=True)
im=Image.open(t/'m.png').convert('RGBA');im=im.crop(im.getbbox());im.save(OUT);print(im.size,im.getpixel((2,2)))

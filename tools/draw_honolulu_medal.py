"""Cartoon drawing of the 2022 (50th) Honolulu Marathon medal: bold ink outline, flat colours, white glints.

build_medal_maps.render() picks up tools/data/run50-medals/hi-medal.png before the photo cut-out hi.png.
"""
import math,subprocess,sys,tempfile
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).parent))
import build_medal_maps as m
OUT=m.ROOT/'tools/data/run50-medals/hi-medal.png';K,G,Y,D,H,L,R='#17202c','#ffc52e','#ffe27a','#e09a12','#4a2a1c','#35a865','#ef4036'
F='font-family="Arial Black" text-anchor="middle"'
def text(t,x,y,z,w,fill='#fff',s=16,extra=''):return f'<text x="{x}" y="{y}" {F} font-size="{z}" textLength="{w}" lengthAdjust="spacingAndGlyphs" fill="{fill}" stroke="{K}" stroke-width="{s}" stroke-linejoin="round" paint-order="stroke" {extra}>{t}</text>'
def leaf(x,y,a,l=62,w=17,c=L):return f'<path d="M0 0 Q{l*.45} {-w} {l} 0 Q{l*.45} {w} 0 0Z" transform="translate({x} {y}) rotate({a})" fill="{c}" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
def flower(x,y,r):
    p=''.join(f'<circle cx="{x+r*math.cos(a):.1f}" cy="{y+r*math.sin(a):.1f}" r="{r*.72:.1f}" fill="{R}" stroke="{K}" stroke-width="7"/>' for a in [i*math.tau/5-.3 for i in range(5)])
    return p+f'<circle cx="{x}" cy="{y}" r="{r*.95:.1f}" fill="{R}"/><circle cx="{x}" cy="{y}" r="{r*.38:.1f}" fill="{Y}"/>'
def runner(skin,fl):
    """Head in profile facing right, leaf crown, hair streaming back, arm and fist ahead."""
    hair=f'<path d="M96 -78 C30 -128 -60 -96 -120 -60 C-176 -26 -232 -36 -286 -8 C-240 -4 -226 6 -206 10 C-240 26 -262 32 -290 58 C-226 54 -180 60 -136 40 C-160 66 -176 74 -192 100 C-120 96 -50 84 -6 34Z" fill="{H}" stroke="{K}" stroke-width="13" stroke-linejoin="round"/><path d="M-60 -52 C-120 -30 -160 -4 -216 -6 M-40 0 C-90 26 -130 32 -176 34" stroke="#8a5534" stroke-width="9" stroke-linecap="round" fill="none"/>'
    face=f'<path d="M-6 34 C-14 70 -20 96 -34 122 L46 142 C44 120 50 108 62 104 C88 108 104 98 104 78 C104 70 100 64 106 58 C112 50 110 42 104 38 C122 34 128 26 120 16 C108 0 104 -14 104 -34 C98 -74 58 -92 22 -74 C-14 -56 -20 -10 -6 34Z" fill="{skin}" stroke="{K}" stroke-width="13" stroke-linejoin="round"/><path d="M66 -8 Q78 -18 90 -8" stroke="{K}" stroke-width="10" stroke-linecap="round" fill="none"/><path d="M80 62 Q90 62 98 54" stroke="{K}" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M4 6 Q-8 22 8 34" stroke="{K}" stroke-width="8" stroke-linecap="round" fill="none"/>'
    lei=''.join(leaf(x,y,a) for x,y,a in((-34,-10,150),(-26,-34,185),(-8,-54,205),(16,-68,225),(42,-72,250),(66,-66,285),(88,-54,320),(96,-40,355),(60,-52,20),(30,-52,350),(4,-38,330)))
    return hair+face+lei+(flower(-14,-30,17) if fl else '')
body=lambda c,front:f'<path d="M-30 100 C-90 128 -150 170 -190 620 L190 620 C180 400 130 170 40 132Z" fill="{c}" stroke="{K}" stroke-width="13" stroke-linejoin="round"/>'+(f'<path d="M-60 210 C-10 300 70 290 130 216" fill="none" stroke="{K}" stroke-width="62" stroke-linecap="round"/><path d="M-60 210 C-10 300 70 290 130 216" fill="none" stroke="#f9bd7c" stroke-width="38" stroke-linecap="round"/><circle cx="146" cy="196" r="36" fill="#f9bd7c" stroke="{K}" stroke-width="13"/><path d="M136 178 v26 M156 178 v26" stroke="{K}" stroke-width="7" stroke-linecap="round"/>' if front else '')
star=lambda x,y,r:f'<path d="M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r}Z" fill="#fff" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="940" height="960" viewBox="0 0 940 960"><defs><clipPath id="c"><circle cx="470" cy="500" r="378"/></clipPath><path id="b" d="M118 800 Q300 700 470 716 T826 640"/></defs>
<rect x="300" y="14" width="340" height="120" rx="30" fill="{D}" stroke="{K}" stroke-width="18"/><rect x="350" y="50" width="240" height="40" rx="18" fill="#cfe9fb" stroke="{K}" stroke-width="12"/>
<circle cx="470" cy="500" r="424" fill="{D}" stroke="{K}" stroke-width="20"/><circle cx="470" cy="500" r="378" fill="{G}" stroke="{K}" stroke-width="10"/>
<g clip-path="url(#c)"><path d="M60 560 L520 100 H640 L60 680Z" fill="{Y}"/><path d="M60 740 L700 100 H732 L60 772Z" fill="{Y}"/><path d="M900 520 V760 L640 900 L560 860Z" fill="#f5b21c"/></g>
<g clip-path="url(#c)"><g transform="translate(442 330) scale(.8)">{body('#2b9be8',False)}{runner('#f3a55e',False)}</g></g><g clip-path="url(#c)"><g transform="translate(304 456) scale(.88)">{body('#fff',True)}</g></g><g transform="translate(304 456) scale(.88)">{runner('#f9bd7c',True)}</g>
{text('50',692,392,186,206,'#2b9be8',24)}{text('TH',796,232,46,62,'#fff',13)}
{text('HONOLULU',690,470,62,276)}{text('MARATHON',690,534,62,276)}{text('2022',690,606,68,190,Y)}
<g transform="translate(0 44)"><path d="M44 760 L150 742 L160 880 L58 900 L96 828Z" fill="#b52a24" stroke="{K}" stroke-width="16" stroke-linejoin="round"/><path d="M896 640 L786 640 L800 780 L906 778 L858 712Z" fill="#b52a24" stroke="{K}" stroke-width="16" stroke-linejoin="round"/>
<path d="M104 744 Q300 640 480 664 T836 588 L846 734 Q660 804 484 802 T118 884Z" fill="{R}" stroke="{K}" stroke-width="18" stroke-linejoin="round"/>
<text {F} font-size="116" fill="#fff" stroke="{K}" stroke-width="18" stroke-linejoin="round" paint-order="stroke" dy="48"><textPath href="#b" startOffset="50%" textLength="600" lengthAdjust="spacingAndGlyphs">FINISHER</textPath></text></g>
{star(236,176,46)}{star(858,430,30)}</svg>'''
t=Path(tempfile.mkdtemp());(t/'m.html').write_text(f'<!doctype html><meta charset="utf-8"><style>body{{margin:0;background:transparent}}svg{{display:block}}</style>{svg}','utf8')
subprocess.run([str(m.maps.CHROME),'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run',f'--user-data-dir={t/"p"}','--default-background-color=00000000','--window-size=940,960',f'--screenshot={t/"m.png"}',(t/'m.html').as_uri()],check=True,timeout=60,capture_output=True)
im=Image.open(t/'m.png').convert('RGBA');im=im.crop(im.getbbox());im.save(OUT);print(im.size)

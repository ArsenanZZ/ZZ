"""Cartoon drawing of the 2023 Denver Colfax Marathon medal: bold ink outline, flat colours, white glints.

build_medal_maps.render() picks up tools/data/run50-medals/co-medal.png before the photo cut-out co.png.
"""
import subprocess,sys,tempfile
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).parent))
import build_medal_maps as m
OUT=m.ROOT/'tools/data/run50-medals/co-medal.png';K,S,V,B='#17202c','#cdd8e2','#7d3cc0','#2b8fe6'
o=f'stroke="{K}" stroke-width="11" stroke-linejoin="round"';F='font-family="Arial Black" text-anchor="middle"'
def tx(t,x,y,z,w,s=16):return f'<text x="{x}" y="{y}" {F} font-size="{z}" textLength="{w}" lengthAdjust="spacingAndGlyphs" fill="#fff" stroke="{K}" stroke-width="{s}" stroke-linejoin="round" paint-order="stroke">{t}</text>'
def tower(x,y,w,c,r=3):
    win=''.join(f'<rect x="{x+w*.2+i*w*.34:.0f}" y="{y+22+j*36}" width="{w*.2:.0f}" height="18" fill="#ffe27a"/>' for i in range(2) for j in range(r))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{560-y}" fill="{c}" {o}/>{win}'
star=lambda x,y,r:f'<path d="M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r}Z" fill="#fff" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="940" viewBox="0 0 1000 940"><defs><clipPath id="c"><ellipse cx="500" cy="500" rx="372" ry="312"/></clipPath><path id="t" d="M92 430 A434 374 0 0 1 908 430"/></defs>
<ellipse cx="500" cy="500" rx="478" ry="418" fill="{S}" stroke="{K}" stroke-width="20"/><path d="M58 560 A446 386 0 0 0 300 850" fill="none" stroke="#fff" stroke-width="20" stroke-linecap="round"/><path d="M944 420 A446 386 0 0 1 940 580" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round"/>
<ellipse cx="500" cy="500" rx="372" ry="312" fill="{V}"/>
<g clip-path="url(#c)"><path d="M120 480 L300 268 L400 372 L560 216 L700 366 L770 306 L900 480 V600 H120Z" fill="#a9b9dc" {o}/><path d="M300 268 L346 316 L318 340 L296 318 L262 340 L250 326Z M560 216 L630 292 L596 324 L560 288 L524 326 L484 290Z M770 306 L812 362 L782 372 L760 350 L730 362 L728 342Z" fill="#fff" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>
{tower(346,404,62,'#f0813e')}{tower(414,360,74,'#5fb3f2',4)}{tower(494,418,60,'#f2b84a')}{tower(560,374,72,'#ef5a4c',4)}{tower(638,424,60,'#58c08a')}
<path d="M120 548 H900 V840 H120Z" fill="#58b368" stroke="{K}" stroke-width="11"/><path d="M120 640 Q330 580 500 650 T900 640 V730 Q700 760 540 726 T120 748Z" fill="{B}" stroke="{K}" stroke-width="11"/><path d="M240 676 q30 -18 60 0 t60 0 M560 690 q30 -18 60 0 t60 0" fill="none" stroke="#fff" stroke-width="11" stroke-linecap="round"/>
<path d="M486 632 V568 Q640 536 800 568 V632Z" fill="#fff3d6" {o}/><path d="M520 628 v-50 M552 628 v-54 M740 628 v-54 M772 628 v-50" stroke="{K}" stroke-width="11"/><path d="M590 640 V524 H700 V640 H670 V592 a25 25 0 0 0 -50 0 V640Z" fill="#fff3d6" {o}/>
<g transform="translate(-10 -40)"><path d="M330 812 Q340 742 470 738 Q610 742 622 812Z" fill="#f0813e" {o}/><path d="M346 786 Q470 748 606 786" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"/><path d="M400 806 v-22 M470 802 v-24 M540 806 v-22" stroke="{K}" stroke-width="9"/></g></g>
<ellipse cx="500" cy="500" rx="372" ry="312" fill="none" stroke="{K}" stroke-width="16"/>
<g><path d="M92 652 V572 H314 V652Z" fill="#fff3d6" {o}/><path d="M124 646 v-54 M156 646 v-54 M250 646 v-54 M282 646 v-54" stroke="{K}" stroke-width="11"/><path d="M152 572 V506 H254 V572Z" fill="#fff3d6" {o}/><path d="M146 508 C146 424 176 400 203 396 C230 400 260 424 260 508Z" fill="#ffc52e" {o}/><path d="M203 396 V350" stroke="{K}" stroke-width="13" stroke-linecap="round"/><path d="M176 490 C176 450 186 432 196 424" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path d="M182 652 V612 a21 21 0 0 1 42 0 V652Z" fill="{V}" {o}/></g>
<text {F} font-size="58" fill="#fff" stroke="{K}" stroke-width="15" stroke-linejoin="round" paint-order="stroke"><textPath href="#t" startOffset="20%">DENVER</textPath></text><text {F} font-size="60" fill="#fff" stroke="{K}" stroke-width="15" stroke-linejoin="round" paint-order="stroke"><textPath href="#t" startOffset="80%" textLength="330" lengthAdjust="spacingAndGlyphs">MARATHON</textPath></text>
<ellipse cx="478" cy="122" rx="172" ry="98" fill="{S}" stroke="{K}" stroke-width="18"/><ellipse cx="478" cy="122" rx="146" ry="74" fill="#9a4fe0" stroke="{K}" stroke-width="9"/>{tx('COLFAX',478,148,76,248)}
<ellipse cx="790" cy="752" rx="158" ry="100" fill="{S}" stroke="{K}" stroke-width="18"/><ellipse cx="790" cy="752" rx="130" ry="74" fill="#ef4036" stroke="{K}" stroke-width="9"/>{tx('26.2',790,786,98,206,18)}
{star(902,250,44)}{star(150,800,36)}</svg>'''
t=Path(tempfile.mkdtemp());(t/'m.html').write_text(f'<!doctype html><meta charset="utf-8"><style>body{{margin:0;background:transparent}}svg{{display:block}}</style>{svg}','utf8')
subprocess.run([str(m.maps.CHROME),'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run',f'--user-data-dir={t/"p"}','--default-background-color=00000000','--window-size=1000,940',f'--screenshot={t/"m.png"}',(t/'m.html').as_uri()],check=True,timeout=60,capture_output=True)
im=Image.open(t/'m.png').convert('RGBA');im=im.crop(im.getbbox());im.save(OUT);print(im.size)

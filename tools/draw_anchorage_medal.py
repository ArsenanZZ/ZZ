"""Cartoon drawing of the 2023 Anchorage RunFest marathon medal: bold ink outline, flat colours, white glints.

build_medal_maps.render() picks up tools/data/run50-medals/ak-medal.png before the photo cut-out ak.png.
"""
import subprocess,sys,tempfile
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).parent))
import build_medal_maps as m
OUT=m.ROOT/'tools/data/run50-medals/ak-medal.png';K,O,W='#17202c','#ff8a1e','#7a4a2c'
o=f'stroke="{K}" stroke-width="13" stroke-linejoin="round"';F='font-family="Arial Black" text-anchor="middle"'
def tx(t,x,y,z,w,s=17):return f'<text x="{x}" y="{y}" {F} font-size="{z}" textLength="{w}" lengthAdjust="spacingAndGlyphs" fill="#fff" stroke="{K}" stroke-width="{s}" stroke-linejoin="round" paint-order="stroke">{t}</text>'
tree=lambda x,y,s:f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -92 L30 -46 H16 L42 -4 H-42 L-16 -46 H-30Z" fill="#2f9e6b" stroke="{K}" stroke-width="11" stroke-linejoin="round"/></g>'
star=lambda x,y,r:f'<path d="M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r}Z" fill="#fff" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
# wings: long feathered shapes from the body up to both edges
LW='M430 640 C330 560 200 500 92 420 C40 380 6 300 18 236 C44 214 66 226 78 246 C84 214 112 206 130 232 C140 206 170 208 182 238 C200 222 222 232 232 262 C300 340 420 440 540 540Z'
RW='M500 610 C560 500 700 420 800 330 C850 280 880 214 904 168 C936 166 944 190 936 214 C966 216 968 244 952 264 C974 274 972 300 950 318 C962 334 954 356 930 366 C900 440 760 540 610 650Z'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="990" height="1010" viewBox="0 0 990 1010"><defs><clipPath id="c"><path d="M128 640 A372 372 0 1 1 856 610 L790 640 L160 720Z"/></clipPath><path id="t" d="M122 470 A380 380 0 0 1 868 470"/></defs>
<path d="M340 150 V24 H650 V150" fill="none" stroke="{K}" stroke-width="58" stroke-linejoin="round"/><path d="M340 150 V24 H650 V150" fill="none" stroke="#aebccb" stroke-width="28" stroke-linejoin="round"/>
<circle cx="495" cy="540" r="446" fill="{O}" stroke="{K}" stroke-width="20"/><path d="M88 660 A426 426 0 0 0 300 916" fill="none" stroke="#ffc98a" stroke-width="20" stroke-linecap="round"/>
<g clip-path="url(#c)"><rect x="90" y="200" width="820" height="560" fill="#8fd6f5"/><circle cx="520" cy="330" r="82" fill="#ffd23f" {o}/>
<path d="M90 560 L250 330 L370 470 L500 392 L640 500 L760 340 L920 560 V640 H90Z" fill="#6f8fc9" {o}/><path d="M250 330 L306 396 L276 424 L252 398 L222 428 L200 402Z M500 392 L560 438 L530 452 L504 434 L474 456 L452 422Z M760 340 L806 404 L776 418 L756 394 L726 420 L706 408Z" fill="#fff" stroke="{K}" stroke-width="9" stroke-linejoin="round"/>
<path d="M90 580 Q300 540 500 580 T920 570 V760 H90Z" fill="#2b8fe6" {o}/><path d="M90 640 Q260 606 420 650 V760 H90Z M600 650 Q760 600 920 630 V760 H600Z" fill="#58b368" {o}/>{tree(196,668,.8)}{tree(262,690,1)}{tree(724,640,.8)}{tree(792,636,1)}</g>
<path d="M128 640 A372 372 0 1 1 856 610 L790 640 L160 720Z" fill="none" stroke="{K}" stroke-width="15" stroke-linejoin="round"/>
<text {F} font-size="50" fill="#fff" stroke="{K}" stroke-width="13" stroke-linejoin="round" paint-order="stroke" dy="-5"><textPath href="#t" startOffset="50%" textLength="500" lengthAdjust="spacingAndGlyphs">ANCHORAGE RUNFEST</textPath></text>
<g><path d="{LW}" fill="{W}" {o}/><path d="{RW}" fill="{W}" {o}/><path d="M100 300 C170 380 290 450 400 530 M170 296 C240 370 350 440 460 530 M900 252 C830 370 700 450 590 560 M914 312 C840 420 740 490 620 600" fill="none" stroke="#b98253" stroke-width="13" stroke-linecap="round"/>
<path d="M560 690 L716 700 L748 734 L704 742 L728 772 L680 772 L686 800 L560 772Z" fill="#fff" {o}/>
<path d="M380 580 C440 520 560 540 620 640 C660 710 640 790 590 802 C520 812 440 740 390 690Z" fill="{W}" {o}/><path d="M470 640 q18 22 40 8 M530 690 q18 22 40 8 M490 712 q18 22 40 8" fill="none" stroke="#b98253" stroke-width="11" stroke-linecap="round"/>
<path d="M470 566 C440 510 340 508 306 572 C290 612 304 664 350 690 C380 706 412 706 426 690 C420 660 440 640 462 634 C452 610 456 590 470 566Z" fill="#fff" {o}/>
<path d="M312 590 C262 590 228 622 236 676 C250 662 268 656 286 660 C304 664 322 656 330 642Z" fill="#ffc52e" {o}/><path d="M338 572 L392 588" stroke="{K}" stroke-width="15" stroke-linecap="round"/><circle cx="364" cy="606" r="13" fill="{K}"/></g>
{tx('FISHINER',486,926,112,480,22)}
{star(842,820,44)}{star(150,800,32)}</svg>'''
t=Path(tempfile.mkdtemp());(t/'m.html').write_text(f'<!doctype html><meta charset="utf-8"><style>body{{margin:0;background:transparent}}svg{{display:block}}</style>{svg}','utf8')
subprocess.run([str(m.maps.CHROME),'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run',f'--user-data-dir={t/"p"}','--default-background-color=00000000','--window-size=990,1010',f'--screenshot={t/"m.png"}',(t/'m.html').as_uri()],check=True,timeout=60,capture_output=True)
im=Image.open(t/'m.png').convert('RGBA');im=im.crop(im.getbbox());im.save(OUT);print(im.size)

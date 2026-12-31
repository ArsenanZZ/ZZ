"""Cartoon drawing of the 2020 Louisville Marathon medal: state-shaped foot, sun rays, skyline on the hill."""
from cartoon_medal import K,save,star,tx
import math
o=f'stroke="{K}" stroke-width="13" stroke-linejoin="round"';A,B,C='#b9c0c8','#8b95a1','#dfe4ea'
B0='M90 50 H850 V880 L930 962 L830 1090 H60 V960 L30 930 V860 L90 820Z'
rays=''.join(f'<path d="M470 640 L{470+1000*math.sin(math.radians(a)):.0f} {640-1000*math.cos(math.radians(a)):.0f} L{470+1000*math.sin(math.radians(a+15)):.0f} {640-1000*math.cos(math.radians(a+15)):.0f}Z" fill="#35a8ee"/>' for a in range(-97,97,30))
def run(x,y,z,f):
    L=lambda p,w:f'<path d="{p}" fill="none" stroke="{K}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<g transform="translate({x} {y}) scale({z*f} {z})"><circle cx="14" cy="-112" r="19" fill="{K}"/>'+L('M8 -78 L-4 -26',34)+L('M-2 -24 L36 -2 L22 48',19)+L('M-6 -24 L-26 18 L-66 22',19)+L('M8 -76 L36 -48 L62 -66',14)+L('M4 -76 L-30 -58 L-38 -26',14)+'</g>'
save(f'''<defs><clipPath id="c"><path d="{B0}"/></clipPath></defs>
<path d="{B0}" fill="{A}" {o}/><g clip-path="url(#c)"><path d="M90 50 H850 V640 H90Z" fill="#232a7c"/>{rays}
<path d="M250 470 V400 H300 V350 H340 V410 H370 V300 H420 V330 H450 V270 H500 V360 H530 V320 H580 V400 H640 V470Z" fill="{C}" {o}/><circle cx="690" cy="430" r="40" fill="{C}" {o}/>
<path d="M60 760 C150 540 300 440 470 440 C650 440 800 540 880 760 V900 H60Z" fill="{B}" {o}/>
<path d="M60 750 C220 690 330 800 480 760 C640 716 740 700 900 750 V850 C740 800 640 820 480 862 C330 900 220 790 60 850Z" fill="#232a7c" {o}/></g>
<path d="{B0}" fill="none" stroke="{K}" stroke-width="15" stroke-linejoin="round"/>
<path d="M470 500 C510 548 508 590 488 622 H452 C432 590 430 548 470 500Z M440 622 C400 560 352 596 376 640 C392 660 420 650 440 640Z M500 622 C540 560 588 596 564 640 C548 660 520 650 500 640Z M446 640 H494 L484 690 L470 706 L456 690Z" fill="{C}" stroke="{K}" stroke-width="9" stroke-linejoin="round"/>
{run(240,690,.95,1)}{run(690,680,1.02,1)}
{tx('LOUISVILLE',470,168,128,740,26,'#ffc23a')}{tx('MARATHON',470,270,112,640,24,'#ffc23a')}
<rect x="150" y="892" width="650" height="126" fill="{C}" {o}/>{tx('FINISHER',480,990,104,540,20,'#5d78ff')}{tx('2020',470,1078,52,190,14)}{star(786,330,36)}{star(112,900,30)}''',960,1120,'run50-medals/ky-louisville-medal.png')

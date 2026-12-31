"""Cartoon drawing of the 2021 Cleveland Marathon medal: an openwork silver ring with the skyline standing in it."""
from cartoon_medal import K,save,star,tx
o=f'stroke="{K}" stroke-width="13" stroke-linejoin="round"';A,B,C='#c3ccd8','#98a5b8','#e6ebf2'
win=lambda x0,x1,y0,y1:''.join(f'<path d="M{x} {y0} V{y1}" stroke="{K}" stroke-width="7" stroke-dasharray="13 13"/>' for x in range(x0,x1,22))
save(f'''<defs><clipPath id="c"><circle cx="500" cy="560" r="420"/></clipPath></defs>
<path d="M300 40 H700 V190 H300Z" fill="{A}" {o}/><path d="M350 78 H650" stroke="{K}" stroke-width="30" stroke-linecap="round"/>
<circle cx="500" cy="560" r="400" fill="none" stroke="{K}" stroke-width="96"/><circle cx="500" cy="560" r="400" fill="none" stroke="{A}" stroke-width="62"/>
<g clip-path="url(#c)">
<path d="M150 600 V330 L172 296 L186 232 L200 296 L222 330 V600Z" fill="{C}" {o}/>{win(168,220,350,590)}
<path d="M222 480 H330 V620 H222Z" fill="{B}" {o}/><path d="M330 420 L350 392 H440 L460 420 V620 H330Z" fill="{A}" {o}/>{win(354,450,440,600)}
<path d="M480 620 V430 H500 V360 H518 L528 300 L538 232 L548 300 L558 360 H576 V430 H596 V620Z" fill="{C}" {o}/>{win(508,590,446,600)}
<path d="M618 330 Q740 288 870 330 L852 372 V640 H640 V372Z" fill="{B}" {o}/>{win(664,850,384,610)}
<path d="M40 590 H960 V1000 H40Z" fill="#7f8da3" {o}/><path d="M90 640 q40 -22 80 0 t80 0 M700 910 q36 -20 72 0 t72 0 M190 870 q36 -20 72 0 M560 940 q36 -20 72 0" fill="none" stroke="{C}" stroke-width="13" stroke-linecap="round"/></g>
<path d="M118 700 A400 400 0 0 0 882 700" fill="none" stroke="{K}" stroke-width="0"/>
<rect x="312" y="116" width="376" height="104" rx="16" fill="#2f63c9" {o}/>{tx('1978 – 2021',500,190,62,320,0)}
{tx('CLEVELAND',500,728,142,860,32,'#4d8dff')}{tx('MARATHON',500,816,82,480,24)}{tx('26.2',500,938,132,310,28,'#5fe04a')}
{star(872,300,46)}{star(104,820,34)}''',1000,1010,'run50-medals/oh-cleveland-medal.png')

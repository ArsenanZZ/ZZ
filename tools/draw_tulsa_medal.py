"""Cartoon drawing of the 2026 Williams Route 66 Marathon medal: a white disc with tail fins, red shield, blue 66."""
from cartoon_medal import K,save,star,tx,arc
o=f'stroke="{K}" stroke-width="13" stroke-linejoin="round"';R,B,W='#e23a34','#2a62b8','#fbf8ee'
SH=lambda s:f'<path transform="translate(500 508) scale({s})" d="M-118 -190 C-70 -166 -34 -170 0 -198 C34 -170 70 -166 118 -190 L170 -140 C142 -92 176 -46 176 10 C176 108 74 136 0 190 C-74 136 -176 108 -176 10 C-176 -46 -142 -92 -170 -140Z"'
dots=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x,y,r,c in((330,430,15,R),(322,520,18,'#f0b030'),(346,600,16,'#2f9a8e'),(420,690,17,B),(500,726,15,'#f0b030'),(584,690,17,R),(656,600,16,B),(680,516,18,'#2f9a8e'),(668,428,15,'#f0b030'),(392,344,13,B),(610,344,13,'#2f9a8e')))
save(f'''<defs><path id="t" d="M196 508 A304 304 0 0 1 804 508"/><path id="d" d="M150 508 A350 350 0 0 0 850 508"/></defs>
<path d="M196 420 L30 190 L70 178 L300 330Z M804 420 L970 190 L930 178 L700 330Z" fill="{R}" {o}/>
<ellipse cx="500" cy="940" rx="236" ry="52" fill="#aeb8c2" {o}/><path d="M440 850 H560 V930 H440Z" fill="#8b95a1" {o}/>
<circle cx="500" cy="508" r="386" fill="{W}" {o}/><circle cx="500" cy="508" r="250" fill="#dfe6ea" {o}/>{dots}
{SH(1.0)} fill="{R}" {o}/>{tx('TULSA',500,430,74,214,16)}
{tx('66',500,612,196,220,26,'#fff')}
<g fill="{B}" font-family="Arial Black" font-weight="900" font-size="69" text-anchor="middle"><text><textPath href="#t" startOffset="50%" textLength="860" lengthAdjust="spacingAndGlyphs">WILLIAMS ROUTE 66 MARATHON</textPath></text></g>
<g fill="{R}" font-family="Arial Black" font-weight="900" font-size="70" text-anchor="middle"><text><textPath href="#d" startOffset="50%" textLength="400" lengthAdjust="spacingAndGlyphs">MARATHON</textPath></text></g>
{star(212,640,32)}{star(788,640,32)}''',1000,1010,'run50-medals/tulsa-medal.png')

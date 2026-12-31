"""Cartoon drawing of the 2026 Buckeye Marathon medal: biplane, sun rays, runners between cacti, RACE TO THE RUNWAY plate."""
from cartoon_medal import K,save,star,tx
import math
o=f'stroke="{K}" stroke-width="13" stroke-linejoin="round"';B,Y,O,R,D='#2f86cf','#ffc53a','#f28a22','#b23a2c','#23242e'
body='M160 210 H760 V760 L820 960 L460 1150 L100 960 L160 760Z'
rays=''.join(f'<path d="M460 560 L{460+700*math.sin(math.radians(a)):.0f} {560-700*math.cos(math.radians(a)):.0f} L{460+700*math.sin(math.radians(a+9)):.0f} {560-700*math.cos(math.radians(a+9)):.0f}Z" fill="{O}"/>' for a in range(-94,94,18))
def run(x,z):
    L=lambda p,w:f'<path d="{p}" fill="none" stroke="{K}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<g transform="translate({x} 560) scale({z})"><circle cx="14" cy="-112" r="19" fill="{K}"/>'+L('M8 -78 L-4 -26',34)+L('M-2 -24 L36 -2 L22 48',19)+L('M-6 -24 L-26 18 L-66 22',19)+L('M8 -76 L36 -48 L62 -66',14)+L('M4 -76 L-30 -58 L-38 -26',14)+'</g>'
cac=lambda x:f'<path d="M{x} 640 V380 M{x} 520 H{x-44} V440 M{x} 480 H{x+44} V410" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
save(f'''<defs><clipPath id="c"><path d="M200 250 H720 V720 H200Z"/></clipPath></defs>
<path d="{body}" fill="{B}" {o}/><path d="M200 250 H720 V760 L772 936 L460 1098 L148 936 L200 760Z" fill="{D}" stroke="{K}" stroke-width="9"/>
<g clip-path="url(#c)"><path d="M200 250 H720 V720 H200Z" fill="{Y}"/>{rays}<circle cx="460" cy="560" r="96" fill="{Y}"/><path d="M200 600 L300 548 L400 604 L520 560 L620 604 L720 552 V720 H200Z" fill="{R}"/>{cac(262)}{cac(662)}{run(360,.86)}{run(456,.92)}{run(552,.86)}</g>
<g><path d="M250 118 L300 250 M560 112 L600 240 M420 116 L460 240" stroke="{K}" stroke-width="12"/><path d="M120 128 L700 72 L716 112 L136 172Z" fill="{B}" {o}/>
<path d="M300 206 C420 170 560 160 690 176 L716 268 C600 300 470 300 330 268 L200 232 L186 168 L232 172Z" fill="{B}" {o}/><path d="M206 296 L700 240 L716 276 L222 338Z" fill="#54a7e6" {o}/>
<circle cx="716" cy="222" r="54" fill="{D}" {o}/><circle cx="716" cy="222" r="17" fill="{Y}"/><path d="M716 120 V324" stroke="{K}" stroke-width="13" stroke-linecap="round"/><circle cx="540" cy="352" r="30" fill="{D}" stroke="#fff" stroke-width="7"/></g>
<path d="M40 730 H210 L250 680 H670 L710 730 H880 L860 920 H60Z" fill="{D}" stroke="{K}" stroke-width="26" stroke-linejoin="round"/><path d="M40 730 H210 L250 680 H670 L710 730 H880 L860 920 H60Z" fill="{D}" stroke="{Y}" stroke-width="10" stroke-linejoin="round"/>
{tx('BUCKEYE MARATHON',460,768,58,560,12,'#5fb4f2')}{tx('RACE',222,884,118,276,18)}{tx('RUNWAY',658,884,118,376,18)}
{tx('TO',411,826,44,56,8,Y)}{tx('THE',411,872,44,72,8,Y)}{tx('2026',460,1016,76,210,14,Y)}{star(180,960,28)}{star(770,560,34)}''',920,1170,'run50-medals/buckeye-medal.png')

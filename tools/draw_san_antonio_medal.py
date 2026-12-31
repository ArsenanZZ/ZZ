"""Cartoon drawing of the 2023 San Antonio marathon medal: a wreath of yellow and red flowers around a small dancer in red."""
import math
from cartoon_medal import K,save,star,tx
R,Y,G='#e3263b','#ffc629','#1f9d5c'
def flower(x,y,r,c,a=0,n=6):
    p=''.join(f'<circle cx="{x+r*.6*math.cos(a+i*2*math.pi/n):.0f}" cy="{y+r*.6*math.sin(a+i*2*math.pi/n):.0f}" r="{r*.4:.0f}" fill="{c}" stroke="{K}" stroke-width="13"/>' for i in range(n))
    return p+f'<circle cx="{x}" cy="{y}" r="{r*.56:.0f}" fill="{c}"/><circle cx="{x}" cy="{y}" r="{r*.24:.0f}" fill="#fff" stroke="{K}" stroke-width="9"/>'
def leaf(t):
    return f'<path d="M0 0 Q70 -70 0 -150 Q-70 -70 0 0Z" transform="translate({500+330*math.cos(t):.0f} {500+330*math.sin(t):.0f}) rotate({math.degrees(t)+90:.0f})" fill="{G}" stroke="{K}" stroke-width="13" stroke-linejoin="round"/>'
n=10;w=''.join(leaf((i+.5)*2*math.pi/n) for i in range(n))+''.join(flower(500+352*math.cos(i*2*math.pi/n),500+352*math.sin(i*2*math.pi/n),132,(Y,R)[i%2],i) for i in range(n))
o=f'stroke="{K}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"'
def limb(d,c='#d98b5a'):return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="19" stroke-linecap="round" stroke-linejoin="round"/>'
save(f'''{w}<circle cx="500" cy="500" r="292" fill="#fff0c2" stroke="{K}" stroke-width="18"/>
{limb('M536 640 L560 730')}<path d="M536 742 h52 v-24 h-30Z" fill="{R}" {o}/>
<path d="M478 548 C420 556 330 590 306 660 C290 706 330 732 372 716 C400 744 446 742 470 716 C504 736 548 720 566 684 C590 640 560 574 536 548Z" fill="{R}" {o}/><path d="M470 590 Q410 630 372 706 M506 600 Q488 660 470 706" fill="none" stroke="#ff8a90" stroke-width="12" stroke-linecap="round"/>
{limb('M480 484 L410 520 L372 600')}{limb('M536 484 L612 500 L640 440')}
<path d="M468 470 Q508 494 548 470 L538 552 H478Z" fill="{R}" {o}/>
<circle cx="508" cy="424" r="38" fill="#d98b5a" {o}/><path d="M468 424 C462 370 554 370 548 424 C530 400 490 400 468 424Z" fill="{K}" {o}/><circle cx="476" cy="384" r="17" fill="{Y}" stroke="{K}" stroke-width="9"/>
{tx('SAN ANTONIO',500,322,128,800,30)}{tx('MARATHON',500,880,132,700,30,Y)}{star(884,176,46)}{star(98,812,36)}''',1000,1000,'san-antonio-medal.png')

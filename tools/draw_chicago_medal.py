"""Cartoon drawing of the 2023 Chicago Marathon medal: silver ring, broken six-point star, Willis Tower and skyline."""
import math
from cartoon_medal import K,arc,save,star
o=f'stroke="{K}" stroke-width="12" stroke-linejoin="round"'
def tower(x,y,w,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{800-y}" fill="{c}" {o}/>'+''.join(f'<rect x="{x+w*.22+i*w*.34:.0f}" y="{y+26+j*42}" width="{w*.2:.0f}" height="20" fill="#ffe27a"/>' for i in range(2) for j in range(int((700-y)/42)))
def shard(a,r0,r1,r2,w): # one arm of the star, cut loose from its neighbours
    p=lambda r,q:(500+r*math.sin(a)+q*math.cos(a),500-r*math.cos(a)+q*math.sin(a))
    return 'M'+' L'.join(f'{x:.0f} {y:.0f}' for x,y in(p(r2,0),p(r1,w),p(r0,w*.3),p(r0,-w*.3),p(r1,-w)))+'Z'
arms=''.join(f'<path d="{shard(math.radians(60*i),24,124,292,50)}" fill="#fff" {o}/>' for i in range(6))
save(f'''<defs><clipPath id="c"><circle cx="500" cy="500" r="340"/></clipPath><path id="t" d="M118 500 A382 382 0 0 1 882 500"/><path id="b" d="M64 500 A436 436 0 0 0 936 500"/></defs>
<circle cx="500" cy="500" r="478" fill="#c6d1dc" stroke="{K}" stroke-width="20"/><circle cx="500" cy="500" r="340" fill="#2f63c9"/>
<g clip-path="url(#c)">{tower(176,520,84,'#7fc4f2')}{tower(262,440,76,'#f0813e')}{tower(660,430,80,'#58c08a')}{tower(744,520,90,'#f2b84a')}{tower(576,480,82,'#ef5a4c')}
<path d="M372 250 v-90 M424 250 v-90" stroke="{K}" stroke-width="16" stroke-linecap="round"/>{tower(342,250,114,'#46557a')}
<path d="M140 700 H860 V860 H140Z" fill="#38b6e8" {o}/><path d="M230 752 q30 -20 60 0 t60 0 M640 760 q30 -20 60 0 t60 0" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/></g>
<circle cx="500" cy="500" r="340" fill="none" stroke="{K}" stroke-width="16"/>{arms}

{arc('CHICAGO','t',92,460,18)}{arc('MARATHON','b',92,600,18)}
<path d="M62 560 A442 442 0 0 1 100 320" fill="none" stroke="#fff" stroke-width="20" stroke-linecap="round"/>{star(876,214,46)}{star(118,826,34)}''',1000,1000,'chicago-medal.png')

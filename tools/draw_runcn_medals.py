"""Cartoon medals of the RunCN races, drawn after the author's real ones. Usage: python tools/draw_runcn_medals.py [key ...]"""
import math,sys
from concurrent.futures import ThreadPoolExecutor
from draw_state_medals import *
from draw_state_medals import M,medal,tx,star,K
M.clear();D='runcn-medals/%s-medal.png'
def O(k,w=900,h=900):return medal(D%k,w,h)
@O('liupanshui',900,940)
def liupanshui(): # 2026: silver twelve-sided rim, a five-petal flower with pin stamens, blue glitter, a runner in the middle
    X,Y=450,490;b=P('M270 130 L290 30 H610 L630 130Z','#c9d1da',16)+B(330,48,240,44,K,0,10)
    b+=P(pts([(X+(430 if i%2 else 404)*math.sin(math.pi*i/12),Y-(430 if i%2 else 404)*math.cos(math.pi*i/12)) for i in range(24)]),'#cfd6de',18)+C(X,Y,356,'#8fa1b3',13)
    b+=''.join(f'<circle cx="{X}" cy="{Y}" r="{r}" fill="none" stroke="#dfe6ee" stroke-width="8"/>' for r in(336,314,292))
    for i in range(5):
        b+=G(f'translate({X} {Y}) rotate({72*i})',P('M0 -70 C-150 -150 -150 -330 -58 -338 C-30 -340 -14 -326 0 -308 C14 -326 30 -340 58 -338 C150 -330 150 -150 0 -70Z','#eef2f6',13)+P('M0 -110 C-96 -170 -96 -282 -48 -288 C-26 -290 -12 -276 0 -262 C12 -276 26 -290 48 -288 C96 -282 96 -170 0 -110Z',('#5f7186','#5f7186','#1f63c8','#1f63c8','#5f7186')[i],10)+''.join(G(f'rotate({a})',L('M0 -110 V-%d'%h,9,'#eef2f6')+C(0,-h,13,'#fff',7)) for a,h in((-26,170),(-13,196),(0,222),(13,196),(26,170))))
    b+=''.join(star(x,y,15) for x,y in((620,690),(580,740),(330,720),(290,680)))
    return b+C(X,Y,136,'#dfe6ee',14)+f'<circle cx="{X}" cy="{Y}" r="120" fill="none" stroke="{K}" stroke-width="10" stroke-dasharray="9 12"/>'+run(X-4,Y+2,.78,'#1f63c8')+C(X+8,Y-87,15,'#f2802a',0)+tx('42.195',X,Y+92,62,160,14,'#2f8f4e')
def draw(k):
    f,o,w,h=M[k];save(f(),w,h,o)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as e:list(e.map(draw,sys.argv[1:] or M))

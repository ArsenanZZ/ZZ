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
@O('chuxiong',900,1010)
def chuxiong(): # 2026: gold disc with sun rings, a silver gate on top that flips, red flames and flowers below
    X,Y=450,610;b=P('M330 150 L350 20 H550 L570 150Z','#d8282c',16)
    b+=P(pts([(X+(392 if i%2 else 372)*math.sin(math.pi*i/14),Y-(392 if i%2 else 372)*math.cos(math.pi*i/14)) for i in range(28)]),'#e8a91c',18)+C(X,Y,330,'#ffd24a',13)
    b+=''.join(G(f'translate({X} {Y}) rotate({a})',P('M-15 -300 L0 -326 L15 -300 L0 -276Z','#e8a91c',6)) for a in range(0,360,15))
    b+=C(X,Y-30,206,'#f4b92c',11)+''.join(G(f'translate({X} {Y-30}) rotate({a})',P('M-20 -128 L0 -186 L20 -128Z','#ffe48a',8)) for a in range(0,360,36))+C(X,Y-30,112,'#ffe48a',11)+C(X,Y-30,54,'#e8a91c',10)
    b+=P('M160 742 C190 700 214 716 222 676 C252 716 270 736 262 772 C300 760 330 776 352 800 H548 C570 776 600 760 638 772 C630 736 648 716 678 676 C686 716 710 700 740 742 C694 880 570 936 450 936 C330 936 206 880 160 742Z','#d8282c',12)
    b+=''.join(C(x,y,30,'#ffd24a',9)+C(x,y,10,'#d8282c',0) for x,y in((350,856),(450,872),(550,856)))
    b+=B(196,250,508,44,'#aeb8c2',6,12)+''.join(B(x,268,40,92,'#dfe6ee',4,11) for x in(214,338,522,646))+P('M160 262 C214 250 232 226 240 196 H660 C668 226 686 250 740 262 L700 276 H200Z','#cfd6de',13)+P('M300 200 C336 190 352 168 358 138 H542 C548 168 564 190 600 200 L570 212 H330Z','#eef2f6',12)+B(372,286,156,52,'#eef2f6',6,10)+''.join(C(x,312,9,K,0) for x in(410,450,490))
    return b
def draw(k):
    f,o,w,h=M[k];save(f(),w,h,o)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as e:list(e.map(draw,sys.argv[1:] or M))

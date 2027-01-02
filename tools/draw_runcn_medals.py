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
@O('lhasa',900,1060)
def lhasa(): # 2026 half marathon: a blue opera mask with a moon on the forehead, red crown, gold frame, tassels on both sides
    X=450;b=P('M360 20 H540 V150 H360Z','#e9b93a',14)+P('M330 110 C330 80 390 90 450 50 C510 90 570 80 570 110 C570 190 540 210 540 290 H360 C360 210 330 190 330 110Z','#1f8a58',15)+P('M450 92 C490 130 484 190 450 214 C416 190 410 130 450 92Z','#d8282c',9)+C(X,166,16,'#ffd24a',6)
    b+=P('M110 590 C110 360 270 240 450 240 C630 240 790 360 790 590 L690 620 H210Z','#d8282c',18)+P('M168 560 C176 390 300 296 450 296 C600 296 724 390 732 560','none',12).replace('#17202C','#ffd24a')
    b+=''.join(C(X+276*math.sin(a),566-276*math.cos(a)*.98,17,'#ffd24a',7) for a in(-1.1,-.74,-.37,0,.37,.74,1.1))
    b+=P('M230 560 C230 420 330 340 450 340 C570 340 670 420 670 560 C670 760 570 900 450 940 C330 900 230 760 230 560Z','#ffd24a',16)+P('M266 560 C266 440 350 374 450 374 C550 374 634 440 634 560 C634 740 548 862 450 898 C352 862 266 740 266 560Z','#2346a8',10)
    b+=P('M414 410 A44 44 0 1 0 492 410 A52 52 0 0 1 414 410Z','#ffe48a',7)+''.join(star(x,y,13) for x,y in((340,470),(560,470),(450,500)))
    for q in(-1,1):b+=P(f'M{X+q*34} 566 C{X+q*80} 510 {X+q*130} 520 {X+q*156} 560 C{X+q*120} 548 {X+q*84} 552 {X+q*34} 566Z','#ffd24a',7)+P(f'M{X+q*44} 616 C{X+q*74} 590 {X+q*112} 592 {X+q*136} 614 C{X+q*108} 634 {X+q*74} 636 {X+q*44} 616Z','#fff',8)+C(X+q*90,614,11,K,0)
    b+=P('M436 590 L420 700 C430 722 470 722 480 700 L464 590Z','#ffd24a',8)+P('M370 766 C410 748 430 764 450 760 C470 764 490 748 530 766 C510 806 480 816 450 816 C420 816 390 806 370 766Z','#ffd24a',9)+P('M396 772 H504','none',8)
    for q in(-1,1):
        x=X+q*330;b+=G(f'translate({x} 650) rotate(45)',B(-44,-44,88,88,'#ffd24a',12,13)+B(-18,-18,36,36,'#e8a91c',5,9))
        for k,c in enumerate(('#d8282c','#f2802a','#ffd24a','#1f8a58')):b+=P(f'M{x-38+k*20} 712 L{x-44+k*22} {930-abs(k-1.5)*14} H{x-26+k*22} L{x-20+k*20} 712Z',c,7)
        b+=B(x-44,700,88,24,'#e8a91c',8,10)
    return b
@O('xining',940,1060)
def xining(): # 2026: a big gold flower that folds open onto snow mountains and blue waves, 2261 down the middle
    X=470;b=P('M350 20 H590 V190 H350Z','#1f63c8',14)
    n=14;b+=''.join(C(X+318*math.sin(2*math.pi*i/n),540-318*math.cos(2*math.pi*i/n),82,'#e8a91c',16) for i in range(n))+C(X,540,350,'#ffd24a',0)+C(X,540,322,'#1f63c8',9)
    for i in range(-4,5):
        a=i*.42;q=lambda r,t:f'{X+r*math.sin(a+t):.1f} {540-r*math.cos(a+t):.1f}'
        b+=P(f'M{q(120,-.3)} L{q(210,-.2)} Q{q(262,-.12)} {q(304,0)} Q{q(262,.12)} {q(210,.2)} L{q(120,.3)}Z','#f2802a',9)+C(X+226*math.sin(a),540-226*math.cos(a),17,'#ffd24a',6)
    b+=P('M148 540 H792 C792 720 650 862 470 862 C290 862 148 720 148 540Z','#7cc4f2',10)
    for q in(-1,1):
        x=lambda v:X+q*v
        b+=P(f'M{x(60)} 690 L{x(128)} 590 L{x(168)} 632 L{x(232)} 540 L{x(322)} 660 V690Z','#fff',10)+P(f'M{x(232)} 540 L{x(262)} 580 L{x(236)} 600 L{x(206)} 578Z','#9fb9da',6)
        b+=P(f'M{x(40)} 690 C{x(120)} 650 {x(240)} 650 {x(316)} 672 C{x(290)} 770 {x(190)} 850 {x(40)} 860Z','#1f63c8',10)
        for cx,cy,rr in((106,742,42),(196,724,38),(128,812,30)):b+=C(x(cx),cy,rr,'#3f9fe6',8)+C(x(cx),cy,rr*.45,'#fff',6)
    b+=P('M470 330 C560 430 560 520 536 620 C528 720 520 800 470 900 C420 800 412 720 404 620 C380 520 380 430 470 330Z','#ffd24a',13)+P('M470 384 C526 460 526 530 506 620 C500 700 496 764 470 824 C444 764 440 700 434 620 C414 530 414 460 470 384Z','#174a9c',8)
    for i,c in enumerate('2261'):b+=tx(c,470,516+i*84,80,'#ffe48a')
    return b
@O('harbin26',980,1060)
def harbin26(): # 2026 "ice and snow crown": a gold crown with two handles, a snowflake on top, the twin towers of the bridge on a disc, lilac flowers below
    X=490;b=P('M400 20 H580 V200 H400Z','#f2602a',14)
    for q in(-1,1):
        x=lambda v:X+q*v
        b+=P(f'M{x(225)} 420 C{x(330)} 330 {x(440)} 380 {x(440)} 500 C{x(440)} 640 {x(320)} 720 {x(225)} 830 L{x(190)} 770 C{x(270)} 680 {x(372)} 610 {x(372)} 500 C{x(372)} 440 {x(310)} 420 {x(225)} 480Z','#e8a91c',15)
    b+=P('M490 190 L600 290 L720 330 C740 480 720 640 700 760 L740 960 C580 1010 400 1010 240 960 L280 760 C260 640 240 480 260 330 L380 290Z','#ffd24a',17)
    b+=P('M490 250 L590 334 L676 364 C694 500 676 640 660 752 H320 C304 640 286 500 304 364 L390 334Z','#c8242c',10)
    b+=C(X,590,186,'#e8a91c',13)+C(X,590,158,'#ffd24a',8)
    b+=''.join(P(f'M{x-20} 700 V520 L{x} 462 L{x+20} 520 V700Z','#e8a91c',8) for x in(452,532))+P('M452 560 H532','none',8)+P('M340 690 H640','none',9)+''.join(P(f'M{a} {c} L{d} 690','none',5) for a,c,d in((452,520,366),(452,560,404),(532,520,618),(532,560,578)))
    f=''.join(f'<g transform="rotate({i*60} {X} 290)">'+f'<path d="M{X} 290 V172 M{X} 226 L{X-32} 196 M{X} 226 L{X+32} 196" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'+'</g>' for i in range(6))
    b+=f+f.replace(K,'#eef6ff').replace('width="30"','width="15"')+C(X,290,26,'#8fd0f5',8)
    for cx,cy,rr in((312,880,32),(372,848,36),(434,882,34),(490,846,36),(546,882,34),(608,848,36),(668,880,32)):b+=''.join(C(cx+rr*.62*math.cos(a),cy+rr*.62*math.sin(a),rr*.5,'#b98ae8',6) for a in(.8,2.36,3.93,5.5))+C(cx,cy,rr*.24,'#ffd24a',4)
    return b
@O('xiangyang',900,1040)
def xiangyang(): # 2025: a gold coin with scroll handles, the two stadiums, Zhuge Liang and the Longzhong gate on red, gold waves below, a green horse in the middle that turns
    X,Y=450,600;G,Y2='#e8a91c','#ffd24a';b=P('M340 16 H560 V200 H340Z','#c8242c',14)+''.join(P(f'M{x} 40 h26 v26 h-26Z M{x} 96 h26 v26 h-26Z','none',6) for x in(372,437,502))
    for q in(-1,1):
        x=lambda v:X+q*v
        b+=f'<path d="M{x(70)} 176 C{x(250)} 150 {x(290)} 300 {x(190)} 292 C{x(140)} 284 {x(150)} 220 {x(196)} 234" fill="none" stroke="{K}" stroke-width="50" stroke-linecap="round"/><path d="M{x(70)} 176 C{x(250)} 150 {x(290)} 300 {x(190)} 292 C{x(140)} 284 {x(150)} 220 {x(196)} 234" fill="none" stroke="{Y2}" stroke-width="25" stroke-linecap="round"/>'
    b+=C(X,Y,400,Y2,17)+C(X,Y,352,'#c8242c',11)
    # stadiums on the left, the sage and the gate on the right
    b+=P('M176 470 C230 380 380 340 440 352 L446 402 C360 420 260 450 196 502Z',G,10)+P('M236 440 L270 470 M290 410 L318 446 M346 386 L366 422 M400 370 L410 408','none',6)
    b+=P('M122 560 C130 500 300 490 318 548 L312 612 C270 650 160 650 126 620Z',Y2,11)+f'<ellipse cx="220" cy="552" rx="62" ry="20" fill="#c8242c" stroke="{K}" stroke-width="8"/>'
    b+=P('M566 300 h52 v24 h-52Z',Y2,8)+C(592,346,24,Y2,8)+P('M556 376 C590 360 620 372 636 400 L656 520 H536 L548 410Z',G,10)+P('M560 410 L524 380 L508 340 L540 352 L568 392Z','#fff',7)
    b+=P('M650 470 L704 440 L764 470 L758 490 H656Z',Y2,8)+''.join(P(f'M{x} 490 h16 v100 h-16Z',G,7) for x in(662,698,736))+P('M650 520 H768','none',8)
    for q in(-1,1):
        x=lambda v:X+q*v
        b+=P(f'M{x(350)} 640 C{x(300)} 620 {x(240)} 690 {x(290)} 736 C{x(180)} 720 {x(190)} 830 {x(110)} 810 C{x(80)} 850 {x(40)} 850 {X} 850 V954 C{x(200)} 950 {x(330)} 820 {x(350)} 640Z',Y2,11)
        for cx,cy,rr in((262,800,36),(128,876,32)):b+=C(x(cx),cy,rr,'#c8242c',8)+C(x(cx),cy,rr*.45,Y2,6)
    b+=C(X,Y+20,186,Y2,13)+C(X,Y+20,152,'#7a4a1c',9)
    # the green horse
    b+=P('M352 560 C356 520 384 500 412 496 L420 478 L434 498 C456 512 462 552 466 588 C500 598 536 594 552 612 C574 620 578 664 566 690 L552 664 L546 742 H520 L514 682 C490 690 466 688 450 680 L446 742 H418 L414 660 C404 630 408 596 404 574 L372 584Z','#22b573',12)+C(402,530,8,K,0)+P('M440 508 C462 536 470 566 474 588','none',7)
    return b+tx('42.195',X,934,52,'#fff')
@O('guilin',900,1040)
def guilin(): # 2025: a golden wheel that turns, eight yellow scallops, brown rippled arcs, four red curved petals, the logo in the hub; white ribbon with teal hills on one edge
    import math
    X,Y=450,600;BR,BD,Y2,RD='#d98a3a','#8c4a22','#ffd02e','#e23a24'
    at=lambda a,q:(X+q*math.cos(math.radians(a)),Y+q*math.sin(math.radians(a)))
    b=P('M340 16 H560 V240 H340Z','#ffffff',14)+P('M347 23 H392 C420 52 380 70 404 92 C430 112 384 130 410 152 C432 172 396 190 420 214 V233 H347Z','#1e9aa6',0)+P('M347 23 H366 C380 60 356 90 372 130 C384 170 360 200 368 233 H347Z','#bfe6a0',0)+C(478,86,24,'#e23a24',0)+P('M440 140 Q470 104 490 128 Q510 104 536 136','none',9)
    b+=C(X,Y,404,BR,17)+C(X,Y,366,Y2,11)
    q=[]
    for i in range(8): # scalloped window
        x,y=at(i*45-90,212);q.append(C(round(x),round(y),118,K,0))
    b+=''.join(q)+''.join(C(round(at(i*45-90,212)[0]),round(at(i*45-90,212)[1]),106,BD,0) for i in range(8))+C(X,Y,214,BD,0)
    for i in range(8): # rippled arcs
        a=i*45-70;p0,p1,p2,p3=at(a,96),at(a+28,170),at(a+20,236),at(a-10,284);s=f'M{p0[0]:.0f} {p0[1]:.0f} C{p1[0]:.0f} {p1[1]:.0f} {p2[0]:.0f} {p2[1]:.0f} {p3[0]:.0f} {p3[1]:.0f}'
        for c,w in((K,46),(BR,30),(BD,5)):b+=f'<path d="{s}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
    for i in range(4): # red petals
        a=i*90-100;p0,p1,p2,p3,p4=at(a+14,100),at(a+28,190),at(a+2,316),at(a-10,210),at(a-16,104)
        b+=P(f'M{p0[0]:.0f} {p0[1]:.0f} Q{p1[0]:.0f} {p1[1]:.0f} {p2[0]:.0f} {p2[1]:.0f} Q{p3[0]:.0f} {p3[1]:.0f} {p4[0]:.0f} {p4[1]:.0f}Z',RD,11)
    b+=C(X,Y,116,Y2,13)+C(X,Y,88,'#fff6dc',8)
    b+=''.join(f'<path d="M400 {y} C424 {y-26} 450 {y-22} 462 {y-8} C474 {y+4} 490 {y-2} 502 {y-16}" fill="none" stroke="{c}" stroke-width="15" stroke-linecap="round"/>' for y,c in((578,'#1f63c8'),(604,'#2fa866'),(630,'#f5a623'),(656,RD)))
    return b
@O('hongkong',900,1040)
def hongkong(): # 2025: a golden zebra galloping through the open middle, a blue ring crowded with Hong Kong things: towers, the Big Buddha, a museum dome, bauhinia, ferry, taxi, double-decker, double happiness; black ribbon
    import math
    X,Y=450,600;at=lambda a,q:(X+q*math.sin(math.radians(a)),Y-q*math.cos(math.radians(a)))
    b=P('M340 16 H560 V206 H340Z','#23242e',14)+P('M330 190 H570 V250 H540 V218 H360 V250 H330Z','#2f8fd0',11)
    b+=C(X,Y,386,'#f4b92c',15)+C(X,Y,366,'#1f86cf',8)
    for q,w in((352,9),(300,9),(252,8)):b+=f'<circle cx="{X}" cy="{Y}" r="{q}" fill="none" stroke="#7fd0f4" stroke-width="{w}" stroke-dasharray="120 70"/>'
    def put(a,s):x,y=at(a,312);return f'<g transform="translate({x:.0f} {y:.0f}) scale(1.24)">{s}</g>'
    G,Oe,Yl,Rd,Pu,Pk='#3fb35c','#f47a2a','#ffcf3a','#e02f3a','#8a4fc4','#f46a9c'
    b+=put(-50,P('M-62 70 V-58 H-18 V-84 H14 V-40 H58 V70Z',G,11)+P('M-40 -30 V40 M-4 -52 V40 M34 -12 V40','none',8))
    b+=put(-16,P('M-64 62 C-60 20 -34 14 -30 -6 C-40 -40 -22 -66 0 -66 C22 -66 40 -40 30 -6 C34 14 60 20 64 62Z',Oe,11)+P('M-26 26 Q0 44 26 26','none',8))
    b+=put(18,P('M-70 48 V10 C-60 -50 60 -50 70 10 V48Z',Yl,11)+P('M-44 48 V14 M0 48 V6 M44 48 V14 M0 -38 V-62','none',8))
    b+=put(52,''.join(f'<g transform="rotate({v*72})">'+P('M0 0 C-34 -22 -28 -66 0 -72 C28 -66 34 -22 0 0Z',Pk,10)+'</g>' for v in range(5))+C(0,0,13,Yl,6))
    b+=put(90,P('M-70 6 H70 L48 50 H-50Z',Pu,11)+P('M-40 6 V-26 H40 V6Z','#ffffff',10)+P('M-6 -26 V-58 H22 V-26Z',Rd,10))
    b+=put(128,P('M-76 38 V4 L-44 -4 L-26 -38 H30 L48 -4 L76 6 V38Z',Rd,11)+P('M-26 -4 L-16 -24 H20 L30 -4Z','#dff3ff',7)+C(-42,40,17,'#ffffff',9)+C(44,40,17,'#ffffff',9))
    b+=put(166,P('M-64 46 C-70 0 -40 -20 -10 -14 C6 -60 60 -62 66 -22 L26 -16 C40 20 30 46 10 46Z',G,11)+C(36,-36,6,K,0))
    b+=put(204,C(0,0,62,Rd,11)+'<text x="0" y="31" text-anchor="middle" font-size="86" font-weight="900" font-family="Microsoft YaHei,SimHei,sans-serif" fill="#ffe08a">囍</text>')
    b+=put(240,P('M-72 52 V-54 H66 V52Z',Pu,11)+P('M-56 -38 H50 V-14 H-56Z M-56 4 H20 V26 H-56Z','#fff2c4',7)+C(-40,54,16,'#ffffff',9)+C(36,54,16,'#ffffff',9))
    b+=put(275,P('M-54 -34 C-50 -66 50 -66 54 -34 C54 0 20 10 12 12 V40 H36 V58 H-36 V40 H-12 V12 C-20 10 -54 0 -54 -34Z',Pk,11)+P('M-26 -30 H26','none',8))
    b+=C(X,Y,226,'#f4b92c',14)+C(X,Y,198,'#eaf6fc',10)
    z,st='#f2a91e',9;b+='<g transform="translate(-9 30) scale(.96 .95) translate(28 0)">' # zebra
    b+=P('M330 560 C296 548 284 572 262 586','none',20)+P('M330 560 C296 548 284 572 262 586','none',0)
    b+=P('M352 636 L300 690 L262 690 L262 714 H312 L372 668Z M380 646 L352 716 L322 742 L338 758 L378 730 L414 660Z M536 636 L600 648 L628 690 L648 680 L620 626 L556 604Z M516 648 L566 690 L562 734 L586 734 L594 678 L548 630Z',z,12)
    b+=P('M322 574 C336 536 400 540 448 548 C484 552 506 530 522 490 L516 458 L542 474 C580 482 606 512 618 540 L600 560 L560 548 C566 592 556 640 520 656 C470 668 430 642 388 660 C344 660 308 622 322 574Z',z,13)
    b+=P('M506 540 C500 500 510 474 524 462 L508 448 C482 470 472 510 474 548Z',K,0)+C(566,508,6,K,0)
    b+=P('M352 556 Q340 594 356 640 M384 550 Q372 596 390 648 M416 552 Q408 596 424 642 M450 556 Q444 598 458 646 M484 556 Q482 602 494 650 M516 540 Q522 590 528 640 M524 512 L552 536','none',st)+'</g>'
    return b
@O('guangan',1000,980)
def guangan(): # 2017: two pieces on yellow ribbons, a white enamel cat handed out before the race and a gold plate for the finish, each with the running red character
    b=P('M196 14 H330 V250 H196Z','#f7c52e',14)+P('M640 14 H790 V250 H640Z','#f7c52e',14)+P('M180 236 H348 V288 H180Z','#c98a4c',12)+P('M622 232 H806 V284 H622Z','#b98a45',12)
    b+=P('M70 330 L104 292 L196 372 H340 L430 292 L464 330 L470 520 C520 640 470 800 400 838 C310 872 220 872 132 838 C62 800 10 640 62 520Z','#c98a4c',17)+P('M102 372 L190 416 H346 L432 372 L436 526 C478 640 436 766 380 798 C300 826 232 826 152 798 C96 766 54 640 98 526Z','#f7f9fb',9)
    b+=P('M524 300 L606 312 Q714 326 822 312 L904 300 L860 872 L790 862 Q714 850 638 862 L568 872Z','#b98a45',17)+P('M560 346 Q714 372 868 346 L832 826 Q714 806 596 826Z','#d9ae62',9)
    red=lambda x,y,z:f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{z}" font-weight="900" font-family="Microsoft YaHei,SimHei,sans-serif" fill="#dd2431" stroke="{K}" stroke-width="10" paint-order="stroke" transform="translate({x} {y}) skewX(-14) translate({-x} {-y})">红</text>'
    b+=red(266,656,236)+red(714,640,206)
    return b+P('M150 716 H382 M178 752 H354','none',9).replace('#17202C','#c98a4c')+P('M626 700 H802 M638 738 H790 M650 776 H778','none',9).replace('#17202C','#8a6128')
@O('yichang',920,1060)
def yichang(): # 2017 half marathon: a silver ring of old bronze patterns, blue water inside with two sturgeons chasing round a silver sun; the top bar is a river bridge
    X,Y=460,640;b=P('M300 14 H620 V150 H300Z','#d9323c',14)+P('M392 14 H528 V150 H392Z','#2d9a62',0)+P('M210 120 H710 V166 H210Z','#b9c1ca',13)+P('M262 166 H304 V330 H262Z M616 166 H658 V330 H616Z M210 210 H710 V240 H210Z','#dfe4ea',11)+''.join(P(f'M{x} 166 L460 250','none',7) for x in(340,400,520,580))
    b+=C(X,Y,386,'#b9c1ca',17)+C(X,Y,352,'#dfe4ea',8)
    for i in range(24):b+=G(f'translate({X} {Y}) rotate({15*i})',P('M-32 -338 H32 V-292 H-14 V-314 H10','none',8))
    b+=C(X,Y,276,'#8d98a5',13)+C(X,Y,248,'#1f7fb0',10)
    b+=''.join(f'<path d="M{X-210} {Y+v} q35 -26 70 0 t70 0 t70 0 t70 0 t70 0 t70 0" fill="none" stroke="#69b9dc" stroke-width="8"/>' for v in(-70,0,70))+C(X,Y,248,'none',10)
    fish=P('M-206 34 C-214 -76 -124 -190 22 -206 C92 -212 150 -188 196 -146 L170 -132 C150 -112 118 -98 84 -100 C-10 -108 -84 -56 -106 30 L-76 92 L-136 66 L-186 112Z','#e9edf2',13)+P('M-70 -176 L-92 -226 L-20 -204Z M20 -104 L40 -58 L78 -98Z','#c4ccd5',10)+P('M-176 20 C-170 -74 -96 -152 16 -168','none',8)+C(138,-158,9,K,0)+P('M-142 -70 L-112 -52 M-96 -124 L-74 -98 M-36 -154 L-26 -124','none',8)
    b+=G(f'translate({X} {Y})',fish)+G(f'translate({X} {Y}) rotate(180)',fish)
    return b+C(X,Y,72,'#dfe4ea',12)+P(f'M{X-44} {Y+34} C{X-10} {Y+10} {X+4} {Y-20} {X+6} {Y-46} L{X+30} {Y-34} C{X+30} {Y-4} {X+16} {Y+18} {X-4} {Y+34}Z','#1f7fb0',7)+P(f'M{X+2} {Y+42} L{X+48} {Y+22}','none',10)
@O('changsha',900,1040)
def changsha(): # 2017: antique gold, sun rays, the great stone head of Orange Isle on its hill, four red characters; red ribbon with white lines
    X,Y=450,640;b=P('M330 14 H570 V270 H330Z','#d8303a',14)+P('M362 14 H384 V262 H362Z M516 14 H538 V262 H516Z','#ffffff',0)+P('M352 236 H548 V288 H352Z','#a8843a',13)
    b+=C(X,Y,372,'#a8843a',17)+C(X,Y,338,'#d8b45c',9)+C(X,Y,292,'#c79f48',10)
    b+=''.join(G(f'translate({X} {Y+60}) rotate({a})',P('M-9 -120 L-26 -336 H26 L9 -120Z','#e9cd84',0)) for a in range(-100,101,20))+f'<circle cx="{X}" cy="{Y}" r="314" fill="none" stroke="#d8b45c" stroke-width="42"/>'+C(X,Y,292,'none',10)+C(X,Y,338,'none',9)
    b+=P('M176 744 C240 690 300 712 350 690 C410 672 500 676 556 694 C620 690 670 716 724 744 C690 860 560 926 450 926 C340 926 210 860 176 744Z','#8d6c2c',11)+P('M212 806 C300 770 380 800 450 782 C530 766 610 800 690 802','none',9)
    b+=P('M318 728 C330 690 372 676 388 640 C360 612 340 560 356 470 H552 C556 580 540 616 512 642 C528 678 572 690 590 728 C520 746 390 746 318 728Z','#f0d896',13)
    b+=P('M350 590 C300 560 296 486 334 448 C350 396 410 372 458 388 C520 372 572 410 578 462 C608 500 592 560 552 588 C558 552 548 528 528 508 C492 520 446 510 424 484 C408 512 378 522 362 548 C356 562 352 576 350 590Z','#a8843a',12)
    b+=P('M384 560 Q404 546 426 556 M476 556 Q498 546 518 560','none',9)+C(408,578,7,K,0)+C(496,578,7,K,0)+P('M452 566 V600 Q442 608 434 604 M428 626 Q452 636 476 626','none',8)+P('M388 692 L450 730 L512 692','none',9)
    for x,y,c in((626,470,'继'),(640,548,'往'),(636,626,'开'),(606,700,'来')):b+=f'<text x="{x}" y="{y+24}" text-anchor="middle" font-size="74" font-weight="900" font-family="KaiTi,STKaiti,serif" fill="#d8242f" stroke="#fff3cf" stroke-width="7" paint-order="stroke">{c}</text>'
    return b+star(176,640,26,'#d8242f') if False else b+''.join(G(f'translate({x} {Y})',P(pts([((24 if i%2==0 else 10)*math.sin(math.pi*i/5),-(24 if i%2==0 else 10)*math.cos(math.pi*i/5)) for i in range(10)]),'#d8242f',6)) for x in(136,764))
@O('yuanan',900,1040)
def yuanan(): # 2017, the author's first medal: antique gold, Leizu holds up a long silk, blossoms behind her, mulberry leaves and a rapeseed sprig below; orange ribbon with yellow edges
    X,Y=450,640;b=P('M300 14 H600 V150 H300Z','#f0652b',14)+P('M300 14 H334 V150 H300Z M566 14 H600 V150 H566Z','#ffd84a',0)+P('M300 14 H600 V150 H300Z','none',14)
    b+=P('M236 138 H664 V212 H640 C640 246 600 236 590 270 H310 C300 236 260 246 260 212 H236Z','#c79a3e',15)+B(286,158,328,34,'#f0652b',8,11)
    b+=C(X,Y,386,'#b98a34',17)+C(X,Y,352,'#e6bd62',9)
    for r in range(8): # blossoms, only over the upper half
        for c in range(13):
            x=X-336+c*56+(28 if r%2 else 0);y=Y-322+r*48
            if math.hypot(x-X,y-Y)<324:b+=G(f'translate({x} {y})',''.join(C(13*math.sin(math.radians(a)),-13*math.cos(math.radians(a)),12,'#f4d58a',5) for a in range(0,360,72))+C(0,0,6,'#a8762a',0))
    b+=P(f'M{X-338} {Y+46} C{X-200} {Y+20} {X+200} {Y+20} {X+338} {Y+46} C{X+316} {Y+230} {X+170} {Y+346} {X} {Y+346} C{X-170} {Y+346} {X-316} {Y+230} {X-338} {Y+46}Z','#d9ab4c',9)
    # Leizu
    b+=P(f'M{X-74} {Y-160} C{X-100} {Y-262} {X-50} {Y-312} {X} {Y-312} C{X+50} {Y-312} {X+100} {Y-262} {X+74} {Y-160} C{X+70} {Y-120} {X-70} {Y-120} {X-74} {Y-160}Z','#8a5a1e',12)+C(X,Y-318,34,'#8a5a1e',11)+P(f'M{X-52} {Y-302} H{X+52} L{X+40} {Y-282} H{X-40}Z','#ffd84a',8)
    b+=P(f'M{X-120} {Y+30} C{X-130} {Y-90} {X-70} {Y-118} {X-26} {Y-128} H{X+26} C{X+70} {Y-118} {X+130} {Y-90} {X+120} {Y+30}Z','#f0652b',13)+P(f'M{X-30} {Y-128} L{X} {Y-76} L{X+30} {Y-128}Z','#ffe9bd',8)
    b+=P(f'M{X-54} {Y-220} C{X-54} {Y-270} {X-20} {Y-282} {X} {Y-282} C{X+20} {Y-282} {X+54} {Y-270} {X+54} {Y-220} C{X+54} {Y-160} {X+26} {Y-134} {X} {Y-134} C{X-26} {Y-134} {X-54} {Y-160} {X-54} {Y-220}Z','#ffe9bd',12)
    b+=P(f'M{X-32} {Y-214} Q{X-20} {Y-206} {X-10} {Y-214} M{X+10} {Y-214} Q{X+20} {Y-206} {X+32} {Y-214}','none',8)+P(f'M{X-16} {Y-170} Q{X} {Y-156} {X+16} {Y-170}','none',8)
    # the silk, held high at both ends
    b+=P(f'M{X-258} {Y-122} C{X-300} {Y-60} {X-286} {Y+20} {X-310} {Y+80} L{X-236} {Y+70} C{X-226} {Y+10} {X-226} {Y-50} {X-214} {Y-96}Z M{X+258} {Y-122} C{X+300} {Y-60} {X+286} {Y+20} {X+310} {Y+80} L{X+236} {Y+70} C{X+226} {Y+10} {X+226} {Y-50} {X+214} {Y-96}Z','#fff4d6',13)
    b+=P(f'M{X-262} {Y-130} C{X-190} {Y-30} {X-90} {Y-6} {X} {Y-6} C{X+90} {Y-6} {X+190} {Y-30} {X+262} {Y-130} C{X+250} {Y+20} {X+120} {Y+98} {X} {Y+98} C{X-120} {Y+98} {X-250} {Y+20} {X-262} {Y-130}Z','#fff4d6',14)+P(f'M{X-214} {Y-56} C{X-130} {Y+34} {X-60} {Y+44} {X} {Y+44} C{X+60} {Y+44} {X+130} {Y+34} {X+214} {Y-56}','none',8)+C(X-250,Y-128,24,'#ffe9bd',11)+C(X+250,Y-128,24,'#ffe9bd',11)
    leaf=lambda x,y,a,s,c='#4f9a4a':G(f'translate({x} {y}) rotate({a}) scale({s})',P('M0 0 C-60 24 -66 92 -36 128 L-22 124 L-16 150 L0 178 L16 150 L22 124 L36 128 C66 92 60 24 0 0Z',c,12)+P('M0 14 V150 M0 56 L-30 74 M0 56 L30 74 M0 96 L-26 112 M0 96 L26 112','none',7))
    for q in((X-40,Y+104,14,.72),(X+56,Y+98,-8,.86),(X+262,Y+60,-22,.86,'#3f8a46'),(X+158,Y+92,-4,1.06)):b+=leaf(*q)
    # rapeseed sprig
    b+=P(f'M{X-250} {Y+236} C{X-226} {Y+180} {X-232} {Y+130} {X-236} {Y+84}','none',15).replace('#17202C','#3f7d3a')
    for x,y in((X-276,Y+120),(X-204,Y+112),(X-262,Y+186),(X-186,Y+174),(X-234,Y+86)):b+=G(f'translate({x} {y})',''.join(C(20*math.sin(math.radians(a)),-20*math.cos(math.radians(a)),18,'#ffd21f',9) for a in(45,135,225,315))+C(0,0,8,'#a8762a',0))
    return b+tx('2017',X-36,Y+306,74,190,16,'#5f9a3a') if False else b+f'<text x="{X-20}" y="{Y+312}" text-anchor="middle" font-size="70" font-weight="900" font-family="Microsoft YaHei,SimHei,sans-serif" fill="#8a4a12" stroke="#fff0c4" stroke-width="9" paint-order="stroke">2017 远安</text>'
@O('wuhan17',900,1040)
def wuhan17(): # 2017: dark silver, blue and yellow swirl like the two rivers, the Yangtze bridge with its bridgehead towers, two plum blossoms; yellow ribbon
    X,Y=450,630;K_='#17202C';sv,hi,lo='#aeb6c2','#dfe4ea','#7d8796'
    b=P('M300 14 H600 V160 H300Z','#ffd21f',14)+P('M300 14 H330 V160 H300Z M570 14 H600 V160 H570Z','#1f5fd0',0)+P('M300 14 H600 V160 H300Z','none',14)
    for s in(-1,1): # the two steel towers that hold the ribbon bar
        q=lambda x,y:f'{X+s*x} {y}';b+=P(f'M{q(226,136)} L{q(176,136)} L{q(206,340)} L{q(290,360)}Z',sv,14)+P(f'M{q(190,170)} L{q(258,250)} L{q(200,262)} L{q(276,330)}','none',9)
    b+=B(262,150,376,52,'#ffd21f',26,13)
    b+=C(X,Y,372,sv,17)+C(X,Y,336,'#1f5fd0',10)
    for a,c in((0,'#ffd21f'),(70,'#ffffff'),(122,'#ffd21f'),(190,'#ffffff'),(244,'#ffd21f'),(310,'#ffffff')):
        b+=G(f'translate({X} {Y}) rotate({a})',P('M0 -150 C120 -166 250 -110 318 -70 C330 -40 332 -20 330 6 C270 -60 150 -100 60 -120Z',c,8))
    b+=C(X,Y-34,176,sv,13)+C(X,Y-34,150,hi,7)
    tt=lambda s,y,z:f'<text x="{X}" y="{y}" text-anchor="middle" font-size="{z}" font-weight="900" font-family="Microsoft YaHei,SimHei,sans-serif" fill="{K_}">{s}</text>'
    b+=tt('2017',Y-92,60)+tt('武汉',Y-14,84)+tt('马拉松',Y+52,56)
    # the bridge
    b+=P(f'M{X-366} {Y+196} H{X+366} V{Y+250} H{X-366}Z',sv,13)+P(f'M{X-366} {Y+122} H{X+366} V{Y+150} H{X-366}Z',hi,11)
    for i in range(9):x=X-350+i*78;b+=P(f'M{x} {Y+196} L{x+39} {Y+150} L{x+78} {Y+196}','none',10)
    for x,z in((X-236,1),(X+262,.78)):
        q=lambda u,v:f'{x+u*z} {Y+250+v*z}'
        b+=P(f'M{q(-44,0)} V{Y+250-196*z} H{x+44*z} V{Y+250}Z',hi,12)+P(f'M{q(-66,-196)} L{q(-36,-236)} H{x+36*z} L{q(66,-196)}Z',lo,11)+P(f'M{q(-28,-236)} L{q(0,-282)} L{q(28,-236)}Z',sv,11)+P(f'M{q(-14,-160)} V{Y+250-40*z} M{q(14,-160)} V{Y+250-40*z}','none',9)
    b+=P(f'M{X-330} {Y+250} H{X+330} L{X+300} {Y+328} H{X-300}Z',hi,14)+f'<text x="{X}" y="{Y+307}" text-anchor="middle" font-size="46" font-weight="900" font-family="Microsoft YaHei,SimHei,sans-serif" fill="{K_}">长江大桥六十周年</text>'
    for x,y,z in((X+206,Y-238,1),(X+286,Y-176,.74)): # plum blossoms
        b+=G(f'translate({x} {y}) scale({z})',''.join(C(36*math.sin(math.radians(a)),-36*math.cos(math.radians(a)),30,'#ffffff',12) for a in range(0,360,72))+C(0,0,36,'#ffffff',0)+''.join(P(f'M0 0 L{26*math.sin(math.radians(a)):.1f} {-26*math.cos(math.radians(a)):.1f}','none',6) for a in range(36,396,72))+C(0,0,10,'#ffd21f',7))
    return b
@O('changzhi17',900,1060)
def changzhi17(): # 2017: antique bronze with a flat foot, the centre cut in zigzag cliffs, five stars, a loaded cart pulled uphill by two horses; white, purple and green ribbon
    X,Y=450,600;K_='#17202C';br,hi,lo='#b98d52','#dcb983','#8a6232'
    b=P('M300 14 H600 V190 H300Z','#f6f3fb',14)+P('M300 60 C380 20 420 120 500 80 C550 56 580 70 600 90 V150 H300Z','#b9a2dc',0)+P('M300 120 H600 V190 H300Z','#2f9a4e',0)+P('M300 14 H600 V190 H300Z','none',14)+P('M318 138 H582','none',5)
    b+=P('M256 176 H644 L676 330 H224Z',br,17)+B(292,196,316,40,'#2f9a4e',18,12)
    b+=P(f'M{X-262} {Y+340} A428 428 0 1 1 {X+262} {Y+340}Z',br,18)+P(f'M{X-236} {Y+316} A394 394 0 1 1 {X+236} {Y+316}Z','none',7)
    b+=P(f'M{X-214} {Y+250} A332 332 0 1 1 {X+214} {Y+250}Z','#2d4a38',14)
    b+=P(f'M{X-60} {Y-332} L{X+60} {Y-332} L{X+96} {Y-196} L{X+150} {Y-226} L{X+150} {Y-110} L{X+212} {Y-136} L{X+206} {Y-16} L{X+270} {Y-36} L{X+262} {Y+90} H{X-262} L{X-270} {Y-36} L{X-206} {Y-16} L{X-212} {Y-136} L{X-150} {Y-110} L{X-150} {Y-226} L{X-96} {Y-196}Z',hi,13)
    b+=f'<text x="{X}" y="{Y-206}" text-anchor="middle" font-size="62" font-weight="900" font-family="Microsoft YaHei,SimHei,sans-serif" fill="{K_}">2017</text>'+f'<text x="{X}" y="{Y-76}" text-anchor="middle" font-size="128" font-weight="900" font-family="Microsoft YaHei,SimHei,sans-serif" fill="#8a3a1c" stroke="#fff0cf" stroke-width="12" paint-order="stroke">长治</text>'
    b+=''.join(P(pts([(x+(r_ if i%2==0 else r_*.42)*math.sin(math.pi*i/5),Y+6-j*3-(r_ if i%2==0 else r_*.42)*math.cos(math.pi*i/5)) for i in range(10)]),'#ffd66b',7) for j,(x,r_) in enumerate(((X-122,34),(X-56,31),(X+6,28),(X+62,25),(X+111,22))))
    # the slope, the cart and its load, two horses
    b+=P(f'M{X-340} {Y+262} L{X+348} {Y+170} L{X+262} {Y+340} H{X-262}Z',lo,13)
    b+=G(f'translate({X-150} {Y+150}) rotate(-7.6)',P('M-128 20 C-150 -50 -96 -104 -10 -102 C76 -104 122 -50 104 20Z','#ecc98e',13)+P('M-66 -92 C-84 -40 -84 -10 -76 18 M0 -102 V18 M62 -88 C78 -40 78 -10 70 18 M-130 -22 H108','none',8)+B(-140,16,268,26,br,6,12)+C(-30,62,54,hi,13)+C(-30,62,13,K_,0)+P('M-30 12 V112 M-80 62 H20 M-66 26 L6 98 M6 26 L-66 98','none',8))
    horse=lambda x,y,z,c:G(f'translate({x} {y}) rotate(-9) scale({z})',P('M-82 -34 C-112 -30 -116 8 -106 34','none',18)+P('M-58 10 L-74 52 L-60 88 M-36 14 L-30 56 L-46 88 M44 12 L74 40 L62 76 M30 14 L26 54 L38 88','none',25)+P('M-58 10 L-74 52 L-60 88 M-36 14 L-30 56 L-46 88 M44 12 L74 40 L62 76 M30 14 L26 54 L38 88','none',11).replace(K,c)+P('M-84 -12 C-84 -44 -50 -48 -10 -40 C20 -36 36 -46 52 -74 C62 -94 76 -104 88 -116 L94 -98 C116 -88 132 -70 138 -56 C132 -42 116 -44 100 -52 C94 -40 90 -14 74 12 C60 30 -56 34 -74 16 C-82 8 -84 0 -84 -12Z',c,12)+P('M52 -74 C40 -66 34 -54 22 -42','none',15)+C(102,-78,6,K_,0))
    b+=P(f'M{X-28} {Y+150} L{X+210} {Y+108}','none',10)+horse(X+214,Y+92,1,lo)+horse(X+118,Y+112,1.06,'#e2bd80')
    return b+f'<text x="{X}" y="{Y+318}" text-anchor="middle" font-size="58" font-weight="900" font-family="Impact" letter-spacing="3" fill="#fff0cf" stroke="{K_}" stroke-width="9" paint-order="stroke">42.195 KM</text>'
@O('ordos17',900,1060)
def ordos17(): # 2017: a pewter plate on a gold-cornered diamond, upright grooves, a Mongol rider on a high-stepping horse, four-pointed gold stars and the trident of the Khan; dark ribbon with gold lines
    X,Y=450,640;K_='#17202C';sv,hi,lo,gd,dk='#aab2bc','#e6ebf0','#5b636f','#ffc83a','#3a424e'
    b=P('M352 14 H548 V176 H352Z',dk,14)+L('M384 20 V170 M516 20 V170',7,gd)+P(pts([(X+(30 if i%2==0 else 9)*math.sin(math.pi*i/4),92-(30 if i%2==0 else 9)*math.cos(math.pi*i/4)) for i in range(8)]),gd,7)
    b+=B(330,170,240,38,sv,13,6)+C(X,234,24,'none',13)
    b+=P(f'M{X} {Y-396} L{X+400} {Y} L{X} {Y+396} L{X-400} {Y}Z',sv,18)+P(f'M{X} {Y-350} L{X+354} {Y} L{X} {Y+350} L{X-354} {Y}Z',lo,9)
    for f in(1,-1):b+=G(f'translate({X+f*316} {Y}) scale({f} 1)',P('M22 0 C0 -44 -40 -60 -70 -58 C-40 -36 -56 -14 -30 0 C-56 14 -40 36 -70 58 C-40 60 0 44 22 0Z',gd,9))
    b+=B(X-252,Y-306,504,612,hi,18,8)+B(X-222,Y-276,444,552,lo,10,2)+''.join(L(f'M{x} {Y-262} V{Y+262}',7,'#454d59') for x in range(X-200,X+210,25))
    st=lambda x,y,r:P(pts([(x+(r if i%2==0 else r*.3)*math.sin(math.pi*i/4),y-(r if i%2==0 else r*.3)*math.cos(math.pi*i/4)) for i in range(8)]),gd,7)
    b+=st(X-164,Y-166,36)+st(X-106,Y-216,26)+st(X-176,Y-236,16)
    b+=f'<text x="{X+52}" y="{Y-148}" text-anchor="middle" font-size="104" font-weight="900" font-family="Microsoft YaHei,SimHei,sans-serif" fill="#fff" stroke="{K_}" stroke-width="13" paint-order="stroke" textLength="290" lengthAdjust="spacingAndGlyphs">鄂尔多斯</text>'
    h=P('M116 -30 C176 -56 206 -6 188 66 C178 30 150 20 118 22Z',lo,12)
    far=P('M-84 24 L-132 60 L-112 108 M92 24 L142 62 L128 122','none',38)+L('M-84 24 L-132 60 L-112 108 M92 24 L142 62 L128 122',20,lo)
    near=P('M-62 30 L-58 88 L-74 142 M70 30 L62 84 L90 140','none',40)+L('M-62 30 L-58 88 L-74 142 M70 30 L62 84 L90 140',22,hi)
    body=P('M-118 6 C-132 -44 -128 -110 -98 -146 C-92 -160 -98 -172 -94 -186 C-82 -184 -74 -174 -70 -164 C-30 -140 -28 -84 -14 -56 C30 -48 78 -62 116 -38 C142 -14 128 36 96 46 C40 58 -40 58 -84 44 C-104 38 -114 24 -118 6Z',hi,14)+P('M-94 -150 C-116 -146 -140 -118 -152 -96 C-158 -82 -142 -72 -130 -80 L-104 -98',hi,13)+C(-112,-122,5,K_,0)+P('M-72 -162 C-36 -132 -36 -84 -20 -58','none',17)
    man=P('M14 -62 C4 -112 18 -140 44 -142 C72 -140 82 -108 72 -52Z',sv,13)+P('M26 -112 L-28 -94','none',28)+L('M26 -112 L-28 -94',12,sv)+C(42,-166,27,'#ffe0bd',12)+P('M12 -176 C18 -206 66 -206 72 -176Z',gd,11)+P('M42 -200 V-216','none',11)+P('M34 -58 L22 0 L-4 10','none',34)+L('M34 -58 L22 0 L-4 10',17,lo)
    b+=G(f'translate({X-2} {Y+58}) scale(1.04)',h+far+body+P('M-6 -52 H92 L84 -8 H6Z',gd,11)+near+man)
    return b+f'<text x="{X}" y="{Y+264}" text-anchor="middle" font-size="54" font-weight="900" font-family="Impact" letter-spacing="3" fill="#ffc83a" stroke="{K_}" stroke-width="12" paint-order="stroke">42.195 KM</text>'
@O('hefei17',900,1060)
def hefei17(): # 2017: a pewter bunch of grapes from Dawei, three cloud arches open over an old gate, two towers and two windmills, a curved name plate, the green, blue and yellow 60; bright green ribbon with blue edges
    K_='#17202C';sv,hi,lo,dk='#a9b1b8','#e4e9ee','#626b75','#39424d';gr,bl,yl='#62c41e','#1f4fb4','#ffcf2e';X=450
    top=[(306,330,118),(450,266,128),(594,330,118),(196,470,104),(704,470,104)];low=[(292,752,128),(608,752,128),(450,770,150),(366,884,112),(534,884,112),(450,982,66)]
    b=P('M338 14 H562 V120 H338Z',gr,14)+L('M360 20 V116 M540 20 V116',16,bl)+P('M286 104 H614 L640 250 H260Z',sv,16)+P('M330 124 H570 V150 H330Z',dk,8)
    b+=''.join(C(x,y,r,sv,34) for x,y,r in top+low)+''.join(C(x,y,r,sv,0) for x,y,r in top+low)
    b+=''.join(C(x,y,r-34,'#d6ecf6',22) for x,y,r in top)+''.join(C(x,y,r-34,'#d6ecf6',0) for x,y,r in top)+P('M240 560 H660 V420 H240Z','#d6ecf6',0)
    b+=''.join(C(x,y,r-24,lo,0) for x,y,r in low)+''.join(f'<path d="M{x-r*.62} {y-r*.3} A{r*.72} {r*.72} 0 0 1 {x-r*.1} {y-r*.7}" fill="none" stroke="{sv}" stroke-width="9" stroke-linecap="round"/>' for x,y,r in low[:1]+low[3:])
    for x,y,w,h_ in((318,338,84,240),(520,296,92,280)):b+=B(x,y,w,h_,hi,12,4)+''.join(B(x+14+i*(w-28)/3,y+20+j*34,(w-28)/3-6,22,dk,0,0) for i in range(3) for j in range(4))
    for x,s in((176,1),(724,1)):b+=P(f'M{x-22} 580 L{x-14} 470 H{x+14} L{x+22} 580Z',hi,11)+G(f'translate({x} 462) rotate(20)',''.join(G(f'rotate({a})',P('M-11 -6 L-13 -78 H13 L11 -6Z',sv,10)) for a in(0,90,180,270))+C(0,0,10,yl,8))
    roof=lambda x,y,w:P(f'M{x-w} {y} C{x-w*.7} {y-6} {x-w*.5} {y-26} {x-w*.42} {y-44} H{x+w*.42} C{x+w*.5} {y-26} {x+w*.7} {y-6} {x+w} {y}Z',dk,10)
    for x,w,h_ in((268,46,84),(632,46,84),(378,40,98),(522,40,98)):b+=B(x-w,580-h_,w*2,h_,hi,11)+B(x-16,580-h_+34,32,h_-34,sv,9)+roof(x,580-h_+6,w+22)
    b+=B(394,446,112,134,hi,12)+B(424,496,52,90,'#c8322e',10)+roof(450,458,98)
    b+=P('M40 566 C300 622 600 622 860 566 C880 562 886 570 886 586 V690 C886 706 880 712 862 716 C600 772 300 772 38 716 C20 712 14 706 14 690 V586 C14 570 20 562 40 566Z',hi,18)
    b+=f'<text x="{X}" y="708" text-anchor="middle" font-size="120" font-weight="900" font-family="Microsoft YaHei,SimHei,sans-serif" fill="#fff" stroke="{K_}" stroke-width="15" paint-order="stroke" textLength="620" lengthAdjust="spacingAndGlyphs">合肥半马</text>'
    arc=lambda d,c,w:L(d,w+15,K_)+L(d,w,c)
    b+=arc('M430 786 C330 800 300 900 366 940 C420 964 450 900 410 866 C388 852 360 866 352 890',gr,24)+arc('M500 800 C462 840 466 928 520 938 C574 940 594 850 556 806 C540 790 516 790 500 800',bl,24)+arc('M404 866 C440 876 438 920 408 946',yl,15)
    return b+f'<text x="{X}" y="1004" text-anchor="middle" font-size="58" font-weight="900" font-family="Impact" fill="#fff" stroke="{K_}" stroke-width="12" paint-order="stroke">21K</text>'
@O('harbin17',900,1060)
def harbin17(): # 2017: a gold crown with two open handles, a silver snowflake with a clear stone on top, the flood memorial tower on a red oval, a low colonnade and red waves below; red ribbon
    X=450;gd,hi,dk,rd,tl='#e9b53a','#ffdc74','#b07c14','#e0262c','#12706a'
    b=P('M356 14 H544 V236 H356Z',rd,14)+L('M356 40 H544',8,'#fff')
    for q in(-1,1):
        x=lambda v:X+q*v
        b+=P(f'M{x(190)} 452 C{x(270)} 388 {x(392)} 420 {x(396)} 560 C{x(398)} 690 {x(330)} 760 {x(262)} 812 L{x(224)} 760 C{x(290)} 706 {x(334)} 650 {x(332)} 566 C{x(330)} 484 {x(262)} 470 {x(206)} 514Z',gd,15)
    b+=f'<ellipse cx="{X}" cy="584" rx="214" ry="262" fill="{gd}" stroke="{K}" stroke-width="17"/><ellipse cx="{X}" cy="584" rx="166" ry="214" fill="{rd}" stroke="{K}" stroke-width="11"/>'
    b+=P('M414 800 L422 566 H478 L486 800Z',hi,10)+L('M440 580 L436 790 M460 580 L464 790',6,dk)+B(412,548,76,26,tl,9,3)+P('M428 546 C420 520 424 500 414 476 L434 496 C436 464 444 444 452 420 C458 446 468 466 468 496 L486 474 C476 500 482 522 474 546Z',hi,9)
    b+=P('M168 806 C250 752 330 768 372 790 H528 C570 768 650 752 732 806 L744 968 C590 1010 310 1010 156 968Z',gd,16)+B(390,776,120,40,tl,10,3)
    b+=''.join(B(x,822,26,70,rd,7,0) for x in(196,240,284,328,372,502,546,590,634,678))
    b+=f'<text x="{X}" y="890" text-anchor="middle" font-size="64" font-weight="900" font-family="Impact" fill="#fff" stroke="{K}" stroke-width="12" paint-order="stroke">2017</text>'
    b+=''.join(f'<path d="M{x-44} 966 A44 44 0 0 1 {x+44} 966Z" fill="{rd}" stroke="{K}" stroke-width="10"/><path d="M{x-20} 966 A20 20 0 0 1 {x+20} 966" fill="none" stroke="{hi}" stroke-width="8"/>' for x in(210,290,370,450,530,610,690))
    f=''.join(f'<g transform="rotate({i*60} {X} 268)"><path d="M{X} 268 V134 M{X} 196 L{X-36} 160 M{X} 196 L{X+36} 160" fill="none" stroke="{K}" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/></g>' for i in range(6))
    return b+f+f.replace(K,hi).replace('width="42"','width="27"')+f.replace(K,'#f2f7fb').replace('width="42"','width="13"')+C(X,268,32,hi,9)+C(X,268,18,'#bfe6fa',6)
@O('xiamen',900,1060)
def xiamen(): # 2018: all gold, rings like a running track, the swallow-tail roof of the university on top, Koxinga's statue, the twin sail towers and a pier around a plain disc with the runner sign; sea-blue ribbon
    X,Y=450,640;gd,hi,dk='#e9b32e','#ffdb6a','#a8740e'
    b=P('M322 14 H578 V214 H322Z','#3a9fd0',14)+P('M322 14 H470 L400 84 L322 40Z','#f29a2c',8)+P('M578 60 L470 14 H578Z','#e23a3c',8)+L('M322 40 L400 84 L470 14',8,'#fff')
    b+=P('M246 196 C330 214 570 214 654 196 C646 232 622 254 590 260 L612 300 H288 L310 260 C278 254 254 232 246 196Z',gd,15)
    b+=P('M288 292 C240 300 200 322 142 372 L196 480 H704 L758 372 C700 322 660 300 612 292Z',gd,16)+L('M206 372 L262 336 H300 M694 372 L638 336 H600',9,dk)
    b+=P('M262 756 L96 902 L120 964 L300 812Z',hi,14)+P('M330 806 L196 968 L226 1028 L384 850Z',hi,14)+L('M272 790 L122 928 M352 836 L222 994',7,dk)
    b+=C(X,Y,306,gd,17)+''.join(f'<circle cx="{X}" cy="{Y}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>' for r,c,w in((276,hi,12),(252,dk,7),(232,hi,12),(210,dk,7)))
    b+=P('M262 612 C220 596 190 588 150 592 L78 604 C60 610 56 652 76 662 L160 676 C196 678 226 672 262 664Z',hi,13)+L('M98 622 L190 612 M100 646 L196 650',7,dk)
    b+=P('M626 560 L742 540 L746 582 L634 604Z M632 640 L750 636 L750 678 L634 690Z',hi,12)+''.join(C(x,y,21,hi,11)+C(x,y,7,dk,0) for x,y in((778,592),(820,582),(784,636),(826,628)))
    b+=P('M604 838 L760 742 L780 784 L628 882Z',hi,12)
    b+=C(X,Y,184,'#f4c84a',15)+f'<circle cx="{X}" cy="{Y}" r="164" fill="none" stroke="{dk}" stroke-width="5"/>'
    b+=C(462,540,25,dk,0)+L('M402 572 C440 604 490 602 536 566',30,dk)+L('M466 604 C452 650 416 690 372 712 M464 640 C512 634 520 668 476 690',28,dk)
    return b+f'<text x="{X}" y="786" text-anchor="middle" font-size="62" font-weight="900" font-family="Impact" fill="#fff" stroke="{K}" stroke-width="12" paint-order="stroke">2018</text>'
@O('xian',900,1080)
def xian(): # 2019: dark pewter disc like a Han roof tile, the four beasts round a seal with the character 新; blue ribbon ending in a green fret
    X,Y=450,690;sv,hi,dk,pit='#9aa1a8','#cfd5da','#5b626b','#757c85'
    b=P('M330 10 H570 V330 H330Z','#2450c8',15)+''.join(L(f'M336 {y} H564',5,'#4a78e6') for y in(50,90,130,170))+''.join(P(f'M{x} 330 V{262} L{x+30} 222 L{x+60} 262 V330Z','#8fc63a',8)+L(f'M{x+16} 316 V276 H{x+44} V302 H{x+30}',6,'#3c7a1e') for x in(330,390,450,510))
    b+=P('M262 366 L300 326 H600 L638 366 L600 392 H300Z',sv,14)+C(X,Y,352,sv,18)+f'<circle cx="{X}" cy="{Y}" r="324" fill="none" stroke="{dk}" stroke-width="12" stroke-dasharray="16 11"/>'+C(X,Y,292,pit,13)
    cl=lambda x,y:L(f'M{x-20} {y} C{x-24} {y-22} {x+2} {y-28} {x+4} {y-10} C{x+22} {y-22} {x+34} {y} {x+16} {y+4} Z',8,dk)
    b+=cl(X-150,Y-170)+cl(X+150,Y-170)+cl(X-150,Y+180)+cl(X+150,Y+180)
    tiger=P('M-84 26 C-88 -18 -52 -34 -14 -30 C8 -34 20 -52 34 -56 L40 -74 L54 -60 L70 -62 L72 -46 C92 -38 94 -14 76 -6 C62 2 52 -2 48 14 L54 52 H30 L24 26 H-32 L-40 52 H-64 L-62 24Z',hi,10)+L('M-82 14 C-110 4 -112 -30 -88 -44',18,K)+L('M-82 14 C-110 4 -112 -30 -88 -44',7,hi)+L('M-50 -26 V-4 M-24 -30 V-6 M2 -30 V-8',8,dk)+C(64,-34,6,K,0)+L('M74 -18 H88',6,K)
    bird=P('M-20 10 C-70 -4 -98 -40 -94 -72 C-74 -58 -66 -60 -62 -84 C-44 -66 -34 -66 -24 -86 C-14 -56 2 -40 22 -36 C30 -62 58 -72 72 -54 L96 -44 L74 -34 C70 0 46 32 8 34Z',hi,10)+L('M-64 -56 C-54 -34 -38 -16 -16 -6 M-28 -58 C-20 -38 -8 -26 8 -18',7,dk)+C(56,-46,6,K,0)+L('M8 34 L2 62 M26 30 L30 60',8,K)+L('M54 -68 C52 -84 64 -90 72 -82',7,K)
    turt=''.join(P(q,hi,9) for q in('M58 2 C74 -22 104 -16 104 6 C104 24 82 28 60 22Z','M-52 26 L-74 54 H-46 L-32 34Z','M52 26 L74 54 H46 L32 34Z'))+C(88,0,6,K,0)+P('M-72 30 C-76 -34 -38 -62 2 -62 C44 -62 78 -34 74 30Z',sv,11)+P('M0 -40 L30 -22 V6 L0 22 L-30 6 V-22Z',hi,7)+L('M0 -60 V-40 M30 -22 L56 -36 M30 6 L66 18 M-30 -22 L-54 -36 M-30 6 L-66 18',7,dk)
    drag=L('M-70 44 C-102 2 -72 -52 -30 -36 C6 -22 -24 20 14 32 C46 42 66 12 46 -16',40,K)+L('M-70 44 C-102 2 -72 -52 -30 -36 C6 -22 -24 20 14 32 C46 42 66 12 46 -16',22,hi)+P('M26 -8 C14 -44 42 -66 72 -58 L104 -46 L84 -34 L100 -22 C82 -4 46 6 26 -8Z',hi,9)+L('M44 -58 L24 -86 M60 -62 L52 -92',8,K)+C(70,-40,6,K,0)+L('M-44 -24 L-34 4 M22 40 L30 64 M-66 30 L-46 24 M-78 -4 L-56 -2',8,dk)
    for x,y,q in((0,-190,tiger),(-190,0,drag),(190,0,bird),(0,192,turt)):b+=G(f'translate({X+x} {Y+y}) scale(1.02)',q)
    b+=C(X,Y,88,sv,15)+C(X,Y,68,hi,7)
    return b+f'<text x="{X}" y="{Y+33}" text-anchor="middle" font-size="92" font-weight="900" font-family="STXingkai,KaiTi,SimHei" fill="#2c323a">新</text>'
@O('lanzhou',1000,1060)
def lanzhou(): # 2018: a round gold case that opens: wave lines and the year on the lid, a Yellow River water wheel inside; blue ribbon with a yellow line
    hi,g,dk,pit='#ffe08a','#e9b32e','#9c6a12','#c98f1e'
    b=P('M206 10 H414 V236 H206Z','#2a7fd0',14)+L('M226 60 H394 M226 92 H394',9,'#f4c23a')+L('M222 176 H398',6,'#d6ecfb')+C(310,262,34,g,13)+C(310,262,13,'#2a7fd0',9)
    X,Y=310,540;b+='<defs><clipPath id="lzl"><circle cx="310" cy="540" r="226"/></clipPath></defs>'+C(X,Y,258,g,18)+C(X,Y,228,'#f2c445',9)
    b+='<g clip-path="url(#lzl)">'+''.join(f'<path d="M{X-240} {Y-170+i*26} C{X-150} {Y-226+i*26} {X-70} {Y-120+i*26} {X+20} {Y-172+i*26} S{X+170} {Y-130+i*26} {X+240} {Y-190+i*26}" fill="none" stroke="{dk}" stroke-width="6" opacity=".55"/>' for i in range(14))+'</g>'
    b+=f'<text x="{X}" y="{Y+10}" text-anchor="middle" font-size="128" font-weight="900" font-family="Impact" fill="{hi}" stroke="{K}" stroke-width="16" paint-order="stroke">2018</text>'+tx('LANZHOU',X,Y+74,60,250,13,hi)
    b+=G('translate(532 668) rotate(-52)',B(-30,-62,60,124,g,10,13)+L('M-28 -20 H28 M-28 22 H28',8,dk))
    U,V=690,770;b+=C(U,V,258,g,18)+C(U,V,226,pit,10)
    b+=''.join(G(f'translate({U} {V}) rotate({a})',B(-7,-152,14,100,hi,3,8)+P('M-30 -150 L16 -186 L30 -172 L-10 -140Z',hi,9)) for a in range(0,360,30))
    b+=f'<circle cx="{U}" cy="{V}" r="140" fill="none" stroke="{K}" stroke-width="34"/><circle cx="{U}" cy="{V}" r="140" fill="none" stroke="{hi}" stroke-width="18"/>'
    b+=P(f'M{U-16} {V-20} L{U-112} {V+198} H{U-70} L{U} {V+50} L{U+70} {V+198} H{U+112} L{U+16} {V-20}Z',g,13)+C(U,V,66,hi,13)+C(U,V,48,g,0)
    return b+f'<text x="{U}" y="{V+15}" text-anchor="middle" font-size="42" font-weight="900" font-family="SimHei" fill="#4a3208">兰州</text>'
@O('wuxi',900,1060)
def wuxi(): # 2018: brushed silver ring with YOU ARE THE BEST, a clear yellow window with score lines and two runners, silver finisher bar, blue ribbon with pale triangles
    X,Y=450,690;sv,hi,dk='#c3c9ce','#e9edf0','#7d868e'
    b=P('M318 12 H582 V176 H318Z','#1f4fb8',14)+''.join(P(f'M{x-26} 52 H{x+26} L{x} 98Z',c,0) for x,c in((362,'#f4d84a'),(420,'#cfe2f4'),(480,'#f4d84a'),(538,'#cfe2f4')))+L('M322 128 H578',7,'#cfe2f4')
    b+=P('M268 176 H632 V226 C604 226 604 262 632 262 V306 H268 V262 C296 262 296 226 268 226Z',hi,15)+tx('42.195',X,262,74,230,0,'#39424b')+B(410,300,80,80,sv,16,14)
    b+=C(X,Y,336,sv,17)+f'<circle cx="{X}" cy="{Y}" r="312" fill="none" stroke="{hi}" stroke-width="10"/>'+C(X,Y,252,'#f0dc3a',14)
    b+='<defs><clipPath id="wxw"><circle cx="450" cy="690" r="244"/></clipPath></defs><g clip-path="url(#wxw)">'+f'<rect x="200" y="440" width="500" height="120" fill="#8fd0e4"/>'+''.join(f'<rect x="200" y="{548+i*22}" width="500" height="{15-i*1.6}" fill="#2d5a68"/>' for i in range(6))+'</g>'
    b+=''.join(P(f'M{x-13} {y} H{x+13} L{x} {y+24}Z',c,5) for x,y,c in((350,474,'#fff'),(404,462,'#f2589a'),(458,474,'#fff'),(512,460,'#f2589a'),(560,476,'#fff')))
    b+=run(392,640,.62,'#f2589a')+run(520,632,.66,'#26a8d8')
    b+=tx('UR THE',X,800,84,290,12,'#fff')+tx('BEST',X,896,96,250,13,'#fff')
    b+=''.join(C(x,Y,25,hi,9)+C(x,Y,9,dk,0) for x in(X-292,X+292))
    for i,ch in enumerate('YOU ARE THE BEST'):
        a=-66+i*132/15;b+=G(f'translate({X} {Y}) rotate({a})',f'<text x="0" y="-272" text-anchor="middle" font-size="52" font-weight="900" font-family="Impact" fill="#39424b">{ch}</text>') if ch!=' ' else ''
    return b+f'<text x="{X}" y="1000" text-anchor="middle" font-size="44" font-weight="900" font-family="Impact" fill="#39424b">2018</text>'
@O('wuhan18',900,1060)
def wuhan18(): # 2018: old silver ring with a truss arch between two bridgehead towers, a yellow and a blue crescent, a gold coin in a blue ring, three plum blossoms; blue ribbon with a yellow line
    X,Y=450,640;sv,hi,dk='#a9a79c','#d9d7cb','#5b5a54'
    b=P('M330 12 H570 V262 H330Z','#1f54bd',14)+'<path d="M352 30 H548 V80 L352 96Z" fill="none" stroke="#ffd21f" stroke-width="8"/>'+L('M336 150 H564',6,'#cfe0f6')+P('M306 236 H594 V286 H306Z',hi,12)
    b+=C(X,Y+20,352,sv,17)+C(X,Y+20,330,dk,0)
    b+='<defs><clipPath id="w18"><circle cx="450" cy="660" r="330"/></clipPath></defs><g clip-path="url(#w18)">'
    b+=C(X-34,Y-8,344,'#1f54bd',0)+C(X+6,Y-6,330,hi,10)+C(X+14,Y-14,318,dk,0)
    b+=C(X+30,Y-26,300,'#ffd21f',10)+C(X+4,Y-42,286,sv,10)+C(X-2,Y-46,270,dk,0)
    for i in range(13):
        a=math.radians(-84+i*14.5);a2=math.radians(-84+(i+1)*14.5);am=(a+a2)/2;q=lambda r,z:f'{X-2+r*math.sin(z):.1f} {Y-46-r*math.cos(z):.1f}'
        b+=L(f'M{q(266,a)} L{q(196,am)} L{q(266,a2)}',9,hi)+L(f'M{q(266,am)} L{q(196,am)}',6,hi)
    for r,w in((300,10),):b+=f'<path d="M{X-r} {Y+40} A{r} {r} 0 0 0 {X+r*.55:.0f} {Y+40+r*.84:.0f}" fill="none" stroke="{hi}" stroke-width="{w}"/>'
    b+='</g>'+C(X-4,Y-36,194,hi,13)+C(X-4,Y-36,176,'#1f54bd',0)+C(X-4,Y-36,140,K,0)+C(X-4,Y-36,130,'#f0bd4e',0)
    b+=tx('2018',X-4,Y-64,66,150,0,'#3a2a12')+f'<text x="{X-4}" y="{Y-2}" text-anchor="middle" font-size="52" font-weight="900" font-family="SimHei" fill="#3a2a12">武汉</text><text x="{X-4}" y="{Y+46}" text-anchor="middle" font-size="42" font-weight="900" font-family="SimHei" fill="#3a2a12">马拉松</text>'
    for x in(186,714):
        b+=P(f'M{x-42} 330 H{x+42} V520 H{x-42}Z',hi,13)+''.join(B(x-16,y,32,40,dk,3,6) for y in(372,438))+P(f'M{x-58} 334 H{x+58} L{x+46} 302 H{x-46}Z',sv,11)+B(x-36,262,72,40,hi,3,11)+P(f'M{x-54} 264 H{x+54} L{x+10} 204 H{x-10}Z',sv,11)+C(x,194,13,hi,8)
    def plum(x,y,r):
        q=''.join(C(x+r*.62*math.sin(j*2*math.pi/5),y-r*.62*math.cos(j*2*math.pi/5),r*.5,hi,10) for j in range(5))+C(x,y,r*.62,hi,0)
        return q+''.join(L(f'M{x} {y} L{x+r*.66*math.sin(j*2*math.pi/5+.63):.1f} {y-r*.66*math.cos(j*2*math.pi/5+.63):.1f}',6,dk)+C(x+r*.68*math.sin(j*2*math.pi/5+.63),y-r*.68*math.cos(j*2*math.pi/5+.63),6,dk,0) for j in range(5))+C(x,y,9,dk,0)
    return b+plum(430,912,62)+plum(560,866,52)+plum(656,788,42)
@O('harbin18',900,1060)
def harbin18(): # 2018: a gold crown with two open handles, a silver snowflake on top, a silver and gold swan among stars on red, a music staff round the foot; the ribbon is a red stage curtain
    X=450;gd,hi,dk,rd,sv='#e9b53a','#ffdc74','#b07c14','#c81e26','#d3d8de'
    b=P('M352 14 H548 V236 H352Z',rd,14)+''.join(L(f'M{x} 30 C{x-10} 90 {x+12} 150 {x-4} 220',7,'#8e1219') for x in(384,418,452,486,520))+P('M352 14 H548 V58 H352Z','#fff',12)+L('M372 48 V34 H398 V26 H420 V48 M440 48 C452 22 500 22 512 48',6,'#1f2f6b')
    for q in(-1,1):
        x=lambda v:X+q*v
        b+=P(f'M{x(150)} 372 C{x(262)} 380 {x(384)} 470 {x(384)} 600 C{x(380)} 700 {x(330)} 770 {x(286)} 836 L{x(232)} 800 C{x(284)} 730 {x(318)} 670 {x(318)} 604 C{x(316)} 520 {x(252)} 462 {x(196)} 452Z',gd,15)
    b+=P('M258 400 C330 346 570 346 642 400 C682 540 668 700 628 838 H272 C232 700 218 540 258 400Z',gd,17)+P('M298 436 C360 398 540 398 602 436 C630 560 620 700 586 800 H314 C280 700 270 560 298 436Z',rd,11)
    b+=P('M182 820 C270 900 630 900 718 820 L690 966 C600 1040 300 1040 210 966Z',gd,16)
    b+=''.join(f'<path d="M224 {y} C310 {y+60} 590 {y+60} 676 {y}" fill="none" stroke="{dk}" stroke-width="6"/>' for y in(884,904,924,944))
    for x,y in((280,930),(352,950),(430,944),(508,958),(584,934),(640,908)):b+=f'<ellipse cx="{x}" cy="{y}" rx="13" ry="10" fill="{K}"/><path d="M{x+11} {y} V{y-52} L{x+28} {y-40}" fill="none" stroke="{K}" stroke-width="6"/>'
    # the swan, wing up, neck stretched to the right
    b+=P('M320 742 C316 690 330 640 372 606 C410 578 448 574 478 560 C494 548 498 526 516 516 C540 504 556 524 590 540 C564 548 542 546 532 562 C520 596 526 640 498 680 C470 724 400 752 320 742Z',sv,11)
    b+=P('M334 690 C330 634 360 590 420 574 C440 594 436 634 416 660 C396 686 366 694 334 690Z',hi,8)+''.join(L(f'M{x} {y} C{x+10} {y-40} {x+30} {y-62} {x+56} {y-76}',5,dk) for x,y in((356,682),(380,680)))+L('M402 720 C444 700 470 660 474 616',8,gd)
    b+=''.join(star(x,y,r,sv) if 0 else G(f'translate({x} {y})',P(f'M0 {-r} L{r*.24} {-r*.24} L{r} 0 L{r*.24} {r*.24} L0 {r} L{-r*.24} {r*.24} L{-r} 0 L{-r*.24} {-r*.24}Z','#f2f5f8',5)) for x,y,r in((380,478,26),(470,458,22),(560,478,20),(340,548,18),(560,640,22),(548,736,18)))
    f=''.join(f'<g transform="rotate({i*60} {X} 268)"><path d="M{X} 268 V134 M{X} 196 L{X-36} 160 M{X} 196 L{X+36} 160" fill="none" stroke="{K}" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/></g>' for i in range(6))
    return b+f+f.replace(K,hi).replace('width="42"','width="27"')+f.replace(K,'#dfe6ee').replace('width="42"','width="13"')+C(X,268,20,'#fff',7)
@O('guiyang',900,1060)
def guiyang(): # 2018, the 5th: a pewter disc, two cheerful monkeys on a pair of pine cones, a plain band over and under; red ribbon with white letters
    hi,g,dk,pit='#dfe6ea','#a9b6bf','#5d6b76','#7f8e99';X,Y=450,640
    b=P('M330 10 H570 V250 H330Z','#d8282c',14)+L('M392 40 V214',16,'#ffffff')+L('M508 40 V214',5,'#ffd9d2')+P('M300 236 H600 V330 H300Z',g,16)+B(338,262,224,30,K,0,14)
    b+=C(X,Y,374,g,20)+C(X,Y,338,pit,9)+P(f'M{X-310} {Y-96} A324 324 0 0 1 {X+310} {Y-96} L{X+236} {Y-96} A248 248 0 0 0 {X-236} {Y-96}Z',hi,9)+P(f'M{X-310} {Y+120} A332 332 0 0 0 {X+310} {Y+120} L{X+236} {Y+120} A262 262 0 0 1 {X-236} {Y+120}Z',hi,9)
    b+=f'<defs><path id="gya" d="M{X-286} {Y} A286 286 0 0 1 {X+286} {Y}"/></defs><text font-size="56" font-weight="900" font-family="Microsoft YaHei" fill="{K}"><textPath href="#gya" startOffset="50%" text-anchor="middle" textLength="470">爽爽贵阳 生态领跑</textPath></text>'
    b+=f'<defs><path id="gyb" d="M{X-312} {Y} A312 312 0 0 0 {X+312} {Y}"/></defs><text font-size="48" font-weight="900" font-family="Impact" fill="{K}"><textPath href="#gyb" startOffset="50%" text-anchor="middle" textLength="380">2018 · 7 · 22</textPath></text>'
    b+=C(X-322,Y+14,20,hi,9)+C(X+322,Y+14,20,hi,9)+tx('5th',X+104,Y-104,96,130,12,hi)
    cone=lambda x,y,r_:G(f'translate({x} {y}) rotate({r_})',E(0,0,112,38,g,11)+L('M-60 -26 L-30 30 M-22 -34 L10 34 M18 -34 L50 26 M-64 20 L-30 -30 M-22 34 L14 -32 M22 32 L52 -24',6,dk))
    b+=cone(X-82,Y+190,10)+cone(X+96,Y+186,-16)
    def ape(x,y,z):
        s=L('M58 96 C120 92 134 40 104 14 C90 4 78 20 90 30',20)+L('M58 96 C120 92 134 40 104 14 C90 4 78 20 90 30',9,g)
        s+=L('M-34 64 L-98 40 M34 62 L92 -2',32)+L('M-34 64 L-98 40 M34 62 L92 -2',17,hi)+P('M-46 50 C-56 120 -40 156 0 156 C42 156 56 120 46 50Z',g,11)+L('M-26 148 L-44 176 M26 148 L46 176',30)+L('M-26 148 L-44 176 M26 148 L46 176',15,hi)
        s+=C(-82,-30,24,g,11)+C(82,-30,24,g,11)+P('M-26 -96 L-8 -132 L4 -104 L22 -126 L26 -92Z',g,10)+E(0,-26,82,76,g,11)+P('M0 -48 C-22 -80 -70 -60 -62 -22 C-58 4 -46 30 0 36 C46 30 58 4 62 -22 C70 -60 22 -80 0 -48Z',hi,8)
        return G(f'translate({x} {y}) scale({z})',s+C(-26,-22,11,K,0)+C(26,-22,11,K,0)+L('M-24 8 C-10 24 10 24 24 8',8))
    return b+ape(X-96,Y+2,1.06)+ape(X+112,Y+66,.68)
def draw(k):
    f,o,w,h=M[k];save(f(),w,h,o)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as e:list(e.map(draw,sys.argv[1:] or M))

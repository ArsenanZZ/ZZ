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
def draw(k):
    f,o,w,h=M[k];save(f(),w,h,o)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as e:list(e.map(draw,sys.argv[1:] or M))

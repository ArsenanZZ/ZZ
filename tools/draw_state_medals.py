"""Cartoon map medals, drawn after the author's real ones: thick ink line, flat bright colours, white glints.

Usage: draw_state_medals.py [key ...]     Real cut-outs stay beside them as <state>-medal-photo.png.
"""
import math,sys
from concurrent.futures import ThreadPoolExecutor
from cartoon_medal import K,arc,save,star,tx
def st(w=13):return f'stroke="{K}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
def P(d,f,w=13,x=''):return f'<path d="{d}" fill="{f}" {st(w) if w else ""} {x}/>'
def L(d,w,c=K):return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def C(x,y,r,f,w=13):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {st(w) if w else ""}/>'
def E(x,y,a,b,f,w=13,t=0):return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" {st(w) if w else ""} transform="rotate({t} {x} {y})"/>'
def B(x,y,w,h,f,s=13,r=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {st(s) if s else ""}/>'
def G(t,b):return f'<g transform="{t}">{b}</g>'
def clip(i,d,b):return f'<defs><clipPath id="{i}"><path d="{d}"/></clipPath></defs><g clip-path="url(#{i})">{b}</g>'
def circ(x,y,r):return f'M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z'
def pts(q):return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in q)+'Z'
def burst(x,y,a,b,n,t=0):return pts([(x+(a if i%2 else b)*math.sin(math.pi*i/n+t),y-(a if i%2 else b)*math.cos(math.pi*i/n+t)) for i in range(2*n)])
def sky(x,base,hs,f,w=54,s=11):
    d=f'M{x} {base}'
    for h in hs:d+=f' V{base-h} h{w}'
    return P(d+f' V{base}Z',f,s)
def run(x,y,z,c=K,f=1):
    return G(f'translate({x} {y}) scale({z*f} {z})',C(14,-112,19,c,0)+L('M8 -78 L-4 -26',34,c)+L('M-2 -24 L36 -2 L22 48',19,c)+L('M-6 -24 L-26 18 L-66 22',19,c)+L('M8 -76 L36 -48 L62 -66',14,c)+L('M4 -76 L-30 -58 L-38 -26',14,c))
def house(x,y,z,wall,roof):return G(f'translate({x} {y}) scale({z})',B(-60,-70,120,70,wall,11)+P('M-78 -66 L0 -130 L78 -66Z',roof,11)+B(-14,-40,28,40,K,0))
def light(x,y,z,c='#fff',s='#d8323c'):return G(f'translate({x} {y}) scale({z})',P('M-34 0 L-22 -170 H22 L34 0Z',c,11)+P('M-29 -50 L-25 -92 H25 L29 -50Z',s,0)+P('M-34 0 L-22 -170 H22 L34 0Z','none',11)+B(-30,-206,60,36,'#ffd24a',11)+P('M-36 -206 L0 -246 L36 -206Z',s,11))
def boat(x,y,z,h='#d8323c',s='#fff'):return G(f'translate({x} {y}) scale({z})',P('M-8 -20 V-170 L-96 -20Z',s,11)+P('M10 -20 V-140 L70 -20Z',s,11)+P('M-106 -6 H100 L66 44 H-76Z',h,11))
def capitol(x,y,z,c,d):return G(f'translate({x} {y}) scale({z})',B(-190,-90,380,90,c,11)+B(-70,-130,140,130,c,11)+P('M-62 -130 C-62 -226 62 -226 62 -130Z',d,11)+L('M0 -204 V-250',12)+''.join(B(v-9,-66,18,44,K,0) for v in(-158,-116,-38,0,38,116,158)))
M={}
def medal(out,w=900,h=900):
    def d(f):M[f.__name__]=(f,out,w,h);return f
    return d
@medal('delaware-medal.png')
def delaware():
    b=C(450,450,436,'#c8833c',16)+C(450,450,350,'#234a9c')+clip('a',circ(450,450,344),P('M470 60 L900 60 V900 H540Z','#fff',0)+''.join(P(f'M490 {y} L900 {y-110} v56 L{498} {y+56}Z','#d2303c',0) for y in range(170,760,112))+B(330,80,240,760,'#a5652a',11))
    b+=''.join(star(450+393*math.sin(a),450-393*math.cos(a),34) for a in [math.radians(v) for v in(-112,-84,-56,-28,0,28,56,84,112)])
    b+=''.join(B(x,300,106,300,'#d99a52')+B(x-12,270,130,40,'#efc07c') for x in(168,626))+P('M150 262 C300 176 600 176 750 262 V322 C600 240 300 240 150 322Z','#efc07c')
    b+=''.join(P(f'M450 352 C{450+q*60} 300 {450+q*130} 290 {450+q*196} 322 L{450+q*160} 346 L{450+q*164} 372 L{450+q*124} 372 L{450+q*118} 398 L{450+q*70} 392 L450 430Z','#f4d19a',11) for q in(-1,1))+P('M450 300 C482 300 486 336 478 366 L490 440 H410 L422 366 C414 336 418 300 450 300Z','#f4d19a',11)+C(460,328,6,K,0)+P('M474 326 L506 338 L474 350Z','#f2a02c',8)
    b+=clip('b',circ(450,450,344),sky(236,860,[60,110,80,150,96,170,120,84],'#efc07c'))
    return b+tx('DELAWARE',450,560,122,560,26)+tx('RUNNING',450,668,112,600,26)+C(450,450,436,'none',16)
@medal('minnesota-medal.png')
def minnesota():
    b=P('M34 40 H866 L450 874Z','#9aa4b0',20)+P('M34 40 L450 350 V874Z','#727d8b',0)+P('M34 40 H866 L450 350Z','#eef2f6',0)+L('M34 40 L450 350 L866 40 M450 350 V874',13)
    b+=tx('MED CITY',450,142,104,470,20,'#4f86ff')+P('M262 176 C360 138 430 222 520 186 C580 164 620 176 650 190 C600 204 560 236 480 226 C400 214 340 180 262 176Z','#ffb52e',11)
    b+=G('translate(256 408) rotate(62)',tx('30 YEARS',60,40,132,420,22,'#dfe6ee'))
    b+=L('M500 760 C520 640 560 560 640 470',13,'#1f7a4a')+P('M506 740 C470 660 470 620 486 580 C516 620 524 680 506 740Z','#43b06c',11)+P('M520 720 C560 650 600 630 636 630 C620 680 580 716 520 720Z','#43b06c',11)
    for x,y,t in((620,430,-24),(566,520,-12),(700,400,20)):b+=G(f'translate({x} {y}) rotate({t}) scale(1.05)',P('M-36 0 C-50 -50 50 -50 36 0 L50 40 L20 26 L0 48 L-20 26 L-50 40Z','#fff',10)+C(0,-4,9,'#ff86b0',0))
    return b+P('M34 40 H866 L450 874Z','none',20)+star(122,86,34)
@medal('connecticut-medal.png')
def connecticut():
    b=B(20,20,860,860,'#3a4250',18,26)+P('M120 190 H820 V560 C780 640 640 620 560 650 C420 690 300 730 220 820 H70 L150 660Z','#f49ac0')+P('M820 540 C780 640 640 620 560 650 C420 690 300 730 220 820 H820Z','#8fe0ee')
    b+=P('M60 330 L110 250 L150 300 L200 226 L250 290 L290 260 L340 330Z','#43b06c',11)+capitol(560,410,.92,'#fff','#4fb4ec')+light(770,610,1.0)+house(540,606,.62,'#fff','#d8323c')
    for x,y in((230,420),(290,460),(216,486)):b+=''.join(C(x+22*math.cos(v*1.2566),y+22*math.sin(v*1.2566),17,'#fff',7) for v in range(5))+C(x,y,11,'#ffd24a',0)
    b+=L('M250 510 L236 600',11,'#1f7a4a')+G('translate(430 740) rotate(-22)',E(0,0,120,40,'#e5343c',12)+''.join(L(f'M{v} -30 L{v-14} -66 M{v} 30 L{v-14} 66',10,K) for v in(-60,-20,20))+P('M-116 -26 L-190 -48 L-174 0 L-190 48 L-116 26Z','#e5343c',12)+''.join(L(f'M110 {20*q} L176 {58*q}',18,K)+E(214,70*q,54,28,'#e5343c',12,18*q)+L(f'M214 {70*q} L262 {76*q}',8,K) for q in(-1,1))+C(84,-16,8,K,0)+C(84,16,8,K,0)+L('M-50 -36 V36 M-8 -40 V40',8))
    return b+tx('CONNECTICUT',450,150,124,790,26)+B(20,20,860,860,'none',18,26)+star(824,806,34)
@medal('rhode_island-medal.png'.replace('_','-'))
def rhode_island():
    b=B(20,20,860,860,'#5b8be0',18,26)+clip('a','M20 20 H880 V880 H20Z',P('M20 20 H520 C480 120 560 200 500 300 C470 400 430 420 440 520 C380 560 330 620 280 760 L20 800Z','#f6c08a')+P('M520 0 H900 V400 C800 380 760 460 660 430 C600 400 640 320 560 260 C600 180 500 120 520 0Z','#a8434e'))
    b+=P('M110 250 L190 110 L240 190 L290 130 L370 250Z','#45b86c',11)+sky(180,400,[90,140,110,170,120],'#f0803a',46)+light(200,770,1.15,'#e5343c','#8f1d3a')+house(300,780,.8,'#e5343c','#8f1d3a')
    b+=B(600,330,230,170,'#fff3c8',13,8)+L('M715 372 V468 M680 400 H750 M666 438 C680 480 750 480 764 438',13,'#2b5aa8')+C(715,364,12,'#2b5aa8',0)+boat(660,720,1.15)
    return b+tx('RHODE',694,160,128,350,26)+tx('ISLAND',694,284,128,350,26)+B(20,20,860,860,'none',18,26)+star(96,86,30)
@medal('massachusetts-medal.png')
def massachusetts():
    b=B(20,20,860,860,'#4b3a86',18,26)+clip('a','M20 20 H880 V880 H20Z',P('M640 0 C600 100 660 180 620 300 C680 360 700 420 690 520 C760 560 820 560 830 500 C780 480 800 430 850 440 V620 C760 660 640 620 560 640 C420 660 260 640 190 900 H900 V0Z','#36c4dc'))
    b+=P('M50 250 L110 120 L160 190 L210 90 L270 200 L300 250Z','#ffc4c0',11)+''.join(P(f'M{x} 250 L{x+36} 120 L{x+72} 250Z','#45b86c',11) for x in(300,360))+sky(320,410,[110,180,140,90,160,120],'#ff8a4a',50)+light(660,540,1.1)+boat(760,300,.95,'#ff5c94')
    b+=G('translate(390 770) rotate(-14)',P('M-150 20 C-110 -80 40 -100 130 -20 L190 -60 L180 10 L196 70 L120 34 C40 80 -80 80 -150 20Z','#1a2030',12)+P('M-130 26 C-60 70 40 60 90 30 C20 30 -50 10 -130 26Z','#fff',0)+P('M-20 -74 L10 -140 L36 -62Z','#1a2030',11)+E(-92,-14,22,11,'#fff',0))+boat(690,790,1.0,'#ff5c94','#ffe08a')
    return b+tx('MASSACHUSETTS',380,586,118,660,26,'#ffb8c8')+B(20,20,860,860,'none',18,26)+star(96,820,34)
@medal('maine-medal.png')
def maine():
    b=B(20,20,860,860,'#ffb52e',18,26)+clip('a','M20 20 H880 V880 H20Z',P('M420 150 L480 70 L640 90 L690 330 L760 420 L560 560 L440 680 L230 860 L240 470 L330 360Z','#f47a1e')+P('M900 440 L770 430 L690 520 L600 560 L540 640 L440 690 L240 880 H900Z','#14344e'))
    b+=P('M420 330 L500 210 L540 260 L590 180 L680 330Z','#9fb4c4',11)+P('M468 260 L500 210 L526 244 L500 262Z M560 226 L590 180 L622 232 L590 250Z','#fff',0)+capitol(500,510,.68,'#fff','#4fb4ec')
    b+=G('translate(310 180) scale(1.05)',P('M-60 20 C-60 -30 40 -30 60 0 L96 -40 L120 -20 L84 24 L70 50 L66 120 H46 L40 60 H-20 L-30 120 H-50Z','#6b3d1e',11)+L('M100 -40 C90 -90 50 -80 46 -110 M104 -40 C110 -90 150 -80 160 -110 M84 -74 L70 -104 M122 -76 L128 -106',12,K))
    b+=light(700,690,1.3)+G('translate(770 720) rotate(-60) scale(1.25)',P('M-90 0 C-50 -52 40 -52 78 0 L124 -40 V40 L78 0 C40 52 -50 52 -90 0Z','#5cc4e8',12)+C(-50,-8,8,K,0)+L('M-20 -30 C0 -10 0 10 -20 30 M20 -30 C40 -10 40 10 20 30',8))+boat(480,800,.8)+''.join(C(x,y,30,'#3d5cc0',11) for x,y in((330,610),(384,600),(360,652)))
    return b+G('translate(150 450) rotate(-90)',tx('MAINE',0,58,172,780,28,'#fff'))+B(20,20,860,860,'none',18,26)+star(812,98,34)
@medal('omaha-medal.png',1010,940)
def omaha():
    c=circ(480,435,410);b=P(c,'#2a62dc',18)+clip('a',c,sky(420,400,[50,90,70,120,80,150,100,60,90,70,50],'#1b2436',46,0)+B(0,396,960,60,'#1b2436',0)+P('M0 560 C300 540 620 500 960 400 V450 C620 550 300 600 0 610Z','#dfe8f4',11)+''.join(L(f'M250 120 L{x} {600-x*.13:.0f}',7,'#dfe8f4') for x in range(-40,640,62))+''.join(L(f'M740 220 L{x} {600-x*.16:.0f}',6,'#dfe8f4') for x in range(560,960,56)))
    b+=P('M232 110 H268 L282 620 H218Z','#dfe8f4')+P('M726 214 H754 L764 500 H716Z','#dfe8f4')
    b+=G('rotate(-10 500 680)',P('M90 560 H900 Q950 560 950 620 V770 Q950 830 890 830 H130 Q70 830 70 770 V620 Q70 560 90 560Z','#ffe03a',16)+tx('OMAHA',510,784,236,780,30,'#7fd2ff'))
    return b+tx('2026',790,520,76,190,18,'#ffe03a')+star(150,250,38)
@medal('baltimore-medal.png',1000,820)
def baltimore():
    g='#f2b02c';b=''
    for q in(-1,1):
        f=lambda x:500+q*x
        for y,(a,c,d) in zip((400,470,540),((470,330,500),(490,470,470),(450,600,400))):b+=L(f'M{f(260)} {y} L{f(a-60)} {c-30} L{f(a)} {c+70}',44)+L(f'M{f(260)} {y} L{f(a-60)} {c-30} L{f(a)} {c+70}',20,g)
        b+=L(f'M{f(210)} 590 L{f(330)} 690',50)+L(f'M{f(210)} 590 L{f(330)} 690',24,g)+E(f(370),724,62,40,g,13,q*28)
        b+=L(f'M{f(220)} 320 L{f(360)} 210',66)+L(f'M{f(220)} 320 L{f(360)} 210',40,g)+P(f'M{f(300)} 230 C{f(320)} 90 {f(250)} 40 {f(150)} 40 C{f(200)} 84 {f(216)} 110 {f(206)} 140 C{f(170)} 120 {f(130)} 120 {f(96)} 140 C{f(160)} 190 {f(220)} 250 {f(300)} 230Z','#ffc94a')
    b+=''.join(L(f'M{x} 300 V236',22)+C(x,226,24,'#fff',11)+C(x+4,226,9,K,0) for x in(440,560))+P('M150 430 L230 380 L240 330 L320 330 C420 270 580 270 680 330 L760 330 L770 380 L850 430 C800 590 660 680 500 680 C340 680 200 590 150 430Z',g,16)+L('M330 372 C430 330 570 330 670 372',11,'#b8741a')
    return b+tx('RUN',500,480,124,300,26)+tx('26.2',500,600,124,320,26)+star(250,430,30)
@medal('atlantic-city-medal.png',980,900)
def atlantic_city():
    g='#e8b23c';b=P('M300 240 C180 190 60 300 30 500 C120 440 200 420 280 400Z',g,16)+P('M680 240 C800 190 920 300 950 500 C860 440 780 420 700 400Z',g,16)+P('M330 720 C250 740 220 820 240 870 C310 860 380 830 400 790Z',g)+P('M650 720 C730 740 760 820 740 870 C670 860 600 830 580 790Z',g)+P('M490 30 C420 30 410 110 430 190 H550 C570 110 560 30 490 30Z',g,16)+C(458,92,11,K,0)+C(522,92,11,K,0)
    b+=E(490,500,270,340,g,18)+E(490,500,236,306,'#2a72c8',11)+P('M490 560 L590 610 V710 L490 770 L390 710 V610Z','#38c0c8')+L('M390 610 L270 590 M590 610 L710 590 M390 710 L320 750 M590 710 L660 750 M490 770 V806',13)+''.join(P(d,c,11) for d,c in(('M300 560 L380 590 V700 L330 730 C290 680 280 620 300 560Z','#55d0e8'),('M680 560 L600 590 V700 L650 730 C690 680 700 620 680 560Z','#55d0e8')))
    b+=tx('ATLANTIC',490,300,92,330,20)+tx('CITY',490,392,92,200,20)+P('M130 470 L210 440 V570 L150 590 L176 528Z','#b81f2e')+P('M850 470 L770 440 V570 L830 590 L804 528Z','#b81f2e')+P('M190 430 C380 380 600 380 790 430 V556 C600 506 380 506 190 556Z','#e5343c')
    return b+tx('MARATHON',490,508,86,500,18)+star(490,660,46)
@medal('mississippi-medal.png',940,900)
def mississippi():
    b=C(520,510,350,'#1f6b3c',18)+C(520,510,300,'#2c8c50',0)+''.join(L(f'M{250} {y} C350 {y-30} 450 {y+30} 550 {y} S720 {y-30} 800 {y}',9,'#57b878') for y in(720,770))
    b+=P('M900 250 C900 110 760 30 600 50 C400 76 240 190 180 340 C130 300 60 290 24 316 C60 350 80 380 130 400 C110 560 160 700 260 790 C340 850 470 870 560 850 C590 880 640 890 690 870 C660 840 640 800 650 740 C610 770 590 790 560 800 C420 800 300 720 290 560 C290 430 380 330 500 300 C520 360 560 400 610 410 C600 360 600 320 616 290 C720 300 830 300 900 250Z','#b6ec74',18)
    b+=P('M890 252 C820 262 740 236 700 210 C760 290 840 300 890 252Z','#f2fbe0',0)+L('M880 250 C820 262 750 240 712 206',11)+C(690,150,17,K,0)+C(695,145,6,'#fff',0)+L('M300 250 C370 170 460 120 560 106',13,'#e6ffc0')
    return b+tx('MISSISSIPPI',574,530,128,620,28,'#d6ff5c')+tx('GULF COAST',574,634,92,520,22,'#8fe6ff')+star(770,760,36)
@medal('run50-medals/in-medal.png')
def indianapolis():
    o='M40 40 H210 V120 H690 V40 H860 V860 H40Z';b=P(o,'#d9a43a',18)+B(80,160,740,660,'#8a5a1e',0)+sky(620,640,[300,420,360],'#eabf5c',62)+L('M110 160 V820 M150 160 V820',13,'#c48a2c')
    b+=B(300,560,300,110,'#eabf5c')+B(330,470,240,100,'#ffdc80')+P('M336 470 C336 300 564 300 564 470Z','#ffdc80')+''.join(L(f'M450 340 C{450+v} 370 {450+v*1.3} 420 {450+v*1.3} 466',9) for v in(-62,0,62))+B(420,270,60,70,'#ffdc80')+L('M450 270 V190',16)+''.join(L(f'M{x} 486 V556',13) for x in(366,408,450,492,534))
    b+=G('rotate(-16 210 600)',L('M130 420 V860',20)+P('M140 430 H360 C340 480 380 540 360 600 H140Z','#2a62dc')+L('M140 514 H366 M250 434 V596',16,'#fff')+C(250,514,38,'#fff',9)+star(250,514,30))
    return b+B(400,670,440,170,'#ffdc80')+tx('2022',620,762,104,290,20)+tx('FINISHER',620,822,58,350,16)+P(o,'none',18)+star(110,110,34)
@medal('run50-medals/ga-medal.png')
def atlanta():
    b=''.join(C(450+372*math.cos(a),450+372*math.sin(a),62,'#1f6b48') for a in [math.radians(v) for v in range(0,360,20)])+C(450,450,374,'#124a34',15)
    b+=L(pts([(450+336*math.sin(math.radians(v)),450-336*math.cos(math.radians(v))) for v in range(0,360,60)]),11,'#f2c45a')+L(pts([(450+290*math.sin(math.radians(v)),450-290*math.cos(math.radians(v))) for v in range(0,360,60)]),7,'#f2c45a')
    b+=''.join(L(f'M{450+70*math.sin(math.radians(v)):.0f} {340-70*math.cos(math.radians(v)):.0f} L{450+150*math.sin(math.radians(v)):.0f} {340-150*math.cos(math.radians(v)):.0f}',10,'#f2c45a') for v in range(-75,76,25))+''.join(C(450+28*math.cos(math.radians(v)),316+28*math.sin(math.radians(v)),24,'#58c07c',9) for v in(-90,0,90,180))
    b+=P('M100 380 H800 L840 470 L800 560 H100 L60 470Z','#f2c45a',16)+tx('ATLANTA',450,508,126,600,26)
    return b+tx('MARATHON',450,642,82,400,20,'#ffe6a0')+tx('2023',450,730,72,180,18,'#ffe6a0')+star(214,236,34)
def draw(k):
    f,o,w,h=M[k];save(f(),w,h,o)
if __name__=='__main__':
    from draw_state_medals_old import M as more
    M.update(more)
    with ThreadPoolExecutor(4) as e:list(e.map(draw,sys.argv[1:] or M))

import math,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
S=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1];Q=4;W,H=300,360
OL=(28,32,48);SH=(28,92,150);SK=(255,255,255);PT=(24,24,30);GR=(246,92,92);HA=(30,30,34)
DK=(28,92,150);BL=(240,150,40);GLOVE=(244,176,48);LENS=(244,110,40)
# Xiamen marathon 2018 (RunCN 10), from his selfies and the race photos. day = dark varsity jacket and the brown strap of his bag; coat = thin lilac raincoat over the race shirt;
# race = black Arsenal shirt with red trim, black visor with a red edge, yellow lenses in white frames, long black tights, yellow ankle tapes, black shoes
OUTFIT='race';GOLD=(246,70,84);BAND=(30,32,40);VISOR=(226,44,58);LEG=(46,48,62);CALF=False;LEN=(252,186,40);SLV=None;NUM=(70,104,190)
WEAR={'day':((34,58,54),(34,58,54),(40,42,52),0,(255,255,255)),'coat':((198,186,224),(198,186,224),(40,42,52),1,(255,255,255)),'race':((40,40,52),(40,40,52),(40,42,52),1,(255,255,255))}
g=Image.open(S+'/img/light.gif');g.seek(g.n_frames-1);wm=g.convert('RGBA').crop((0,280,280,335));wm=wm.crop(wm.getbbox())
PLAIN=False;BALL=False
def sx(v):return v*Q
def mix_(c):return tuple(round(v*.78) for v in c)
def limb(d,ps,w,fill):
    for ww,c in((w+9,OL),(w,fill)):
        q=[(x*Q,y*Q) for x,y in ps];d.line(q,fill=c,width=int(ww*Q),joint='curve');r=ww*Q/2
        for x,y in q:d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def pol(p,a,l):a=math.radians(a);return (p[0]+l*math.sin(a),p[1]+l*math.cos(a))
def frame(i,n):
    im=Image.new('RGBA',(W*Q,H*Q),(0,0,0,0));d=ImageDraw.Draw(im);p=2*math.pi*i/n
    dy=-7*abs(math.sin(p))+3;hip=(140,182+dy);sho=(150,128+dy)
    C,SL,SHOE,WORD,SK=WEAR[OUTFIT]
    def leg(ph):
        th=10+40*math.sin(ph);fl=12+78*max(0,math.cos(ph));k=pol(hip,th,38);a=pol(k,th-fl,38)
        limb(d,[hip,k,a],13,LEG if WORD else (70,74,90))
        limb(d,[pol(hip,th,4),pol(hip,th,24)],20,PT if WORD else (92,98,96))
        WORD and d.line([(x*Q,y*Q) for x,y in(pol(hip,th,22),k,pol(k,th-fl,34))],fill='white',width=int(2.4*Q),joint='curve') if 0 else None
        0 and [d.line([(x*Q,y*Q) for x,y in(pol(pol(hip,th,24+v),th+90,-2.6),pol(pol(hip,th,24+v),th+90,2.6))],fill='white',width=int(2.6*Q)) for v in(0,5)]+[d.line([(x*Q,y*Q) for x,y in(pol(pol(k,th-fl,v),th-fl+90,-2.6),pol(pol(k,th-fl,v),th-fl+90,2.6))],fill='white',width=int(2.6*Q)) for v in(2,7,12,17)]
        t=th-fl;toe=pol(a,t+90,19);heel=pol(a,t+90,-4);limb(d,[heel,toe],12,SHOE);WORD and d.line([((x+2.5*math.sin(math.radians(t)))*Q,(y+2.5*math.cos(math.radians(t)))*Q) for x,y in(heel,toe)],fill='white',width=4*Q)
    def sock(ph):
        th=10+40*math.sin(ph);k=pol(hip,th,38);t=th-12-78*max(0,math.cos(ph));WORD and (limb(d,[pol(k,t,7),pol(k,t,27)],11,(34,36,50)),limb(d,[pol(k,t,3),pol(k,t,5)],10,(62,120,206))) if CALF else WORD and limb(d,[pol(k,t,27),pol(k,t,30)],9,(226,226,60))
    def arm(ph,back):
        u=-8+42*math.sin(ph);e=pol(sho,u,28);hnd=pol(e,u+88,27)
        limb(d,[sho,e,hnd],11,SK);f=pol(e,u+88,16);WORD and SLV and limb(d,[pol(sho,u,16),e,pol(e,u+88,17)],11,SLV)
        if WORD:back or d.line([(x*Q,y*Q) for x,y in(pol(pol(e,u+88,19),u+178,4.4),pol(pol(e,u+88,19),u+178,-4.4))],fill=(52,60,76),width=int(4.4*Q));limb(d,[sho,pol(sho,u,17)],16,SL);d.line([(x*Q,y*Q) for x,y in(pol(pol(sho,u,19),u+90,6.5),pol(pol(sho,u,19),u+90,-6.5))],fill=mix_(C),width=int(3.4*Q))
        else:limb(d,[sho,e,f],16,SL)
    arm(p,True);leg(p+math.pi);sock(p+math.pi)
    # shirt
    def rr(b,r,f,o=4.5):
        b=[v*Q for v in b];d.rounded_rectangle(b,r*Q,fill=OL);k=o*Q;d.rounded_rectangle((b[0]+k,b[1]+k,b[2]-k,b[3]-k),max(1,(r-o))*Q,fill=f)
    rr((118,110+dy,174,178+dy),13,C);L=dy
    g=lambda q:[(x*Q,(y+L)*Q) for x,y in q]
    if WORD:d.polygon(g([(122.6,124),(126,132),(126,160),(122.6,172)]),fill=mix_(C))
    if WORD: # black headphones, chest mark and the number
        d.arc((130*Q,(96+L)*Q,168*Q,(124+L)*Q),0,180,fill=(34,36,46),width=int(5*Q));d.line(g([(137,135),(144,135)]),fill=GOLD,width=int(3.4*Q))
        d.line(g([(133,140),(160,140)]),fill=GOLD,width=int(3*Q));d.rounded_rectangle((132*Q,(147+L)*Q,164*Q,(167+L)*Q),2*Q,fill='white' if OUTFIT=='race' else (234,230,244));d.rectangle((134.5*Q,(152+L)*Q,161.5*Q,(162+L)*Q),fill=NUM if OUTFIT=='race' else (160,164,212))
    elif OUTFIT=='hike':d.ellipse((152*Q,(126+L)*Q,163*Q,(137+L)*Q),outline='white',width=int(2.4*Q));d.line(g([(126,114),(126,172)]),fill=(206,222,236),width=int(4*Q))
    else:
        X_='white' if OUTFIT=='whu' else (196,200,204);d.line(g([(132,142),(160,142)]),fill=X_,width=int(4*Q));d.line(g([(132,152),(152,152)]),fill=X_,width=int(4*Q));d.line(g([(126,114),(168,168)]),fill=(150,98,66),width=int(5.5*Q))
    leg(p);sock(p)
    rr((117,166+dy,172,193+dy),9,PT if WORD else (92,98,96))
    if BALL:
        b=Image.new('RGBA',(80*Q,80*Q),(0,0,0,0));bd=ImageDraw.Draw(b)
        def lens(m,f):
            import math as mm
            R=(27-m)*Q;h=(17-m)*Q;c=40*Q;bd.polygon([(c+R*mm.sin(a),c-h*mm.cos(a)*abs(mm.cos(a))**.25) for a in [2*mm.pi*z/80 for z in range(80)]],fill=f)
        lens(0,OL);lens(4,(158,82,40));c=40*Q
        for v in(-15,15):bd.line((c+v*Q,c-7*Q,c+v*Q,c+7*Q),fill='white',width=3*Q)
        bd.line((c-8*Q,c-3*Q,c+8*Q,c-3*Q),fill='white',width=2*Q+2)
        for v in(-6,0,6):bd.line((c+v*Q,c-6*Q,c+v*Q,c),fill='white',width=2*Q)
        b=b.rotate(24,Image.BICUBIC);im.alpha_composite(b,(int((172-40)*Q),int((152+dy-40)*Q)))
        e=(146,158+dy);limb(d,[sho,e,(176,162+dy)],11,SK);limb(d,[sho,(147,142+dy)],15,(16,122,70));limb(d,[(166,161+dy),(169,161+dy)],8,YL)
    else:arm(p+math.pi,False)
    # head
    hy=dy*1.15;x0,y0,x1,y1=112,34+hy,188,108+hy
    sp=[(116,46),(108,28),(122,34),(122,14),(137,28),(143,8),(154,27),(168,10),(171,29),(188,20),(185,46)]
    q=[(x*Q,(y+hy)*Q) for x,y in sp];(1) and (d.polygon(q,fill=HA),d.line(q+[q[0]],fill=HA,width=5*Q,joint='curve'))
    rr((x0,y0,x1,y1),14,SK)
    Y=lambda *v:[(u+(hy if k%2 else 0))*Q for k,u in enumerate(v)]
    if WORD: # headband, or the visor with its brim
        d.rounded_rectangle(Y(107,43,193,63),5*Q,fill=OL);d.rounded_rectangle(Y(111.5,47,188.5,59),3*Q,fill=BAND)
        if VISOR:
            d.polygon([(v*Q,(w+hy)*Q) for v,w in((166,42),(216,53),(215,64),(166,64))],fill=OL);d.polygon([(v*Q,(w+hy)*Q) for v,w in((166,47),(211,56),(211,60),(166,60))],fill=(34,36,46));d.line([(v*Q,(w+hy)*Q) for v,w in((168,58),(209,59))],fill=VISOR,width=int(3.4*Q));d.line([(v*Q,(w+hy)*Q) for v,w in((126,57),(132,49),(137,56),(142,49),(148,57))],fill=VISOR,width=int(3*Q),joint='curve')
    d.line((112*Q,(76+hy)*Q,133*Q,(76+hy)*Q),fill=OL,width=6*Q);d.line((154*Q,(76+hy)*Q,163*Q,(76+hy)*Q),fill=OL,width=5*Q)
    for cx in(144,173):
        d.rounded_rectangle(((cx-13)*Q,(67+hy)*Q,(cx+13)*Q,(88+hy)*Q),7*Q,fill=OL);d.rounded_rectangle(((cx-11)*Q,(69+hy)*Q,(cx+11)*Q,(86+hy)*Q),5.5*Q,fill='white' if WORD else (34,36,46));d.rounded_rectangle(((cx-8)*Q,(72+hy)*Q,(cx+8)*Q,(83+hy)*Q),3.5*Q,fill=LEN if WORD else (226,236,244));d.ellipse(((cx-1)*Q,(73+hy)*Q,(cx+6)*Q,(80+hy)*Q),fill=tuple(min(255,v+70) for v in LEN) if WORD else 'white')
    d.arc((153*Q,(83+hy)*Q,173*Q,(100+hy)*Q),20,160,fill=OL,width=4*Q)
    # speed lines
    for j,(x,y,l) in enumerate([] if PLAIN else [(40,92,34),(24,140,46),(48,206,30)]):
        o=((i*9+j*17)%30);d.line(((x-o*.6)*Q,y*Q,(x-o*.6+l)*Q,y*Q),fill=(DK,GR,BL)[j],width=6*Q)
    im=im.resize((W,H),Image.LANCZOS)
    w=wm.resize((212,round(212*wm.height/wm.width)),Image.LANCZOS);c=Image.new('RGBA',w.size,(30,110,200,255));c.putalpha(w.getchannel('A'));PLAIN or im.alpha_composite(c,(44,290))
    # white sticker edge, invisible on white and crisp on black
    a=im.getchannel('A').point(lambda v:255 if v>90 else 0);e=a.filter(ImageFilter.MaxFilter(9))
    out=Image.new('RGBA',im.size,(255,255,255,0));out.paste((255,255,255,255),(0,0),e);out.alpha_composite(im);out.putalpha(e);return out
n=12;fr=[frame(i,n) for i in range(n)]
def pal(f):
    q=f.convert('RGB').quantize(255,method=Image.Quantize.MEDIANCUT,dither=0);q.paste(255,mask=f.getchannel('A').point(lambda v:0 if v else 255));q.info['transparency']=255;return q
ps=[pal(f) for f in fr]
ps[0].save(O+'/runner.gif',save_all=True,append_images=ps[1:],duration=60,loop=0,transparency=255,disposal=2)
fr[2].save(O+'/runner-still.png')
c=Image.new('RGB',(1500,760),'white');c.paste('#191919',(0,380,1500,760));t=Image.open(O+'/runner.gif')
for j in range(5):
    t.seek([0,2,4,6,9][j]);m=t.convert('RGBA')
    for r in(0,380):c.paste(m,(j*300,r+10),m)
c.save(S+'/intro-mn.png');print(os.path.getsize(O+'/runner.gif'),t.n_frames)

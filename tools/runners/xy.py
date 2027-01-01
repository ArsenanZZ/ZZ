import math,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
S=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1];Q=4;W,H=300,360
OL=(28,32,48);SH=(28,92,150);SK=(255,255,255);PT=(24,24,30);GR=(246,92,92);HA=(30,30,34)
DK=(28,92,150);BL=(240,150,40);GLOVE=(244,176,48);LENS=(244,110,40)
# Xiangyang Marathon 2025, from his own and the official photos. wed = red wedding jacket with gold embroidery and a long red skirt (two weeks before); blue = blue jacket, black trousers, sunglasses in the rain;
# race = yellow shirt with a blue collar, blue paisley headband, white-framed sunglasses, green wristbands, red number on the shorts; late = the same with the energy-gel stain
OUTFIT='race'
YEL=(250,214,28);COL=(34,84,196);WAD=(38,84,190);SHO=(40,60,104);RED=(206,30,44);GRN=(24,136,96)
WEAR={'wed':(RED,RED,(34,34,42),0),'blue':(WAD,WAD,(60,68,86),0),'race':(YEL,YEL,SHO,1),'late':(YEL,YEL,SHO,1)}
g=Image.open(S+'/img/light.gif');g.seek(g.n_frames-1);wm=g.convert('RGBA').crop((0,280,280,335));wm=wm.crop(wm.getbbox())
PLAIN=False;BALL=False
def sx(v):return v*Q
def limb(d,ps,w,fill):
    for ww,c in((w+9,OL),(w,fill)):
        q=[(x*Q,y*Q) for x,y in ps];d.line(q,fill=c,width=int(ww*Q),joint='curve');r=ww*Q/2
        for x,y in q:d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def pol(p,a,l):a=math.radians(a);return (p[0]+l*math.sin(a),p[1]+l*math.cos(a))
def frame(i,n):
    im=Image.new('RGBA',(W*Q,H*Q),(0,0,0,0));d=ImageDraw.Draw(im);p=2*math.pi*i/n
    dy=-7*abs(math.sin(p))+3;hip=(140,182+dy);sho=(150,128+dy)
    C,SL,SHOE,WORD=WEAR[OUTFIT]
    def leg(ph):
        th=10+40*math.sin(ph);fl=12+78*max(0,math.cos(ph));k=pol(hip,th,38);a=pol(k,th-fl,38)
        limb(d,[hip,k,a],13 if WORD else 17,SK if WORD else RED if OUTFIT=='wed' else (36,38,50))
        limb(d,[pol(hip,th,4),pol(hip,th,22)],20,PT if WORD else RED if OUTFIT=='wed' else (36,38,50))
        t=th-fl;toe=pol(a,t+90,19);heel=pol(a,t+90,-4);limb(d,[heel,toe],12,SHOE);WORD and d.line([((x+2.5*math.sin(math.radians(t)))*Q,(y+2.5*math.cos(math.radians(t)))*Q) for x,y in(heel,toe)],fill=(206,236,60),width=4*Q)
    def sock(ph):
        th=10+40*math.sin(ph);k=pol(hip,th,38);t=th-12-78*max(0,math.cos(ph));WORD and limb(d,[pol(k,t,27),pol(k,t,30)],8,(40,42,54))
    def arm(ph,back):
        u=-8+42*math.sin(ph);e=pol(sho,u,28);hnd=pol(e,u+88,27)
        limb(d,[sho,e,hnd],11,SK);f=pol(e,u+88,16)
        if WORD:limb(d,[pol(e,u+88,15),pol(e,u+88,20)],11,GRN);limb(d,[sho,pol(sho,u,17)],16,SL);d.line([(x*Q,y*Q) for x,y in(pol(pol(sho,u,19),u+90,6.5),pol(pol(sho,u,19),u+90,-6.5))],fill=COL,width=int(3*Q))
        else:limb(d,[sho,e,f],16,SL)
    arm(p,True);leg(p+math.pi);sock(p+math.pi)
    # shirt
    def rr(b,r,f,o=4.5):
        b=[v*Q for v in b];d.rounded_rectangle(b,r*Q,fill=OL);k=o*Q;d.rounded_rectangle((b[0]+k,b[1]+k,b[2]-k,b[3]-k),max(1,(r-o))*Q,fill=f)
    rr((118,110+dy,174,178+dy),13,C);L=dy
    g=lambda q:[(x*Q,(y+L)*Q) for x,y in q]
    if WORD: # blue polo collar, crest, the sponsor line
        d.polygon(g([(133,114),(165,114),(158,126),(149,119),(140,126)]),fill=COL);d.ellipse((158*Q,(127+L)*Q,166*Q,(136+L)*Q),fill=(206,36,48))
        for x0,x1,y in((140,156,142),(130,164,149)):d.line(g([(x0,y),(x1,y)]),fill=(30,44,96),width=int(4*Q))
        if OUTFIT=='late':d.line(g([(150,154),(146,160),(151,165),(148,172)]),fill=(160,70,24),width=int(3.6*Q),joint='curve');d.ellipse((143*Q,(158+L)*Q,150*Q,(165+L)*Q),fill=(160,70,24))
    elif OUTFIT=='wed': # gold frogs and embroidery
        d.line(g([(149,115),(149,173)]),fill=(246,206,110),width=int(2.4*Q))
        for y in(124,138,152,166):d.line(g([(143,y),(155,y)]),fill=(246,206,110),width=int(3*Q))
        for x in(130,164):d.ellipse(((x-5)*Q,(138+L)*Q,(x+5)*Q,(150+L)*Q),outline=(246,206,110),width=int(2.4*Q))
    else:d.line(g([(149,115),(149,173)]),fill=(20,44,120),width=int(2.6*Q));d.line(g([(160,128),(166,128)]),fill='white',width=int(3*Q))
    leg(p);sock(p)
    rr((117,166+dy,172,193+dy),9,PT if WORD else RED if OUTFIT=='wed' else (36,38,50));WORD and d.rounded_rectangle((152*Q,(175+dy)*Q,166*Q,(189+dy)*Q),2*Q,fill='white');WORD and d.rectangle((152*Q,(179+dy)*Q,166*Q,(187+dy)*Q),fill=(214,48,58))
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
    if WORD: # blue paisley headband
        d.rounded_rectangle(Y(107,43,193,63),5*Q,fill=OL);d.rounded_rectangle(Y(111.5,47,188.5,59),3*Q,fill=COL)
        for x in(120,136,152,168,182):d.ellipse(Y(x-3.4,50,x+3.4,56),fill=(214,228,255))
    d.line((112*Q,(76+hy)*Q,133*Q,(76+hy)*Q),fill=OL,width=6*Q);d.line((154*Q,(76+hy)*Q,163*Q,(76+hy)*Q),fill=OL,width=5*Q)
    for cx in(144,173):
        d.rounded_rectangle(((cx-13)*Q,(67+hy)*Q,(cx+13)*Q,(88+hy)*Q),7*Q,fill=OL);d.rounded_rectangle(((cx-11)*Q,(69+hy)*Q,(cx+11)*Q,(86+hy)*Q),5.5*Q,fill='white');d.rounded_rectangle(((cx-8)*Q,(72+hy)*Q,(cx+8)*Q,(83+hy)*Q),3.5*Q,fill=(44,50,66));d.ellipse(((cx-1)*Q,(73+hy)*Q,(cx+6)*Q,(80+hy)*Q),fill=(150,166,190))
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

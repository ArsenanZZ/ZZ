import math,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1];Q=4;W,H=300,360
OL=(28,32,48);SH=(44,170,92);SK=(255,255,255);PT=(24,24,30);GR=(250,180,30);BD=(206,34,40);HA=(30,30,34);RED=(248,208,40);YL=(248,208,40)
YE=(255,255,255);BL=(50,90,190);DK=(40,42,50) # Spartans jersey: dark green, white sides, 23; navy sleeves, green visor, blue wristbands
# slanted shards like the Arsenal shirt, in shirt coordinates (56 x 68)
SHARDS=[]
F23=ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf",25*Q)
g=Image.open(S+'/img/light.gif');g.seek(g.n_frames-1);wm=g.convert('RGBA').crop((0,280,280,335));wm=wm.crop(wm.getbbox())
RED_VEST=False;VEST=(232,92,84);TEE=(34,82,170);PLAIN=False;BALL=False
def sx(v):return v*Q
def limb(d,ps,w,fill):
    for ww,c in((w+9,OL),(w,fill)):
        q=[(x*Q,y*Q) for x,y in ps];d.line(q,fill=c,width=int(ww*Q),joint='curve');r=ww*Q/2
        for x,y in q:d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def pol(p,a,l):a=math.radians(a);return (p[0]+l*math.sin(a),p[1]+l*math.cos(a))
def frame(i,n):
    im=Image.new('RGBA',(W*Q,H*Q),(0,0,0,0));d=ImageDraw.Draw(im);p=2*math.pi*i/n
    dy=-7*abs(math.sin(p))+3;hip=(140,182+dy);sho=(150,128+dy)
    def leg(ph):
        th=10+40*math.sin(ph);fl=12+78*max(0,math.cos(ph));k=pol(hip,th,38);a=pol(k,th-fl,38)
        limb(d,[hip,k,a],13,SK);limb(d,[pol(hip,th,4),pol(hip,th,24)],20,PT)
        t=th-fl;toe=pol(a,t+90,19);heel=pol(a,t+90,-4);limb(d,[pol(a,t+180,13),pol(a,t+180,6)],11,(246,246,246));limb(d,[heel,toe],13,(250,250,250));q=[(v*Q,w*Q) for v,w in(pol(a,t+90,2),pol(a,t+90,9))];d.line(q,fill=(60,170,220),width=int(5*Q))
    def arm(ph,back):
        u=-8+42*math.sin(ph);e=pol(sho,u,28);hnd=pol(e,u+88,27)
        if RED_VEST:limb(d,[sho,e,hnd],11,SK);limb(d,[sho,e,pol(e,u+88,18)],13,TEE);limb(d,[pol(e,u+88,3),pol(e,u+88,11)],13,(250,214,40))
        else:limb(d,[sho,e,hnd],11,SK);limb(d,[pol(e,u+88,2),pol(e,u+88,17)],12,(50,90,190));limb(d,[pol(e,u+88,9),pol(e,u+88,17)],12,(248,208,40));limb(d,[sho,e,pol(e,u+88,5)],15,SH)
        w=pol(e,u+88,19);limb(d,[w,pol(e,u+88,21)],8,YL if not back else RED)
    arm(p,True);leg(p+math.pi)
    # shirt
    def rr(b,r,f,o=4.5):
        b=[v*Q for v in b];d.rounded_rectangle(b,r*Q,fill=OL);k=o*Q;d.rounded_rectangle((b[0]+k,b[1]+k,b[2]-k,b[3]-k),max(1,(r-o))*Q,fill=f)
    rr((118,110+dy,174,178+dy),13,TEE if RED_VEST else SH)
    pt=Image.new('RGBA',im.size,(0,0,0,0));pd=ImageDraw.Draw(pt)
    for c,q in SHARDS:pd.polygon([((118+x)*Q,(110+dy+y)*Q) for x,y in q],fill=c+(255,))
    X=lambda v:(118+v)*Q;Y=lambda v:(110+dy+v)*Q
    if RED_VEST:
        pd.polygon([(X(a),Y(b)) for a,b in((13,0),(21,0),(24,10),(32,10),(35,0),(43,0),(45,16),(56,24),(56,70),(0,70),(0,24),(11,16))],fill=VEST)
        for q in((14,28,42,31),(17,44,39,47)):pd.rectangle((X(q[0]),Y(q[1]),X(q[2]),Y(q[3])),fill=(70,36,48))
        pd.rounded_rectangle((X(17),Y(34),X(39),Y(41)),2*Q,fill=(255,255,255))
    else:
        for q in((13,18,18,36),(24,18,29,36),(13,20,29,24),(13,28,29,32)):pd.rectangle((X(q[0]),Y(q[1]),X(q[2]),Y(q[3])),fill=(236,84,40))
        for w,c in((7,(255,255,255)),(3,(40,96,190))):pd.line([(X(12+v*1.4),Y(46+5*math.sin(v*.38))) for v in range(25)],fill=c,width=int(w*Q),joint='curve')
    mk=Image.new('L',im.size,0);ImageDraw.Draw(mk).rounded_rectangle((122.5*Q,(114.5+dy)*Q,169.5*Q,(173.5+dy)*Q),8.5*Q,fill=255)
    im.paste(pt,(0,0),Image.composite(pt.getchannel('A'),Image.new('L',im.size,0),mk))
    pass
    for yy,a,b2 in():d.line((a*Q,(yy+dy)*Q,b2*Q,(yy+dy)*Q),fill='white',width=int(3.6*Q))
    leg(p);rr((117,164+dy,173,184+dy),7,VEST);rr((117,170+dy,172,195+dy),9,PT)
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
    q=[(x*Q,(y+hy)*Q) for x,y in sp];d.polygon(q,fill=HA);d.line(q+[q[0]],fill=HA,width=5*Q,joint='curve')
    rr((x0,y0,x1,y1),14,SK)
    d.rectangle(((x0+2)*Q,(48+hy)*Q,(x1-2)*Q,(63+hy)*Q),fill=OL);d.rectangle(((x0+2)*Q,(50.5+hy)*Q,(x1-2)*Q,(60.5+hy)*Q),fill=BD);d.polygon([(v*Q,(w+hy)*Q) for v,w in((168,47),(212,56),(211,64),(168,64))],fill=OL);d.polygon([(v*Q,(w+hy)*Q) for v,w in((170,50.5),(207,58),(207,61),(170,60.5))],fill=(30,30,34))
    fl=5*math.sin(2*p);limb(d,[(x0,56+hy),(x0-17,50+hy+fl)],4,BD);limb(d,[(x0,57+hy),(x0-14,66+hy-fl)],4,BD)
    for cx in(144,173):
        d.rounded_rectangle(((cx-12)*Q,(67+hy)*Q,(cx+12)*Q,(87+hy)*Q),6*Q,fill=HA);d.rounded_rectangle(((cx-10.5)*Q,(68.5+hy)*Q,(cx+10.5)*Q,(85.5+hy)*Q),5*Q,fill=(34,36,44));d.rounded_rectangle(((cx-7.5)*Q,(71.5+hy)*Q,(cx+7.5)*Q,(82.5+hy)*Q),3*Q,fill=(244,92,30) if RED_VEST else (255,255,255));d.ellipse(((cx-1)*Q,(73+hy)*Q,(cx+6)*Q,(80+hy)*Q),fill=HA)
    d.line((156*Q,(75+hy)*Q,161*Q,(75+hy)*Q),fill=HA,width=4*Q);d.line((112*Q,(74+hy)*Q,133*Q,(74+hy)*Q),fill=HA,width=4*Q)
    d.arc((153*Q,(83+hy)*Q,173*Q,(100+hy)*Q),20,160,fill=OL,width=4*Q)
    # speed lines
    for j,(x,y,l) in enumerate([] if PLAIN else [(40,92,34),(24,140,46),(48,206,30)]):
        o=((i*9+j*17)%30);d.line(((x-o*.6)*Q,y*Q,(x-o*.6+l)*Q,y*Q),fill=(DK,GR,BL)[j],width=6*Q)
    im=im.resize((W,H),Image.LANCZOS)
    w=wm.resize((212,round(212*wm.height/wm.width)),Image.LANCZOS);c=Image.new('RGBA',w.size,((206,44,48,255) if RED_VEST else (26,110,64,255)));c.putalpha(w.getchannel('A'));PLAIN or im.alpha_composite(c,(44,290))
    # white sticker edge, invisible on white and crisp on black
    a=im.getchannel('A').point(lambda v:255 if v>90 else 0);e=a.filter(ImageFilter.MaxFilter(9))
    out=Image.new('RGBA',im.size,(255,255,255,0));out.paste((255,255,255,255),(0,0),e);out.alpha_composite(im);out.putalpha(e);return out
n=12;GREEN=[frame(i,n) for i in range(n)];RED_VEST=True;REDS=[frame(i,n) for i in range(n)];RED_VEST=False
# the green shirt, thrown off and left behind on the roadside
def shirt():
    im=Image.new('RGBA',(120*Q,100*Q),(0,0,0,0));d=ImageDraw.Draw(im);P=[(44,16),(76,16),(108,40),(98,56),(84,46),(84,86),(36,86),(36,46),(22,56),(12,40)];q=[(x*Q,y*Q) for x,y in P]
    d.polygon(q,fill=SH);d.line(q+q[:2],fill=OL,width=int(4.5*Q),joint='curve')
    for b in((48,34,53,54),(60,34,65,54),(48,37,65,41),(48,46,65,50)):d.rectangle([v*Q for v in b],fill=(236,84,40))
    for w,c in((6,(255,255,255)),(3,(40,96,190))):d.line([((41+v*1.6)*Q,(66+4*math.sin(v*.4))*Q) for v in range(25)],fill=c,width=int(w*Q),joint='curve')
    return im
TEE_=shirt();fr=[]
for t in range(60):
    g0,r0=GREEN[t%n],REDS[t%n]
    if t<24:f=g0.copy()
    elif t<29: # pulled off over the head, from the hem up
        y=[186,160,134,108,72][t-24];f=r0.copy();f.paste(g0.crop((0,0,W,y)),(0,0))
    else:f=r0.copy()
    if 24<=t<33: # Run50 turns red from left to right as the shirt comes off
        x=round(44+212*(t-23)/10);f.paste(g0.crop((x,276,W,H)),(x,276))
    k=t-28
    if 0<=k<17:
        x=96-6.4*k;y=70-9*k+1.35*k*k;m=TEE_.rotate(k*21,Image.BICUBIC,expand=True);z=.62/Q;m=m.resize((round(m.width*z),round(m.height*z)),Image.LANCZOS)
        L=Image.new('RGBA',(W,H),(0,0,0,0));L.paste(m,(round(x-m.width/2),round(y-m.height/2)))
        e=L.getchannel('A').point(lambda v:255 if v>90 else 0).filter(ImageFilter.MaxFilter(9));o=Image.new('RGBA',(W,H),(255,255,255,0));o.paste((255,255,255,255),(0,0),e);o.alpha_composite(L);o.putalpha(e);o.alpha_composite(f);f=o
    fr.append(f)
REF=Image.new('RGB',(W*3,H),'white')
for j,v in enumerate((4,36,30)):REF.paste(fr[v].convert('RGB'),(j*W,0))
for j,c in enumerate((RED,GR,SH,VEST,TEE,BD,(244,92,30),(206,44,48),(26,110,64))):REF.paste(c,(j*40,0,j*40+40,60)) # keep the clothes colours exact
REF=REF.quantize(63,method=Image.Quantize.MEDIANCUT,dither=0)
def pal(f):
    q=f.convert('RGB').quantize(palette=REF,dither=0);q.paste(255,mask=f.getchannel('A').point(lambda v:0 if v else 255));q.info['transparency']=255;return q
ps=[pal(f) for f in fr]
ps[0].save(O+'/runner.gif',save_all=True,append_images=ps[1:],duration=60,loop=0,transparency=255,disposal=2)
fr[2].save(O+'/runner-still.png')
c=Image.new('RGB',(1500,760),'white');c.paste('#191919',(0,380,1500,760));t=Image.open(O+'/runner.gif')
for j in range(5):
    t.seek([4,25,31,37,50][j]);m=t.convert('RGBA')
    for r in(0,380):c.paste(m,(j*300,r+10),m)
c.save(S+'/intro-mn.png');print(os.path.getsize(O+'/runner.gif'),t.n_frames)

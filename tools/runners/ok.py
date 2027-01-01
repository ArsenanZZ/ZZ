import math,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1];Q=4;W,H=300,360
OL=(28,32,48);SH=(38,40,48);SK=(255,255,255);PT=(30,32,40);GR=(250,180,30);BD=(36,38,46);HA=(30,30,34);RED=(248,208,40);YL=(248,208,40)
YE=(255,255,255);BL=(50,90,190);DK=(40,42,50) # Spartans jersey: dark green, white sides, 23; navy sleeves, green visor, blue wristbands
# slanted shards like the Arsenal shirt, in shirt coordinates (56 x 68)
SHARDS=[]
F23=ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf",25*Q)
g=Image.open(S+'/img/light.gif');g.seek(g.n_frames-1);wm=g.convert('RGBA').crop((0,280,280,335));wm=wm.crop(wm.getbbox())
CAPE=False;DAY=0.0;NIGHT=(24,92,84);SUN=(244,120,28);WR=(200,40,44);MASK=0.0;WIND=0;CP=(28,112,208);JB=(38,40,48);PLAIN=False;BALL=False
mix=lambda a,b,t:tuple(round(x+(y-x)*t) for x,y in zip(a,b))
GREEN,REDJ,BLK=(24,92,84),(206,28,44),(34,36,44)
def sx(v):return v*Q
def limb(d,ps,w,fill):
    for ww,c in((w+9,OL),(w,fill)):
        q=[(x*Q,y*Q) for x,y in ps];d.line(q,fill=c,width=int(ww*Q),joint='curve');r=ww*Q/2
        for x,y in q:d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def pol(p,a,l):a=math.radians(a);return (p[0]+l*math.sin(a),p[1]+l*math.cos(a))
def frame(i,n):
    global SH,JB
    SH=mix(GREEN,REDJ,DAY);JB=mix(GREEN,BLK,DAY)
    im=Image.new('RGBA',(W*Q,H*Q),(0,0,0,0));d=ImageDraw.Draw(im);p=2*math.pi*i/n
    dy=-7*abs(math.sin(p))+3;hip=(140,182+dy);sho=(150,128+dy)
    def leg(ph):
        th=10+40*math.sin(ph);fl=12+78*max(0,math.cos(ph));k=pol(hip,th,38);a=pol(k,th-fl,38)
        limb(d,[hip,k,a],13,SK);limb(d,[pol(hip,th,4),pol(hip,th,24)],20,PT)
        t=th-fl;toe=pol(a,t+90,19);heel=pol(a,t+90,-4);limb(d,[pol(a,t+180,13),pol(a,t+180,6)],11,(30,30,34));limb(d,[heel,toe],13,(176,226,40));q=[(v*Q,w*Q) for v,w in(pol(a,t+90,2),pol(a,t+90,9))];d.line(q,fill=(255,255,255),width=int(5*Q))
    def arm(ph,back):
        u=-8+42*math.sin(ph);e=pol(sho,u,28);hnd=pol(e,u+88,27)
        limb(d,[sho,e,hnd],11,SK);limb(d,[sho,e,pol(e,u+88,17)],15,JB);limb(d,[pol(e,u+88,19),pol(e,u+88,21)],11,WR if not back else (30,30,34))
    if CAPE:
        f=lambda k:7*math.sin(2*p+k);C=[(166,112+dy),(124,112+dy),(96,140+dy),(66+f(0),178+dy+f(1)*.5),(48+f(.6),214+dy+f(1.6)*.5),(76+f(1.2),222+dy),(98+f(1.8)*.7,214+dy),(118,224+dy),(150,190+dy)]
        c=[(x*Q,y*Q) for x,y in C];d.polygon(c,fill=CP);d.line(c+c[:2],fill=OL,width=int(4.5*Q),joint='curve')
        for a,b in(((118,136),(82+f(.4),206)),((126,150),(106+f(1.5)*.6,208))):d.line((a[0]*Q,(a[1]+dy)*Q,b[0]*Q,(b[1]+dy)*Q),fill=(18,80,160),width=int(3.4*Q))
    arm(p,True);leg(p+math.pi)
    # shirt
    def rr(b,r,f,o=4.5):
        b=[v*Q for v in b];d.rounded_rectangle(b,r*Q,fill=OL);k=o*Q;d.rounded_rectangle((b[0]+k,b[1]+k,b[2]-k,b[3]-k),max(1,(r-o))*Q,fill=f)
    rr((118,110+dy,174,178+dy),13,SH)
    pt=Image.new('RGBA',im.size,(0,0,0,0));pd=ImageDraw.Draw(pt)
    for c,q in SHARDS:pd.polygon([((118+x)*Q,(110+dy+y)*Q) for x,y in q],fill=c+(255,))
    X=lambda v:(118+v)*Q;Y=lambda v:(110+dy+v)*Q
    pd.line((X(31),Y(4),X(31),Y(64)),fill=mix((250,250,250),SH,min(1,DAY*2.2))+(255,),width=int(2.6*Q)) # zip fades
    t=max(0,DAY*2-1);pd.text((X(28),Y(32)),'31',font=F23,fill=mix(SH,(255,255,255),t)+(255,),anchor='mm')
    mk=Image.new('L',im.size,0);ImageDraw.Draw(mk).rounded_rectangle((122.5*Q,(114.5+dy)*Q,169.5*Q,(173.5+dy)*Q),8.5*Q,fill=255)
    im.paste(pt,(0,0),Image.composite(pt.getchannel('A'),Image.new('L',im.size,0),mk))
    pass
    for yy,a,b2 in():d.line((a*Q,(yy+dy)*Q,b2*Q,(yy+dy)*Q),fill='white',width=int(3.6*Q))
    leg(p);rr((117,170+dy,172,195+dy),9,PT);d.rectangle((143*Q,(175+dy)*Q,165*Q,(190+dy)*Q),fill=(255,255,255));d.rectangle((146*Q,(181+dy)*Q,162*Q,(185+dy)*Q),fill=(34,54,104))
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
    if CAPE: # collar of the cape, ribbon and gold medal
        limb(d,[(126,114+dy),(166,114+dy)],10,CP)
        d.line([(v*Q,(w+dy)*Q) for v,w in((140,118),(150,140),(160,118))],fill=(255,255,255),width=4*Q);d.ellipse((140*Q,(136+dy)*Q,160*Q,(156+dy)*Q),fill=OL);d.ellipse((143*Q,(139+dy)*Q,157*Q,(153+dy)*Q),fill=(248,200,50))
    # head
    hy=dy*1.15;x0,y0,x1,y1=112,34+hy,188,108+hy
    rr((x0,y0,x1,y1),14,SK)
    q=[(v*Q,(w+hy)*Q) for v,w in((160,54),(191,54),(193,66),(184,60),(178,68),(170,60),(163,66))];pass
    d.pieslice((108*Q,(16+hy)*Q,192*Q,(98+hy)*Q),180,360,fill=OL);d.pieslice((112.5*Q,(20.5+hy)*Q,187.5*Q,(93.5+hy)*Q),180,360,fill=BD);d.rectangle((108*Q,(55+hy)*Q,192*Q,(60+hy)*Q),fill=OL)
    [d.ellipse(((u-9)*Q,(v-9+hy)*Q,(u+9)*Q,(v+9+hy)*Q),fill=BD) for u,v in((118,36),(126,25),(139,18),(153,16),(166,20),(177,28),(184,39))];[d.arc(((u-6)*Q,(v-5+hy)*Q,(u+6)*Q,(v+6+hy)*Q),150,330,fill=(78,80,92),width=int(2*Q)) for u,v in((128,34),(145,27),(162,29),(175,38))];d.rectangle((112.5*Q,(43+hy)*Q,187.5*Q,(56+hy)*Q),fill=(206,28,44));limb(d,[(160,57+hy),(204,60+hy)],7,(206,28,44));None
    for cx in(144,173):
        d.rounded_rectangle(((cx-12)*Q,(67+hy)*Q,(cx+12)*Q,(87+hy)*Q),6*Q,fill=OL);d.rounded_rectangle(((cx-10.5)*Q,(68.5+hy)*Q,(cx+10.5)*Q,(85.5+hy)*Q),5*Q,fill=(255,255,255));d.rounded_rectangle(((cx-7.5)*Q,(71.5+hy)*Q,(cx+7.5)*Q,(82.5+hy)*Q),3*Q,fill=(244,92,30));d.ellipse(((cx-1)*Q,(73+hy)*Q,(cx+6)*Q,(80+hy)*Q),fill=HA)
    d.line((156*Q,(75+hy)*Q,161*Q,(75+hy)*Q),fill=HA,width=4*Q);d.line((112*Q,(74+hy)*Q,133*Q,(74+hy)*Q),fill=HA,width=4*Q)
    d.arc((153*Q,(83+hy)*Q,173*Q,(100+hy)*Q),20,160,fill=OL,width=4*Q)
    if MASK<1: # the mask slides from the nose down past the chin
        s=MASK*27;hh=24*(1-MASK*.8);yt=84+hy+s
        d.rounded_rectangle((136*Q,yt*Q,190*Q,(yt+hh)*Q),min(8,hh/2)*Q,fill=(52,56,68),outline=OL,width=int(3.4*Q));MASK<.5 and d.line((114*Q,(82+hy)*Q,137*Q,(yt+5)*Q),fill=(52,56,68),width=int(3*Q))
    # speed lines
    for j,(x,y,l) in enumerate([] if PLAIN else [(40,92,34),(24,140,46),(48,206,30)]):
        o=((i*9+j*17)%30);d.line(((x-o*.6)*Q,y*Q,(x-o*.6+l)*Q,y*Q),fill=tuple(round(a+(b-a)*DAY) for a,b in zip((NIGHT,(196,140,70),(120,130,90))[j],(SUN,(250,190,50),(226,58,40))[j])),width=6*Q)
    if not PLAIN: # leaves fall, then the noon sun grows
        for j in range(3):
            q_=max(0,1-DAY*1.7);v=((T/60*2+j/3)%1);lx=22+j*30+9*math.sin(v*7+j);ly=20+v*96;z=11*q_*min(1,v*6,(1-v)*6);an=v*6+j*2
            if z>1.5:
                pts=[(lx+z*math.cos(an+th)*(1.25 if k_%2==0 else .55),ly+z*math.sin(an+th)*(1.25 if k_%2==0 else .55)) for k_,th in enumerate([2*math.pi*k_/10 for k_ in range(10)])]
                d.polygon([(u_*Q,w_*Q) for u_,w_ in pts],fill=((206,104,34),(184,70,34),(222,158,50))[j]);d.line((lx*Q,ly*Q,(lx-z*1.7*math.cos(an))*Q,(ly-z*1.7*math.sin(an))*Q),fill=(150,80,34),width=int(2.4*Q))
        s=max(0,DAY*1.6-.6)*17;x,y=54,54
        if s>1:
            for v in range(8):
                g_=math.radians(v*45+4*i);d.line(((x+math.sin(g_)*s*1.3)*Q,(y+math.cos(g_)*s*1.3)*Q,(x+math.sin(g_)*s*1.8)*Q,(y+math.cos(g_)*s*1.8)*Q),fill=SUN,width=int(4*Q))
            d.ellipse(((x-s)*Q,(y-s)*Q,(x+s)*Q,(y+s)*Q),fill=SUN)
    im=im.resize((W,H),Image.LANCZOS)
    w=wm.resize((212,round(212*wm.height/wm.width)),Image.LANCZOS);c=Image.new('RGBA',w.size,tuple(round(a+(b-a)*DAY) for a,b in zip(NIGHT,(206,28,44)))+(255,));c.putalpha(w.getchannel('A'));PLAIN or im.alpha_composite(c,(44,290))
    # white sticker edge, invisible on white and crisp on black
    a=im.getchannel('A').point(lambda v:255 if v>90 else 0);e=a.filter(ImageFilter.MaxFilter(9))
    out=Image.new('RGBA',im.size,(255,255,255,0));out.paste((255,255,255,255),(0,0),e);out.alpha_composite(im);out.putalpha(e);return out
T=0;n=12;fr=[]
for t in range(60):
    DAY=min(1,max(0,(t-14)/24));MASK=1;T=t;fr.append(frame(t%n,n))
REF=Image.new('RGB',(W*3,H),'white')
for j,v in enumerate((4,50,26)):REF.paste(fr[v].convert('RGB'),(j*W,0))
for j,c in enumerate((NIGHT,(206,28,44),(176,226,40),GREEN,BD,(244,92,30),(206,42,46),(206,104,34),(226,58,40),(222,158,50),(52,56,68),(255,255,255))):REF.paste(c,(j*40,0,j*40+40,60)) # keep the clothes colours exact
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

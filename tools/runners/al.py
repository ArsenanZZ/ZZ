import math,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1];Q=4;W,H=300,360
OL=(28,32,48);SH=(28,92,150);SK=(255,255,255);PT=(24,24,30);GR=(246,92,92);HA=(30,30,34)
DK=(28,92,150);BL=(240,150,40);GLOVE=(244,176,48);LENS=(244,110,40)
# Arsenal ocean-blue jersey over teal sleeves, black tights, coral shoes, orange gloves, pale-blue patterned headband, white glasses with orange lenses
# OUTFIT: sat = the black-and-green jacket of the day before, coat = flowered north-east coat, sweater = blue cardigan, jersey = the last one
OUTFIT='jersey'
SHARDS=[((58,40,104),[(x,y),(x+9,y-4),(x+16,y+1),(x+12,y+8),(x+3,y+7)]) for x,y in((2,12),(30,10),(16,24),(38,28),(2,38),(24,42),(40,48),(8,54))]+[((70,196,206),[(x,y),(x+7,y-3),(x+10,y+2),(x+4,y+5)]) for x,y in((18,10),(44,18),(5,28),(28,33),(14,46),(33,56))]
FLOWERS=[((226,52,76),8,16),((250,190,60),22,11),((236,92,140),38,18),((240,240,244),14,31),((226,52,76),31,34),((250,190,60),46,36),((236,92,140),8,46),((226,52,76),22,52),((240,240,244),39,52)]
def flower(d,x,y,c,r):
    for q in range(5):a=q*2*math.pi/5;u,v=x+r*.75*math.sin(a),y-r*.75*math.cos(a);d.ellipse(((u-r*.55)*Q,(v-r*.55)*Q,(u+r*.55)*Q,(v+r*.55)*Q),fill=c)
    d.ellipse(((x-r*.35)*Q,(y-r*.35)*Q,(x+r*.35)*Q,(y+r*.35)*Q),fill=(60,140,84))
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
    def leg(ph):
        th=10+40*math.sin(ph);fl=12+78*max(0,math.cos(ph));k=pol(hip,th,38);a=pol(k,th-fl,38)
        limb(d,[hip,k,a],13,PT);limb(d,[pol(hip,th,4),pol(hip,th,24)],20,PT)
        t=th-fl;toe=pol(a,t+90,19);heel=pol(a,t+90,-4);limb(d,[heel,toe],12,(52,54,62) if OUTFIT=='sat' else GR)
    def arm(ph,back):
        u=-8+42*math.sin(ph);e=pol(sho,u,28);hnd=pol(e,u+88,27)
        limb(d,[sho,e,hnd],11,SK if OUTFIT=='sat' else GLOVE);f=pol(e,u+88,16)
        if OUTFIT=='jersey':limb(d,[sho,e,f],12,(84,176,168));limb(d,[sho,pol(sho,u,15)],15,(58,40,104))
        else:limb(d,[sho,e,f],15,{'sat':(28,116,84),'coat':(30,30,38),'sweater':(66,82,140)}[OUTFIT])
        if OUTFIT=='coat':
            for v,c in((8,(226,52,76)),(22,(250,190,60))):w=pol(sho,u,v);flower(d,w[0],w[1],c,4.6)
            w=pol(e,u+88,9);flower(d,w[0],w[1],(236,92,140),4.6)
    arm(p,True);leg(p+math.pi)
    # shirt
    def rr(b,r,f,o=4.5):
        b=[v*Q for v in b];d.rounded_rectangle(b,r*Q,fill=OL);k=o*Q;d.rounded_rectangle((b[0]+k,b[1]+k,b[2]-k,b[3]-k),max(1,(r-o))*Q,fill=f)
    rr((118,110+dy,174,178+dy),13,SH)
    L=dy
    if OUTFIT=='jersey':
        pt=Image.new('RGBA',im.size,(0,0,0,0));pd=ImageDraw.Draw(pt)
        for c,q in SHARDS:pd.polygon([((118+x)*Q,(110+L+y)*Q) for x,y in q],fill=c+(255,))
        mk=Image.new('L',im.size,0);ImageDraw.Draw(mk).rounded_rectangle((122.5*Q,(114.5+L)*Q,169.5*Q,(173.5+L)*Q),8.5*Q,fill=255);im.paste(pt,(0,0),Image.composite(pt.getchannel('A'),Image.new('L',im.size,0),mk))
        d.rounded_rectangle((157*Q,(126+L)*Q,165*Q,(136+L)*Q),2.5*Q,fill=(190,244,240))
    leg(p);rr((117,166+dy,172,193+dy),9,PT)
    if OUTFIT!='jersey':
        C={'sat':(30,32,40),'coat':(30,30,38),'sweater':(66,82,140)}[OUTFIT];b=(116,109+dy,176,(183 if OUTFIT!='coat' else 189)+dy);rr(b,14,C)
        if OUTFIT=='sat':d.rounded_rectangle((147*Q,(113.5+dy)*Q,171.5*Q,(178.5+dy)*Q),9*Q,fill=(28,116,84));d.line((147*Q,(114+dy)*Q,147*Q,(178+dy)*Q),fill='white',width=int(2.6*Q))
        if OUTFIT=='coat':
            for c,x,y in FLOWERS:flower(d,120+x,112+dy+y*1.25,c,6.2)
        if OUTFIT=='sweater':
            d.line((158*Q,(114+dy)*Q,158*Q,(178+dy)*Q),fill=(40,52,100),width=int(2.6*Q))
            for y in(124,138,152,166):d.ellipse((160.5*Q,(y+dy)*Q,165.5*Q,(y+5+dy)*Q),fill=(226,232,244))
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
    if OUTFIT!='sat':
        d.rectangle(((x0+1)*Q,(44+hy)*Q,(x1-1)*Q,(65+hy)*Q),fill=OL);d.rectangle(((x0+3)*Q,(47+hy)*Q,(x1-3)*Q,(62+hy)*Q),fill=(150,196,232))
        for x,y,w in((118,50,11),(135,55,13),(152,49.5,10),(168,55,12)):d.rounded_rectangle((x*Q,(y+hy)*Q,(x+w)*Q,(y+3.6+hy)*Q),1.8*Q,fill=(236,246,252) if w%2 else (88,140,200))
    d.line((112*Q,(76+hy)*Q,133*Q,(76+hy)*Q),fill=OL,width=6*Q);d.line((114*Q,(76+hy)*Q,133*Q,(76+hy)*Q),fill='white',width=int(2.4*Q));d.line((154*Q,(76+hy)*Q,163*Q,(76+hy)*Q),fill=OL,width=5*Q)
    for cx in(144,173):
        d.rounded_rectangle(((cx-13)*Q,(67+hy)*Q,(cx+13)*Q,(88+hy)*Q),7*Q,fill=OL);d.rounded_rectangle(((cx-11)*Q,(69+hy)*Q,(cx+11)*Q,(86+hy)*Q),5.5*Q,fill='white');d.rounded_rectangle(((cx-8)*Q,(72+hy)*Q,(cx+8)*Q,(83+hy)*Q),3.5*Q,fill=(214,222,230) if OUTFIT=='sat' else LENS);d.ellipse(((cx-1)*Q,(73+hy)*Q,(cx+6)*Q,(80+hy)*Q),fill=HA)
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

import math,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
S=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1];Q=4;W,H=300,360
OL=(28,32,48);SH=(28,92,150);SK=(255,255,255);PT=(24,24,30);GR=(246,92,92);HA=(30,30,34)
DK=(28,92,150);BL=(240,150,40);GLOVE=(244,176,48);LENS=(244,110,40)
# Kansas 2025, from his own photos. trip = teal jacket and green patterned headband of the evening before; start = blue patterned Arsenal shirt, black visor over a blue headband, clear glasses;
# race = the same with the glasses dark in the sun; after = the orange race T-shirt, bare hair, long black trousers. Black shorts, lime shoes in the race
OUTFIT='race'
BLUE=(38,116,216);DEEP=(22,52,128);TEAL=(44,134,140);GREEN=(96,190,70);ORG=(246,84,30);LIME=(170,240,90);WHT=(226,230,236);BAND=(36,78,222);BLK=(38,40,50)
WEAR={'trip':(TEAL,TEAL,WHT,None),'after':(ORG,ORG,WHT,None),'start':(BLUE,BLUE,LIME,1),'race':(BLUE,BLUE,LIME,1)}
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
        limb(d,[hip,k,a],13,(44,46,58) if OUTFIT=='after' else SK)
        limb(d,[pol(hip,th,4),pol(hip,th,22)],20,PT)
        t=th-fl;toe=pol(a,t+90,19);heel=pol(a,t+90,-4);limb(d,[heel,toe],12,SHOE)
    def arm(ph,back):
        u=-8+42*math.sin(ph);e=pol(sho,u,28);hnd=pol(e,u+88,27)
        limb(d,[sho,e,hnd],11,SK);f=pol(e,u+88,16)
        if OUTFIT=='trip':limb(d,[sho,e,f],16,SL)
        else:
            limb(d,[sho,pol(sho,u,13)],15,SL)
    arm(p,True);leg(p+math.pi)
    # shirt
    def rr(b,r,f,o=4.5):
        b=[v*Q for v in b];d.rounded_rectangle(b,r*Q,fill=OL);k=o*Q;d.rounded_rectangle((b[0]+k,b[1]+k,b[2]-k,b[3]-k),max(1,(r-o))*Q,fill=f)
    rr((118,110+dy,174,178+dy),13,C);L=dy
    if WORD: # dark graffiti letters all over, white shoulder stripes, badge and sponsor
        for a,b,c,e in((124,136,132,150),(127,158,136,168),(160,132,168,144),(154,158,165,170),(140,160,146,171),(136,124,143,132)):d.line((a*Q,(b+L)*Q,c*Q,(e+L)*Q),fill=DEEP,width=int(3.4*Q))
        for a,b,c,e in((132,137,125,146),(168,150,160,156),(150,170,145,160)):d.line((a*Q,(b+L)*Q,c*Q,(e+L)*Q),fill=DEEP,width=int(2.6*Q))
        d.rounded_rectangle((138*Q,(114.5+L)*Q,163*Q,(119+L)*Q),2*Q,fill=DEEP)
        for y in(121,125.5,130):d.line((123.5*Q,(y+L)*Q,133*Q,(y+L-2)*Q),fill='white',width=int(2*Q))
        d.ellipse((158*Q,(123+L)*Q,165*Q,(130+L)*Q),fill='white');d.rounded_rectangle((137*Q,(140+L)*Q,167*Q,(146+L)*Q),2.5*Q,fill='white');d.rounded_rectangle((143*Q,(149+L)*Q,161*Q,(152.5+L)*Q),1.6*Q,fill='white')
    elif OUTFIT=='trip': # open track jacket: white zip and three stripes at the shoulder
        d.line((149*Q,(115+L)*Q,149*Q,(173+L)*Q),fill=(206,232,232),width=int(2.6*Q))
        for y in(122,127,132):d.line((126*Q,(y+L)*Q,138*Q,(y+L)*Q),fill=(206,232,232),width=int(2*Q))
    else: # the dark round print of the race T-shirt
        d.pieslice((134*Q,(126+L)*Q,168*Q,(160+L)*Q),180,360,fill=(70,26,26));d.rounded_rectangle((132*Q,(143+L)*Q,170*Q,(155+L)*Q),2*Q,fill=(70,26,26))
        for x in(142,151,160):d.line((x*Q,(131+L)*Q,x*Q,(139+L)*Q),fill=ORG,width=int(3*Q))
        d.rounded_rectangle((137*Q,(147+L)*Q,165*Q,(151+L)*Q),1.5*Q,fill=ORG)
    leg(p);rr((117,166+dy,172,193+dy),9,(44,46,58) if OUTFIT=='after' else PT)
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
    Y=lambda *v:[(u+(hy if k%2 else 0))*Q for k,u in enumerate(v)]
    if WORD: # black visor above a blue headband, the hair stays out of the top
        d.rounded_rectangle(Y(107,40,193,65),6*Q,fill=OL);d.rounded_rectangle(Y(111.5,44.5,188.5,53),2.5*Q,fill=(58,62,76));d.rounded_rectangle(Y(111.5,53.5,188.5,61),2.5*Q,fill=BAND)
        d.rounded_rectangle(Y(160,42,228,56),6.5*Q,fill=OL);d.rounded_rectangle(Y(163,46,224,52),3*Q,fill=(58,62,76))
    elif OUTFIT=='trip': # green patterned headband
        d.rounded_rectangle(Y(107,42,193,65),6*Q,fill=OL);d.rounded_rectangle(Y(111.5,46.5,188.5,60.5),3*Q,fill=GREEN)
        for x in(118,133,148,163,178):d.ellipse(Y(x,50,x+7,57),fill=(28,84,40))
    else: # fringe
        d.polygon([(a*Q,(b+hy)*Q) for a,b in((114,40),(186,40),(184,56),(172,50),(162,60),(150,51),(138,61),(128,52),(117,62))],fill=HA)
    d.line((112*Q,(76+hy)*Q,133*Q,(76+hy)*Q),fill=OL,width=6*Q);d.line((114*Q,(76+hy)*Q,133*Q,(76+hy)*Q),fill='white',width=int(2.4*Q));d.line((154*Q,(76+hy)*Q,163*Q,(76+hy)*Q),fill=OL,width=5*Q)
    for cx in(144,173):
        d.rounded_rectangle(((cx-13)*Q,(67+hy)*Q,(cx+13)*Q,(88+hy)*Q),7*Q,fill=OL);d.rounded_rectangle(((cx-11)*Q,(69+hy)*Q,(cx+11)*Q,(86+hy)*Q),5.5*Q,fill=(60,64,80) if OUTFIT=='race' else 'white');d.rounded_rectangle(((cx-8)*Q,(72+hy)*Q,(cx+8)*Q,(83+hy)*Q),3.5*Q,fill=(46,50,66) if OUTFIT=='race' else (225,236,244));d.ellipse(((cx-1)*Q,(73+hy)*Q,(cx+6)*Q,(80+hy)*Q),fill=(206,218,236) if OUTFIT=='race' else HA)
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

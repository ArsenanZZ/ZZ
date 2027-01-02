import math,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
S=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1];Q=4;W,H=300,360
OL=(28,32,48);SH=(28,92,150);SK=(255,255,255);PT=(24,24,30);GR=(246,92,92);HA=(30,30,34)
DK=(28,92,150);BL=(240,150,40);GLOVE=(244,176,48);LENS=(244,110,40)
# Guiyang marathon 2018 (RunCN), from his selfies and the race photos. night = white patterned T-shirt at Jiaxiu Tower, day = the same with the yellow cap, race = green and white zigzag football shirt
# with black and white sleeves, black shorts, yellow cap, blue mirror lenses; bare = the cap carried in his hand later on; cave = pink-red T-shirt at Wang Yangming's cave, peak = orange T-shirt and dark glasses on Fanjing mountain
OUTFIT='race'
GRN,WHT=(36,160,96),(240,246,240);RACE=lambda:OUTFIT in('race','bare')
WEAR={'night':((244,245,246),(244,245,246),(48,50,60),None),'day':((244,245,246),(244,245,246),(48,50,60),None),'cave':((214,48,86),(214,48,86),(48,50,60),None),'peak':((246,138,58),(246,138,58),(48,50,60),None),'race':(WHT,WHT,(44,46,58),1),'bare':(WHT,WHT,(44,46,58),1)}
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
        limb(d,[hip,k,a],13,SK if RACE() else (62,66,82));RACE() and limb(d,[pol(k,th-fl,27),pol(k,th-fl,31)],9,(236,238,242))
        limb(d,[pol(hip,th,4),pol(hip,th,24)],20,PT if RACE() else (62,66,82))
        t=th-fl;toe=pol(a,t+90,19);heel=pol(a,t+90,-4);limb(d,[heel,toe],12,SHOE)
    def arm(ph,back):
        u=-8+42*math.sin(ph);e=pol(sho,u,28);hnd=pol(e,u+88,27)
        limb(d,[sho,e,hnd],11,SK);f=pol(e,u+88,16)
        limb(d,[pol(e,u+88,15),pol(e,u+88,18)],11,(40,46,60));limb(d,[sho,pol(sho,u,17)],16,SL)
        if RACE(): # black zigzags round the white sleeve
            for v in(5,12):q=[pol(sho,u,v+z_) for z_ in(0,)];x_,y_=q[0];m_=math.radians(u);ax,ay=math.cos(m_),-math.sin(m_);d.line([((x_+ax*w_+math.sin(m_)*h_)*Q,(y_+ay*w_+math.cos(m_)*h_)*Q) for w_,h_ in((-8,0),(-4,4),(0,0),(4,4),(8,0))],fill=(34,38,50),width=int(3.2*Q),joint='curve')
    arm(p,True);leg(p+math.pi)
    # shirt
    def rr(b,r,f,o=4.5):
        b=[v*Q for v in b];d.rounded_rectangle(b,r*Q,fill=OL);k=o*Q;d.rounded_rectangle((b[0]+k,b[1]+k,b[2]-k,b[3]-k),max(1,(r-o))*Q,fill=f)
    rr((118,110+dy,174,178+dy),13,C);L=dy
    if WORD: # green zigzag stripes on white, green badge, the red number
        for y in range(118,178,11):
            z_=[(x*Q,(y+L+(5 if k%2 else -2))*Q) for k,x in enumerate(range(123,172,8))];d.line(z_,fill=GRN,width=int(5*Q),joint='curve')
        d.ellipse((158*Q,(122+L)*Q,167*Q,(131+L)*Q),fill=(20,96,60));d.rounded_rectangle((130*Q,(148+L)*Q,165*Q,(168+L)*Q),2*Q,fill=(252,244,242));d.rectangle((130*Q,(149+L)*Q,165*Q,(153+L)*Q),fill=(216,58,60));d.line((135*Q,(160.5+L)*Q,160*Q,(160.5+L)*Q),fill=(206,46,50),width=int(4*Q))
    else: # backpack strap and the print of the shirt
        d.line((128*Q,(115+L)*Q,128*Q,(173+L)*Q),fill=(54,58,70),width=5*Q)
        if OUTFIT in('day','night'): # loose blue brush marks
            for x,y,a_ in((140,126,3),(156,134,-4),(144,146,4),(160,152,3),(138,162,-3),(154,167,4)):d.line(((x-a_)*Q,(y-4+L)*Q,(x+a_)*Q,(y+4+L)*Q),fill=(70,92,140),width=int(4*Q))
    leg(p);rr((117,166+dy,172,193+dy),9,PT if RACE() else (62,66,82))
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
    if OUTFIT not in('night','bare'):
        B1=WB=(250,206,64);d.rectangle(Y(104,0,196,46),fill=(0,0,0,0)) # the hair goes under the cap
        if 0:d.rounded_rectangle(Y(76,46,126,60),6.5*Q,fill=OL);d.rounded_rectangle(Y(80,50,122,56),3*Q,fill=B1)
        d.pieslice(Y(108,8,192,106),180,360,fill=OL);d.pieslice(Y(112.5,12.5,187.5,98),180,360,fill=B1);d.pieslice(Y(112.5,12.5,187.5,98),180,236,fill=(40,46,72));d.rounded_rectangle(Y(108,48,192,61),3*Q,fill=OL)
        if 0:
            d.pieslice(Y(152,34,180,64),180,360,fill=OL);d.pieslice(Y(155,37,177,61),180,360,fill=HA);d.rounded_rectangle(Y(112.5,50,187.5,57),2*Q,fill=B1)
        else:
            d.rounded_rectangle(Y(112.5,50,187.5,57),2*Q,fill=B1);d.rounded_rectangle(Y(160,46,226,60),6.5*Q,fill=OL);d.rounded_rectangle(Y(164,50,222,56),3*Q,fill=B1)
    d.line((112*Q,(76+hy)*Q,133*Q,(76+hy)*Q),fill=OL,width=6*Q);d.line((154*Q,(76+hy)*Q,163*Q,(76+hy)*Q),fill=OL,width=5*Q)
    for cx in(144,173):
        d.rounded_rectangle(((cx-13)*Q,(67+hy)*Q,(cx+13)*Q,(88+hy)*Q),7*Q,fill=OL);d.rounded_rectangle(((cx-11)*Q,(69+hy)*Q,(cx+11)*Q,(86+hy)*Q),5.5*Q,fill=(30,32,42));d.rounded_rectangle(((cx-8)*Q,(72+hy)*Q,(cx+8)*Q,(83+hy)*Q),3.5*Q,fill=(34,150,214) if RACE() else (74,62,66) if OUTFIT=='peak' else (255,255,255));d.ellipse(((cx-1)*Q,(73+hy)*Q,(cx+6)*Q,(80+hy)*Q),fill=(170,232,246) if RACE() else (150,132,130) if OUTFIT=='peak' else HA)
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

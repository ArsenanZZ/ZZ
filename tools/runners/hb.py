import math,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
S=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1];Q=4;W,H=300,360
OL=(28,32,48);SH=(28,92,150);SK=(255,255,255);PT=(24,24,30);GR=(246,92,92);HA=(30,30,34)
DK=(28,92,150);BL=(240,150,40);GLOVE=(244,176,48);LENS=(244,110,40)
# Harbin 2026, from his own photos. teal = teal jacket and cap (arrival), home = the same jacket without the cap (after the race); blue = blue event tee with the ice-crack pattern, white cap;
# race = purple Harbin football shirt, teal cap, red-and-blue web sleeves, blue gaiter; late = same shirt, teal headband and sunglasses, sleeves rolled to the wrists
OUTFIT='race'
SHO=(52,58,74);RED=(176,28,48);PUR=(124,78,206);TEAL=(22,142,150);EVT=(40,126,214);WEB=(44,88,184)
WEAR={'teal':(TEAL,TEAL,SHO,(236,238,242)),'home':(TEAL,TEAL,SHO,None),'blue':(EVT,EVT,SHO,(236,238,242)),'race':(PUR,PUR,SHO,(40,150,170)),'late':(PUR,PUR,SHO,None)}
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
        limb(d,[hip,k,a],13,SK)
        limb(d,[pol(hip,th,4),pol(hip,th,24)],20,PT)
        t=th-fl;toe=pol(a,t+90,19);heel=pol(a,t+90,-4);
        if OUTFIT in('race','late'):limb(d,[pol(k,th-fl,27),pol(k,th-fl,32)],12,(240,120,44))
        limb(d,[heel,toe],12,SHOE)
    def arm(ph,back):
        u=-8+42*math.sin(ph);e=pol(sho,u,28);hnd=pol(e,u+88,27)
        limb(d,[sho,e,hnd],11,SK if OUTFIT!='night' else SK);f=pol(e,u+88,16)
        if OUTFIT in('teal','home'):limb(d,[sho,e,pol(e,u+88,18)],12,C)
        if OUTFIT=='race': # web sleeves: red to the elbow, blue below
            limb(d,[sho,e,pol(e,u+88,18)],12,WEB);d.line([(x*Q,y*Q) for x,y in(pol(sho,u,16),e)],fill=(216,50,60),width=12*Q)
            for v in(5,11):d.line([(x*Q,y*Q) for x,y in(pol(pol(e,u+88,v),u+178,5),pol(pol(e,u+88,v),u+178,-5))],fill=(20,40,96),width=int(1.6*Q))
        if OUTFIT=='late':limb(d,[pol(e,u+88,11),pol(e,u+88,18)],12,WEB)
        t=pol(sho,u,15);limb(d,[sho,t],15,SL)
    arm(p,True);leg(p+math.pi)
    # shirt
    def rr(b,r,f,o=4.5):
        b=[v*Q for v in b];d.rounded_rectangle(b,r*Q,fill=OL);k=o*Q;d.rounded_rectangle((b[0]+k,b[1]+k,b[2]-k,b[3]-k),max(1,(r-o))*Q,fill=f)
    rr((118,110+dy,174,178+dy),13,C);L=dy
    if OUTFIT in('race','late'): # gaiter, white strokes all over the shirt, red race number
        d.rectangle((134*Q,(112+L)*Q,160*Q,(119+L)*Q),fill=(60,130,214))
        for x,y,x2,y2 in((126,122,134,132),(168,122,158,130),(125,140,133,136),(168,140,160,144),(128,164,136,158),(166,166,158,158)):d.line((x*Q,(y+L)*Q,x2*Q,(y2+L)*Q),fill=(196,172,250),width=int(2*Q))
        for x in(139,146,153):d.rectangle((x*Q-2*Q,(133+L)*Q,x*Q+2.4*Q,(139+L)*Q),fill='white')
        d.rounded_rectangle((131*Q,(147+L)*Q,161*Q,(162+L)*Q),2*Q,fill='white');d.rectangle((131*Q,(148+L)*Q,161*Q,(157+L)*Q),fill=(206,36,50))
    elif OUTFIT in('teal','home'):d.line((146*Q,(115+L)*Q,146*Q,(173+L)*Q),fill=(240,96,56),width=int(2.4*Q))
    else: # cracked river ice
        for q_ in(((124,128),(136,134),(132,148),(144,156)),((136,134),(152,128),(166,136)),((144,156),(160,152),(168,162)),((132,148),(125,158))):d.line([(x*Q,(y+L)*Q) for x,y in q_],fill=(150,208,255),width=int(1.8*Q))
    leg(p)
    rr((117,166+dy,172,193+dy),9,PT)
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
    if OUTFIT=='late': # teal headband, hair above
        d.rounded_rectangle(Y(107,44,193,62),5*Q,fill=OL);d.rounded_rectangle(Y(111.5,48,188.5,58),3*Q,fill=(44,176,196))
        for x in(122,142,162,180):d.ellipse(Y(x-3,50,x+3,56),fill=(190,240,246))
    elif OUTFIT=='home':pass
    else: # cap, peak forward; the race cap has a red edge
        d.rectangle(Y(104,0,196,46),fill=(0,0,0,0));PK={'race':(36,48,92),'teal':(214,44,62),'blue':(214,44,62)}.get(OUTFIT,WORD)
        d.pieslice(Y(108,8,192,106),180,360,fill=OL);d.pieslice(Y(112.5,12.5,187.5,98),180,360,fill=WORD);d.rounded_rectangle(Y(108,48,192,61),3*Q,fill=OL);d.rounded_rectangle(Y(112.5,50,187.5,57),2*Q,fill=WORD);d.rounded_rectangle(Y(172,47,222,61),6.5*Q,fill=OL);d.rounded_rectangle(Y(174,51,218,57),3*Q,fill=PK)
    d.line((112*Q,(76+hy)*Q,133*Q,(76+hy)*Q),fill=OL,width=6*Q);d.line((154*Q,(76+hy)*Q,163*Q,(76+hy)*Q),fill=OL,width=5*Q)
    for cx in(144,173):
        d.rounded_rectangle(((cx-13)*Q,(67+hy)*Q,(cx+13)*Q,(88+hy)*Q),7*Q,fill=OL);d.rounded_rectangle(((cx-11)*Q,(69+hy)*Q,(cx+11)*Q,(86+hy)*Q),5.5*Q,fill=OL);d.rounded_rectangle(((cx-8.5)*Q,(72+hy)*Q,(cx+8)*Q,(83+hy)*Q),3.5*Q,fill=(96,112,150) if OUTFIT=='late' else 'white');d.ellipse(((cx-1)*Q,(73+hy)*Q,(cx+6)*Q,(80+hy)*Q),fill=HA)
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

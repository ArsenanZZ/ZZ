import math,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
S=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1];Q=4;W,H=300,360
OL=(28,32,48);SH=(28,92,150);SK=(255,255,255);PT=(24,24,30);GR=(246,92,92);HA=(30,30,34)
DK=(28,92,150);BL=(240,150,40);GLOVE=(244,176,48);LENS=(244,110,40)
# Harbin marathon 2018, from his own and the race photos. trip = floral shirt over blue, red cap, black round glasses; race = blue WHU running-group shirt, red scarf of the race pack,
# navy cap with a red peak, orange lenses, red number, black shorts with a purple side, black shoes, blue wristband; gym = dark grey shirt in the spinning room, no cap
OUTFIT='race';GOLD=(255,255,255);VISOR=None;CALF=False;LEN=(244,140,40);SLV=None;NUM=(214,40,44);CAPS={'trip':((190,30,52),(190,30,52)),'race':((34,40,84),(190,30,52))}
WEAR={'gym':((70,74,86),(70,74,86),(52,110,200),0,(255,255,255)),'trip':((96,100,112),(96,100,112),(70,80,104),0,(255,255,255)),'race':((32,128,210),(32,128,210),(34,36,46),1,(255,255,255))}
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
        limb(d,[hip,k,a],13,SK);WORD and limb(d,[pol(hip,th,31),pol(hip,th,32)],13,SK)
        limb(d,[pol(hip,th,4),pol(hip,th,24)],20,PT if WORD else (92,98,96))
        WORD and d.line([(x*Q,y*Q) for x,y in(pol(pol(hip,th,6),th+90,-6),pol(pol(hip,th,23),th+90,-6))],fill=(112,78,206),width=int(4*Q))
        t=th-fl;toe=pol(a,t+90,19);heel=pol(a,t+90,-4);limb(d,[heel,toe],12,SHOE);WORD and d.line([((x+2.5*math.sin(math.radians(t)))*Q,(y+2.5*math.cos(math.radians(t)))*Q) for x,y in(heel,toe)],fill='white',width=4*Q)
    def sock(ph):
        th=10+40*math.sin(ph);k=pol(hip,th,38);t=th-12-78*max(0,math.cos(ph));WORD and (limb(d,[pol(k,t,7),pol(k,t,27)],11,(34,36,50)),limb(d,[pol(k,t,3),pol(k,t,5)],10,(62,120,206))) if CALF else WORD and limb(d,[pol(k,t,27),pol(k,t,31)],8,(40,44,56))
    def arm(ph,back):
        u=-8+42*math.sin(ph);e=pol(sho,u,28);hnd=pol(e,u+88,27)
        limb(d,[sho,e,hnd],11,SK);f=pol(e,u+88,16);WORD and SLV and limb(d,[pol(sho,u,16),e,pol(e,u+88,17)],11,SLV)
        if WORD:d.line([(x*Q,y*Q) for x,y in(pol(pol(e,u+88,19),u+178,4.4),pol(pol(e,u+88,19),u+178,-4.4))],fill=(40,70,200) if back else (52,60,76),width=int(7*Q if back else 4.4*Q));limb(d,[sho,pol(sho,u,17)],16,SL);d.line([(x*Q,y*Q) for x,y in(pol(pol(sho,u,19),u+90,6.5),pol(pol(sho,u,19),u+90,-6.5))],fill=mix_(C),width=int(3.4*Q))
        else:limb(d,[sho,e,f],16,SL)
    arm(p,True);leg(p+math.pi);sock(p+math.pi)
    # shirt
    def rr(b,r,f,o=4.5):
        b=[v*Q for v in b];d.rounded_rectangle(b,r*Q,fill=OL);k=o*Q;d.rounded_rectangle((b[0]+k,b[1]+k,b[2]-k,b[3]-k),max(1,(r-o))*Q,fill=f)
    rr((118,110+dy,174,178+dy),13,C);L=dy
    g=lambda q:[(x*Q,(y+L)*Q) for x,y in q]
    if WORD:d.polygon(g([(122.6,124),(126,132),(126,160),(122.6,172)]),fill=mix_(C))
    if WORD: # black headphones, chest mark and the number
        d.arc((139*Q,(123+L)*Q,159*Q,(141+L)*Q),150,390,fill='white',width=int(3*Q));d.line(g([(144,134),(147,137),(149,133),(151,137),(154,134)]),fill='white',width=int(2*Q))
        SCARF=(206,32,46);d.polygon(g([(120,106),(174,106),(170,122),(150,127),(126,121)]),fill=OL);d.polygon(g([(123,106),(171,106),(167,119),(150,123),(128,118)]),fill=SCARF)
        d.rounded_rectangle((132*Q,(145+L)*Q,164*Q,(167+L)*Q),2*Q,fill='white');d.rectangle((134.5*Q,(151+L)*Q,161.5*Q,(162+L)*Q),fill=NUM)
    elif OUTFIT=='hike':d.ellipse((152*Q,(126+L)*Q,163*Q,(137+L)*Q),outline='white',width=int(2.4*Q));d.line(g([(126,114),(126,172)]),fill=(206,222,236),width=int(4*Q))
    else:
        if OUTFIT=='trip': # the floral shirt: red and teal flowers on grey, blue T-shirt at the neck
            for x,y,c in((128,128,(206,44,66)),(140,138,(60,150,150)),(156,130,(226,92,110)),(165,146,(206,44,66)),(130,150,(226,92,110)),(146,156,(206,44,66)),(160,164,(60,150,150)),(128,168,(206,44,66)),(144,172,(226,92,110))):d.ellipse((( x-5)*Q,(y-4.5+L)*Q,(x+5)*Q,(y+4.5+L)*Q),fill=c);d.ellipse(((x-1.6)*Q,(y-1.6+L)*Q,(x+1.6)*Q,(y+1.6+L)*Q),fill=(244,226,190))
            d.polygon(g([(142,112),(162,112),(153,126)]),fill=(40,140,214))
        else:d.line(g([(146,136),(160,136)]),fill=(160,166,178),width=int(3*Q))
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
    if OUTFIT in CAPS:
        CAPT,PEAK=CAPS[OUTFIT];d.rectangle(Y(104,0,196,46),fill=(0,0,0,0));d.pieslice(Y(108,8,192,106),180,360,fill=OL);d.pieslice(Y(112.5,12.5,187.5,98),180,360,fill=CAPT);d.rounded_rectangle(Y(108,48,192,61),3*Q,fill=OL);d.rounded_rectangle(Y(112.5,50,187.5,57),2*Q,fill=CAPT);d.rounded_rectangle(Y(172,47,222,61),6.5*Q,fill=OL);d.rounded_rectangle(Y(174,51,218,57),3*Q,fill=PEAK)
    d.line((112*Q,(76+hy)*Q,133*Q,(76+hy)*Q),fill=OL,width=6*Q);d.line((154*Q,(76+hy)*Q,163*Q,(76+hy)*Q),fill=OL,width=5*Q)
    for cx in(144,173):
        d.rounded_rectangle(((cx-13)*Q,(67+hy)*Q,(cx+13)*Q,(88+hy)*Q),7*Q,fill=OL);d.rounded_rectangle(((cx-11)*Q,(69+hy)*Q,(cx+11)*Q,(86+hy)*Q),5.5*Q,fill=(34,36,46));d.rounded_rectangle(((cx-8)*Q,(72+hy)*Q,(cx+8)*Q,(83+hy)*Q),3.5*Q,fill=LEN if WORD else (226,236,244));d.ellipse(((cx-1)*Q,(73+hy)*Q,(cx+6)*Q,(80+hy)*Q),fill=tuple(min(255,v+70) for v in LEN) if WORD else 'white')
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

"""Opening runner GIFs that play one whole race: clothes, hat, sky and weather change as they did that day.

Every change comes from the author's photos or text of that race; nothing is made up, no medal, nothing pops up from nowhere.
tools/runners/<key>.py draws the runner in the race outfit; this file adds what he took off, the sky and the weather.
Usage: draw_runner_story.py <key> [out folder]
"""
import math,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
R=Path(__file__).resolve().parents[1];Q=3;W,H=300,360;N=84;OL=(28,32,48)
NAVY,ORANGE,BLUE=(38,52,110),(240,130,40),(40,120,210);# finish poses copied from his own finish photos: both arms up, arms spread, one fist up, the football held overhead
POSES={**dict.fromkeys(('h18','gy','lz','gl','ls','cx','lps','al','ak','wuh','kyl24','kyd21','ks','va','nh','mw','sc','ga','de','co','tx','sf','tn'),('up',68,N)),**dict.fromkeys(('w18','wx','xm','yua','hk','xn','wi','nd','vt','kyh','kyd24','kyd25','oh23','om','ct','ma','mo','ba','fl','mi','nc','ar'),('wide',68,N)),'ny':('wide',44,61),'xa':('one',68,N),'pa':('one',68,N),'gan':('one',68,N),'hb':('one',68,N),'la':('one',68,N),'ac':('one',68,N),'wv':('one',66,N)}
ramp=lambda t,a,b:min(1,max(0,(t-a)/(b-a)));mix=lambda a,b,t:tuple(round(x+(y-x)*t) for x,y in zip(a,b))
# key: asset folder, start and end colour, what comes off (jacket, cap), sky parts as (name, first frame, last frame)
RACES={
 'al':('huntsville-plain-20261231',(206,52,84),(20,136,150),dict(outfits=((0,'coat'),(30,'sweater'),(55,'jersey')),lens=((222,230,236),(244,110,40),16)),[('sun',0,84),('wind',4,58)]),
 'ac':('atlantic-city-plain-20261226',(232,112,40),(30,120,76),dict(jacket=((70,178,176),(22,92,84),True),off=30,lens=((255,255,255),(60,66,84),38)),[('sun',0,84),('wind',2,40)]),
 'ak':('anchorage-plain-20261230',(112,128,148),(214,40,50),{},[('clouds',0,50),('sun',34,84)]),
 'fl':('orlando-plain-20261231',(24,140,86),(232,150,20),dict(days=((0,'d1'),(21,'d2'),(42,'d3'),(63,'d4'))),[('fireworks',0,24),('moon',0,40),('rain',42,64),('clouds',40,76),('sun2',66,84)]),
 'pa':('pittsburgh-plain-20270104',(70,126,176),(206,148,16),dict(days=((0,'race'),(26,'orange'),(50,'race'))),[('clouds',0,66),('sun2',54,84)]),
 'wi':('green-bay-plain-20270105',(28,110,76),(214,148,12),dict(days=((0,'cap'),(56,'race'))),[('sunarc2',0,84)]),
 'mw':('grand-rapids-plain-20270106',(70,84,160),(240,100,30),dict(days=((0,'night'),(30,'race'))),[('moon',0,26),('sunarc2',16,84)]),
 'nh':('keene-plain-20270107',(206,46,58),(30,124,78),dict(days=((0,'red'),(26,'race'))),[('clouds',0,84),('leaves',0,84)]),
 'yua':('yuanan-plain-20270131',(214,150,0),(40,140,84),dict(days=((0,'race'),),word='Travel'),[('clouds',0,84),('petals',0,84)]),
 'wuh':('wuhan2017-plain-20270201',(206,44,54),(28,92,208),dict(days=((0,'trip'),(20,'race')),word='Travel'),[('clouds',0,84),('rain',34,84)]),
 'cz':('changzhi-plain-20270202',(206,44,54),(240,120,20),dict(days=((0,'trip'),(20,'race'),(38,'warm'),(52,'tan'),(66,'dark')),word='RunCN'),[('clouds',0,42),('sunarc2',34,84)]),
 'w18':('wuhan18-plain-20270208',(232,62,84),(28,92,208),dict(days=((0,'expo'),(28,'race')),word='RunCN'),[('clouds',0,62),('sun',62,98)]),
 'xa':('xian-plain-20270214',(150,74,176),(24,128,186),dict(days=((0,'trip'),(18,'race'),(54,'hukou')),word='Travel'),[('moon',0,16),('rain',16,52),('clouds',14,98)]),
 'gy':('guiyang-plain-20270221',(30,144,88),(214,52,50),dict(days=((0,'day'),(24,'race'),(62,'bare')),word='RunCN'),[('sunarc2',0,98),('spray',40,62)]),
 'lz':('lanzhou-plain-20270213',(206,128,24),(14,128,152),dict(days=((0,'white'),(26,'race'),(56,'back')),word='RunCN'),[('sunarc2',0,98)]),
 'wx':('wuxi-plain-20270212',(236,110,160),(52,168,90),dict(days=((0,'day'),(34,'race')),word='RunCN'),[('clouds',0,40),('sun',40,98)]),
 'xm':('xiamen-plain-20270206',(24,110,190),(224,44,58),dict(days=((0,'day'),(16,'coat'),(40,'race')),word='RunCN'),[('clouds',0,98),('rain',12,98)]),
 'h18':('harbin2018-plain-20270218',(28,104,206),(206,44,46),dict(days=((0,'trip'),(20,'race')),word='RunCN'),[('clouds',0,98)]),
 'h17':('harbin2017-plain-20270205',(20,140,130),(214,44,48),dict(days=((0,'day'),(18,'race')),word='RunCN'),[('clouds',0,54),('sunarc2',40,98)]),
 'hy':('hefei-plain-20270204',(70,160,50),(214,44,48),dict(days=((0,'day'),(22,'race'),(76,'whu')),word='Travel'),[('sunarc2',0,58),('clouds',54,98)]),
 'ee':('ordos-plain-20270203',(240,120,30),(64,84,190),dict(days=((0,'race'),(44,'night')),word='RunCN'),[('sundown',0,50),('moon',48,98)]),
 'gan':('guangan-plain-20270128',(206,40,50),(44,120,86),dict(days=((0,'race'),),word='RunCN'),[('clouds',0,84)]),
 'yic':('yichang-plain-20270129',(40,70,150),(18,140,126),dict(days=((0,'race'),),word='Travel'),[('moon',0,22),('sunarc2',16,84)]),
 'csh':('changsha-plain-20270130',(84,80,160),(236,118,30),dict(days=((0,'visor'),(40,'race')),word='RunCN'),[('rain',0,84),('clouds',0,84)]),
 'hk':('hongkong-plain-20270127',(44,76,170),(224,50,88),dict(days=((0,'clear'),(40,'race')),word='RunCN'),[('moon',0,22),('sunarc2',36,84)]),
 'gl':('guilin-plain-20270126',(24,130,132),(228,60,44),dict(days=((0,'race'),),word='RunCN'),[('sunarc2',0,84),('spray',44,66)]),
 'xy':('xiangyang-plain-20270125',(206,40,50),(214,150,10),dict(days=((0,'race'),(58,'late')),jacket=((40,42,52),(40,42,52),False),off=16,word='RunCN'),[('clouds',0,68),('sunarc2',52,84)]),
 'hb':('harbin26-plain-20270112',(110,70,200),(226,70,50),dict(days=((0,'race'),(40,'late')),word='RunCN'),[('rain',0,28),('clouds',0,56),('sunarc2',46,84)]),
 'xn':('xining-plain-20270111',(184,30,50),(20,120,190),dict(days=((0,'race'),(44,'late')),word='RunCN'),[('rain',0,50),('clouds',0,84)]),
 'ls':('lhasa-plain-20270110',(190,70,180),(20,110,200),dict(days=((0,'coat'),(28,'race')),word='RunCN'),[('rain',0,30),('clouds',0,58),('sunarc2',46,84)]),
 'cx':('chuxiong-plain-20270109',(24,132,84),(214,54,36),dict(days=((0,'sleeve'),(18,'race'),(50,'late')),word='RunCN'),[('clouds',0,60),('sunarc2',46,84)]),
 'lps':('liupanshui-plain-20270108',(24,128,140),(226,84,40),dict(days=((0,'sleeve'),(16,'race'),(46,'late')),word='RunCN'),[('clouds',0,58),('sunarc2',44,84)]),
 'la':('baton-rouge-plain-20270113',(112,66,170),(212,146,14),dict(days=((0,'grey'),(26,'race'))),[('sun',0,30),('clouds',22,60),('sun2',50,84)]),
 'va':('roanoke-plain-20270114',(236,120,30),(34,110,210),dict(days=((0,'race'),),jacket=((74,82,100),(74,82,100),False),off=26),[('sun',0,28),('clouds',16,84)]),
 'nd':('fargo-plain-20270115',(232,92,150),(24,128,206),dict(days=((0,'start'),(32,'race'))),[('sun',0,34),('sun2',30,84)]),
 'ks':('el-dorado-plain-20270116',(240,140,30),(30,104,210),dict(days=((0,'start'),(40,'race'))),[('sunarc2',0,84)]),
 'vt':('mad-river-plain-20270117',(40,70,170),(40,150,80),dict(days=((0,'race'),)),[('clouds',0,84),('rain',58,84)]),
 'kyh':('hatfield-plain-20270118',(70,120,214),(236,60,124),dict(days=((0,'race'),)),[('fog',0,38),('sun',16,84)]),
 'kyd21':('derby21-plain-20270119',(44,72,160),(214,150,16),dict(days=((0,'race'),)),[('clouds',0,84),('rain',40,84)]),
 'kyd23':('derby23-plain-20270120',(30,120,200),(226,56,110),dict(days=((0,'clear'),(26,'race'))),[('sun',0,30),('clouds',18,84)]),
 'kyd24':('derby24-plain-20270121',(214,56,48),(24,150,150),dict(days=((0,'race'),)),[('sunarc2',0,56),('clouds',46,84)]),
 'kyd25':('derby25-plain-20270122',(36,92,190),(240,104,24),dict(days=((0,'fri'),(24,'start'),(42,'mid'),(64,'race'))),[('rain',0,20),('clouds',0,64),('sun2',54,84)]),
 'kyl24':('louisville24-plain-20270123',(176,116,20),(206,44,56),dict(days=((0,'clear'),(44,'race')),jacket=((66,70,86),(66,70,86),False),off=22),[('sunarc2',0,84),('leaves',0,84)]),
 'oh23':('cincinnati-plain-20270124',(70,84,170),(232,96,140),dict(days=((0,'clear'),(60,'race'))),[('clouds',0,84),('rain',10,46),('fog',34,60)]),
 'sc':('greer-plain-20270103',(20,128,146),(214,160,20),dict(days=((0,'race'),(14,'yellow'),(30,'purple'),(46,'pink'),(62,'race'))),[('sunarc2',0,84)]),
 'ar':('little-rock-plain-20270102',(60,140,60),(206,52,60),dict(days=((0,'race'),(58,'back'))),[('moon',0,20),('clouds',14,60),('rain',56,84)]),
 'nc':('oak-island-plain-20270101',(120,92,190),(16,132,120),dict(days=((0,'front'),(52,'back'))),[('sunarc2',0,24),('clouds',16,62),('sun2',54,84)]),
 'mi':('miami-plain-20270101',(226,60,130),(28,92,200),dict(days=((0,'night'),(20,'race'))),[('moon',0,22),('sunarc2',12,84),('spray',44,64)]),
 'ga':('atlanta-plain-20261230',(112,128,148),(34,130,80),{},[('clouds',0,52),('sun',36,84)]),
 'ba':('baltimore-plain-20261226',(90,150,200),(214,154,20),dict(jacket=((112,190,226),(112,190,226),False),off=26,visor=((40,42,50),(222,178,60)),visoroff=48,lens=((255,255,255),(244,140,40),40)),[('clouds',0,84)]),
 'il':('chicago-plain-20261227',(232,112,40),(28,100,190),dict(jacket=((44,86,176),(240,244,250),False),off=30,lens=((255,255,255),(70,190,150),36)),[('sun',0,34),('clouds',26,84),('wind',40,84)]),
 'ct':('connecticut-plain-20261225',(150,92,170),(226,150,20),dict(visor=((34,92,206),(34,92,206)),visoroff=46,lens=((255,255,255),(60,66,84),46)),[('fog',0,34),('sun',14,84)]),
 'de':('delaware-plain-20261225',(38,52,110),(30,120,210),dict(jacket=((38,46,104),(38,46,104),False),off=28,lens=((255,255,255),(60,66,84),44)),[('clouds',0,84),('wind',46,84)]),
 'co':('denver-plain-20261230',(232,112,40),(20,150,130),dict(jacket=((28,120,214),(28,120,214),False),off=30,lens=((255,255,255),(238,92,44),30)),[('sun',0,84)]),
 'hi':('honolulu-plain-20261230',(38,52,110),(232,120,40),dict(lens=((255,255,255),(44,206,96),36)),[('fireworks',0,26),('moon',0,30),('sun',28,84)]),
 'in':('indianapolis-plain-20261230',(38,52,110),(222,140,20),dict(visor=((40,42,50),(244,176,40))),[('rain',0,40),('clouds',0,84)]),
 'me':('maine-plain-20261226',(112,128,148),(214,48,48),{},[('fog',0,42),('sun',32,84)]),
 'ma':('massachusetts-plain-20261226',(232,112,40),(20,140,150),{},[('sun',0,84)]),
 'mn':('minnesota-plain-20261225',(112,128,148),(40,92,190),dict(band=((36,38,46),42),lens=((255,255,255),(60,66,84),40)),[('clouds',0,84)]),
 'ms':('mississippi-plain-20261226',(198,140,24),(14,110,130),dict(jacket=((226,160,34),(226,160,34),False),off=42,visor=((92,104,128),(92,104,128)),visoroff=20),[('rain',0,26),('wind',0,62),('clouds',0,56),('sun',52,84)]),
 'tn':('nashville-plain-20261227',(232,112,40),(226,60,140),dict(cap=((40,42,50),(40,42,50),1),capoff=42,lens=((255,255,255),(44,206,96),42)),[('sun',0,22),('clouds',14,44),('sun2',40,84)]),
 'ny':('new-york-plain-20261230',(30,32,40),(28,112,208),dict(cape=62),[('sunarc',0,84)]),
 'om':('omaha-plain-20261226',(38,52,110),(240,110,24),dict(cap=((226,230,236),(240,110,34),-1),capoff=40,lens=((255,255,255),(70,84,112),48)),[('moon',0,24),('fog',16,44),('sun',38,84)]),
 'ri':('rhode-island-plain-20261225',(150,92,170),(200,30,76),{},[('sun',0,84)]),
 'tx':('san-antonio-plain-20261226',(200,40,48),(16,120,140),dict(jacket=((214,40,48),(214,40,48),False),off=26),[('sun',0,84)]),
 'sf':('san-francisco-plain-20261230',(26,110,64),(206,44,48),dict(tee=(44,170,92),off=42),[('fog',0,46),('wind',6,36),('sun',44,84)]),
 'mo':('st-joseph-plain-20261227',(232,112,40),(16,100,76),{},[('sun',0,26),('clouds',18,58),('rain',30,54),('sun2',54,84)]),
 'wv':('west-virginia-plain-20261226',(20,120,64),(168,84,40),dict(ball=48),[('sun',0,84)]),
}
def sketch(w=W,h=H):im=Image.new('RGBA',(w*Q,h*Q),(0,0,0,0));return im,ImageDraw.Draw(im)
def limb(d,ps,w,fill):
    for ww,c in((w+9,OL),(w,fill)):
        q=[(x*Q,y*Q) for x,y in ps];d.line(q,fill=c,width=int(ww*Q),joint='curve');r=ww*Q/2
        for x,y in q:d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def box(d,b,r,f,o=4.5):
    b=[v*Q for v in b];k=o*Q;d.rounded_rectangle(b,r*Q,fill=OL);d.rounded_rectangle((b[0]+k,b[1]+k,b[2]-k,b[3]-k),max(1,r-o)*Q,fill=f)
def pose_arm(state,back,sho,u,pol):
    """Blend a swinging arm into the finish pose; the far arm goes up on the right, the near one on the left."""
    kind,v=state.get('kind'),state.get('v',0);f=u+88
    if not v or kind=='one' and not back:return sho,u,f,pol
    q=1 if back else -1;a,b={'up':(138,160),'one':(138,160),'wide':(112,124)}[kind];x,y=(170,125) if back else (126,125)
    m=lambda c,d:c+(d-c)*v;sho=(m(sho[0],x),m(sho[1],y+sho[1]-128));u=m(u,q*a);f=m(f,q*b);z=1+.42*v;g=lambda p,a_,l:pol(p,a_,l*z)
    state['hand']=g(g(sho,u,28),f,27);return sho,u,f,g
pol=lambda p,a,l:(p[0]+l*math.sin(math.radians(a)),p[1]+l*math.cos(math.radians(a)))
def base(key):
    src=(R/f'tools/runners/{key}.py').read_text('utf8')
    if key in('co','il'):
        for q in('((168,47)','((170,50.5)'):
            k=src.index('d.polygon([(v*Q,(w+hy)*Q) for v,w in'+q);e=src.index('fill=',k);e=src.index(')',e);src=src[:k]+'0'+src[e+1:]
    i=src.index('def arm(ph,back):');j=src.index('arm(p,True)',i);arm=src[i:j].replace('def arm(ph,back):','def arm(ph,back,sho=sho,pol=pol):').replace('u=-8+42*math.sin(ph);','sho,u,f_,pol=POSE_ARM(STATE,back,sho,-8+42*math.sin(ph),pol);').replace('u+88','f_');src=src[:i]+arm+src[j:]
    cut=src.index('\nn=12;');state={};ns={'POSE_ARM':pose_arm,'STATE':state,'__file__':str(R/f'tools/runners/{key}.py')};argv,sys.argv=sys.argv,['',''];exec(compile(src[:cut],key,'exec'),ns);sys.argv=argv
    ns['PLAIN']=True;ns['BALL']=False;run=lambda:[ns['frame'](i,12) for i in range(12)]
    def live(i,kind,v):
        state.update(kind=kind,v=v);ball=ns['BALL'];ns['BALL']=False;im=ns['frame'](i,12);ns['BALL']=ball;h=state.get('hand');state.clear();return im,h
    if key=='al': # three layers in one race, so every layer has its own set of frames
        b={}
        for k in('sat','coat','sweater','jersey'):ns['OUTFIT']=k;b[k]=run()
        return b,ns['flower'],live
    if 'WEAR' in ns: # several outfits in one file, each with its own frames
        b={}
        for k in ns['WEAR']:ns['OUTFIT']=k;b[k]=run()
        return b,None,live
    a=run()
    if key=='sf':ns['RED_VEST']=True;return run(),a,live
    if key=='wv':ns['BALL']=True;return a,run(),live
    if key=='ny':ns['CAPE']=True;b=run();ns['CAPE']=False;return a,b,live
    return a,None,live
def body(p):return -7*abs(math.sin(p))+3
def worn(im,i,o,lens,jacket,cap,hood,visor=None,band=None):
    """Put the jacket, cap or first pair of lenses over the runner, in step with his stride."""
    p=2*math.pi*i/12;dy=body(p);hy=dy*1.15;sho=(150,128+dy);im=im.copy()
    if cap or hood: # hair and the band's knot go under it
        a=im.load()
        for y in range(0,int(62+hy)):
            for x in range(70,240):
                if y<46+hy or x<109 or x>191:a[x,y]=(0,0,0,0)
    s,d=sketch()
    if jacket:
        A,B,_=jacket
        def arm(ph):u=-8+42*math.sin(ph);e=pol(sho,u,28);h=pol(e,u+88,27);limb(d,[sho,e,h],11,(255,255,255));limb(d,[sho,e,pol(e,u+88,18)],15,A)
        arm(p);box(d,(116,109+dy,176,183+dy),14,A)
        if B!=A:d.rounded_rectangle((120.5*Q,(146+dy)*Q,171.5*Q,(178.5+dy)*Q),9*Q,fill=B)
        d.line((151*Q,(114+dy)*Q,151*Q,(178+dy)*Q),fill='white',width=int(2.6*Q));arm(p+math.pi)
    if hood: # an open hood: a ring round the face
        h,e=sketch();box(e,(101,18+hy,193,118+hy),28,jacket[0]);e.rounded_rectangle((113*Q,38*Q+hy*Q,189*Q,107*Q+hy*Q),14*Q,fill=OL);e.rounded_rectangle((116.5*Q,41.5*Q+hy*Q,185.5*Q,103.5*Q+hy*Q),11*Q,fill=(0,0,0,0));s.alpha_composite(h)
    if cap:hat(d,0,hy,cap)
    if visor or band:shade(d,0,hy,visor or (band,None))
    if lens:
        for cx in(144,173):
            d.rounded_rectangle(((cx-8)*Q,(71+hy)*Q,(cx+8)*Q,(83+hy)*Q),3*Q,fill=lens);d.ellipse(((cx-1)*Q,(73+hy)*Q,(cx+6)*Q,(80+hy)*Q),fill=(30,30,34) if sum(lens)>300 else (200,212,228))
    im.alpha_composite(s.resize((W,H),Image.LANCZOS));return im
def shade(d,x,y,v):
    """A sun visor: band and brim, the hair stays free. Without a brim colour it is only the band."""
    C,B=v;g=lambda q:[((a+x)*Q,(b+y)*Q) for a,b in q]
    d.rectangle(g(((112,47),(188,64))),fill=OL);d.rectangle(g(((115,50),(185,61))),fill=C)
    if B:d.polygon(g(((166,46),(214,56),(213,65),(166,65))),fill=OL);d.polygon(g(((169,50),(209,58.5),(209,61.5),(169,61.5))),fill=B)
def hat(d,x,y,cap):
    C,B,side=cap;g=lambda *v:[(u+(x if k%2==0 else y))*Q for k,u in enumerate(v)]
    b=(172,47,218,60) if side>0 else (80,47,128,60);d.rounded_rectangle(g(*b),6.5*Q,fill=OL);d.rounded_rectangle(g(b[0]+4,b[1]+4,b[2]-4,b[3]-4),3*Q,fill=B)
    d.pieslice(g(108,10,192,106),180,360,fill=OL);d.rounded_rectangle(g(108,50,192,62),3*Q,fill=OL);d.pieslice(g(112.5,14.5,187.5,98),180,360,fill=C);d.line(g(114,55,186,55),fill=mix(C,OL,.28),width=int(3*Q));d.ellipse(g(146,8,154,15),fill=OL)
def flying(kind,o):
    s,d=sketch(150,150)
    if kind=='cap':
        t,e=sketch();hat(e,0,0,o['cap']);return t.crop((75*Q,0,225*Q,150*Q)).transform((150*Q,150*Q),Image.AFFINE,(1,0,0,0,1,-40*Q))
    if kind=='visor':shade(d,-88,20,o['visor']);return s
    if kind=='tee':
        P=[(55,30),(95,30),(132,58),(120,78),(103,66),(103,118),(47,118),(47,66),(30,78),(18,58)];q=[(x*Q,y*Q) for x,y in P];d.polygon(q,fill=o['tee']);d.line(q+q[:2],fill=OL,width=int(4.5*Q),joint='curve')
        d.line([((52+v*1.9)*Q,(92+4*math.sin(v*.4))*Q) for v in range(25)],fill='white',width=5*Q);return s
    A,B,hood=o['jacket'];limb(d,[(54,62),(26,74),(14,96)],17,A);limb(d,[(96,62),(122,54),(138,34)],17,A)
    if hood:box(d,(54,14,96,58),17,A);d.ellipse((63*Q,24*Q,87*Q,50*Q),fill=B)
    box(d,(46,48,104,124),13,A)
    if B!=A:d.rounded_rectangle((50.5*Q,88*Q,99.5*Q,119.5*Q),8.5*Q,fill=B)
    d.line((75*Q,53*Q,75*Q,119*Q),fill='white',width=int(2.6*Q));return s
def layer(kind,flower):
    """A thrown coat with its flowers, or the blue cardigan with its buttons."""
    C={'coat':(30,30,38),'sweater':(66,82,140)}[kind];s=flying('jacket',dict(jacket=(C,C,False)));d=ImageDraw.Draw(s);q=Q
    d.line((75*q,54*q,75*q,118*q),fill=C if kind=='coat' else (40,52,100),width=int(3*q))
    if kind=='coat':
        for x,y,c in((58,62,(226,52,76)),(80,58,(250,190,60)),(92,74,(236,92,140)),(64,82,(240,240,244)),(82,92,(226,52,76)),(58,104,(250,190,60)),(92,110,(236,92,140)),(28,72,(226,52,76)),(122,54,(250,190,60))):
            e,f=sketch(40,40);G=flower.__globals__;z=G['Q'];G['Q']=q;flower(f,20,20,c,7);G['Q']=z;s.alpha_composite(e,(int((x-20)*q),int((y-20)*q)))
    else:
        for y in(62,76,90,104):d.ellipse((79*q,y*q,84*q,(y+5)*q),fill=(226,232,244))
    return s
def football():
    s,d=sketch(60,60);q=[(30+21*math.copysign(abs(math.cos(a))**1.25,math.cos(a)),30+13*math.sin(a)) for a in [v*math.pi/24 for v in range(48)]];q=[(x*Q,y*Q) for x,y in q]
    d.polygon(q,fill=(160,78,36));d.line(q+q[:2],fill=OL,width=4*Q,joint='curve');d.line((22*Q,30*Q,38*Q,30*Q),fill='white',width=2*Q);[d.line((x*Q,26*Q,x*Q,34*Q),fill='white',width=2*Q) for x in(25,30,35)];return s.rotate(20,Image.BICUBIC)
def sky(name,t,a,b,back,front):
    k=min(ramp(t,a-1,a+9) if a else 1,1-ramp(t,b-9,b) if b<N else 1)
    if k<=0:return
    d,f=back,front
    def sun(x,y,r,c,turn):
        if r<2:return
        for v in range(8):
            g=math.radians(v*45+turn);d.line(((x+math.sin(g)*r*1.35)*Q,(y-math.cos(g)*r*1.35)*Q,(x+math.sin(g)*r*1.8)*Q,(y-math.cos(g)*r*1.8)*Q),fill=c,width=int(4*Q))
        d.ellipse(((x-r)*Q,(y-r)*Q,(x+r)*Q,(y+r)*Q),fill=c)
    def cloud(x,y,z,c):
        if z<.15:return
        for u,v,r in((-16,4,10),(-3,-4,14),(13,3,11)):d.ellipse(((x+u*z-r*z)*Q,(y+v*z-r*z)*Q,(x+u*z+r*z)*Q,(y+v*z+r*z)*Q),fill=c)
        d.rounded_rectangle(((x-25*z)*Q,(y+2*z)*Q,(x+24*z)*Q,(y+15*z)*Q),6*z*Q,fill=c)
    if name in('sun','sun2'): # it climbs from the horizon, orange to gold
        u=ramp(t,a,min(a+52,N-12)) if name=='sun' else ramp(t,a,a+22);u=1-(1-u)**1.7;sun(34+20*u,222-168*u,(13+5*u)*k,mix((240,92,40),(250,178,34),u),t*3)
    if name=='sunarc':u=ramp(t,0,78);h=math.sin(u*math.pi);sun(34+18*h,222-166*h,14+4*h,mix((238,88,42),(250,178,34),h),t*3) # up in the morning, down again by the finish
    if name=='sunarc2':u=ramp(t,a,a+40);u=1-(1-u)**1.6;sun(36+10*u,222-164*u,(12+10*u)*k,mix((238,88,42),(252,176,24),u),t*3) # Miami: up fast and then it stays
    if name=='sundown':u=ramp(t,a+4,b);sun(50-14*u,62+150*u*u,(20-5*u)*k,mix((252,186,30),(236,84,40),u),t*3) # a 5 pm start: high, then down behind the road
    if name=='spray': # a garden hose from the roadside
        for j in range(16):
            v=((t*1.0+j)%16)/16;x=292-150*v;y=150-96*v+150*v*v+(j*7%5)*5;z=3.6*k*(1-.3*v)
            if z>1.2:f.ellipse(((x-z)*Q,(y-z*1.25)*Q,(x+z)*Q,(y+z*1.25)*Q),fill=(78,166,226) if j%3 else (150,206,240))
    if name=='moon':
        x,y=52,52+50*ramp(t,b-14,b);r=18*k
        if r>2:d.ellipse(((x-r)*Q,(y-r)*Q,(x+r)*Q,(y+r)*Q),fill=(248,208,96));[d.ellipse(((x+p*r-q*r)*Q,(y+o*r-q*r)*Q,(x+p*r+q*r)*Q,(y+o*r+q*r)*Q),fill=(226,178,62)) for p,o,q in((-.35,-.2,.2),(.3,.35,.24),(.4,-.4,.13))]
        for x,y,z in((20,96,7),(88,30,8),(252,44,8),(276,92,6)):
            z*=k*(.75+.25*math.sin(t*.5+x))
            if z>1.5:d.polygon([((x+(z if e%2==0 else z*.3)*math.sin(e*math.pi/4))*Q,(y-(z if e%2==0 else z*.3)*math.cos(e*math.pi/4))*Q) for e in range(8)],fill=(248,190,60))
    if name=='fireworks':
        for x,y,r0,c,p in((248,52,34,(236,70,80),0),(262,120,24,(60,170,210),9)):
            v=((t+p)%18)/18;r=r0*v**.5
            if t+p<b and r>6:
                for e in range(10):g=e*math.pi/5;d.line(((x+math.cos(g)*r*.55)*Q,(y+math.sin(g)*r*.55)*Q,(x+math.cos(g)*r)*Q,(y+math.sin(g)*r)*Q),fill=c,width=int(4.5*(1-v*.7)*Q))
    if name=='clouds':
        dark=(150,162,180);light=(196,206,218);m=6*math.sin(t*2*math.pi/N);cloud(46+m,44,1.15*k,dark);cloud(256-m,40,1.0*k,light);cloud(262+m,104,.7*k,light)
    if name=='fog':
        for j,(x,y,l) in enumerate(((8,60,76),(28,120,62),(4,176,70),(214,46,70),(226,108,62),(210,226,76),(18,246,80))):
            x+=9*math.sin(t*2*math.pi/42+j);l*=k
            if l>8:d.line((x*Q,y*Q,(x+l)*Q,y*Q),fill=(186,200,214),width=9*Q);d.ellipse(((x-4.5)*Q,(y-4.5)*Q,(x+4.5)*Q,(y+4.5)*Q),fill=(186,200,214));d.ellipse(((x+l-4.5)*Q,(y-4.5)*Q,(x+l+4.5)*Q,(y+4.5)*Q),fill=(186,200,214))
    if name=='rain':
        for j in range(20):
            x=(j*47+13)%290;y=(j*83+t*17)%210+66;l=15*k
            if l>4 and not(98<x<214 and y<215):f.line((x*Q,y*Q,(x-l*.35)*Q,(y+l)*Q),fill=(70,140,206),width=int(3.6*Q))
    if name=='leaves': # maple colours drifting past
        for j in range(9):
            u=((t*1.25+j*31)%112)/112;x=286-250*u+12*math.sin(u*9+j);y=(j*53)%150+96*u+18;z=6.5*k*min(1,u*7,(1-u)*7)
            if z>1.5 and not(98<x<212):
                g=t*.16+j;d.polygon([((x+math.cos(g+e*math.pi/5)*(z if e%2==0 else z*.5))*Q,(y+math.sin(g+e*math.pi/5)*(z if e%2==0 else z*.5))*Q) for e in range(10)],fill=((226,92,34),(244,172,40),(200,48,48))[j%3])
    if name=='petals': # rapeseed petals on the breeze
        for j in range(10):
            u=((t*1.25+j*29)%112)/112;x=288-262*u+10*math.sin(u*8+j);y=(j*47)%170+80*u+40;z=5.2*k*min(1,u*7,(1-u)*7)
            if z>1.5 and not(98<x<212):
                g=t*.1+j
                for e in range(4):
                    a=g+e*math.pi/2;q=(x+z*math.cos(a),y+z*math.sin(a));d.ellipse(((q[0]-z*.8)*Q,(q[1]-z*.8)*Q,(q[0]+z*.8)*Q,(q[1]+z*.8)*Q),fill=(255,206,28))
                d.ellipse(((x-z*.45)*Q,(y-z*.45)*Q,(x+z*.45)*Q,(y+z*.45)*Q),fill=(214,130,10))
    if name=='wind':
        for j,(x,y,l) in enumerate(((212,150,66),(206,196,54),(8,110,58))):
            s=(t*5+j*31)%40;l*=k
            if l>14:
                q=[(x+18-s*.7+v/24*l,y+3*math.sin(v*.35+j)) for v in range(25)];d.line([(u*Q,w*Q) for u,w in q],fill=(120,170,200),width=int(4*Q),joint='curve');u,w=q[0];d.arc(((u-2)*Q,(w-13)*Q,(u+13)*Q,(w+2)*Q),90,330,fill=(120,170,200),width=int(4*Q))
def edge(im):
    e=im.getchannel('A').point(lambda v:255 if v>90 else 0).filter(ImageFilter.MaxFilter(9));o=Image.new('RGBA',im.size,(255,255,255,0));o.paste((255,255,255,255),(0,0),e);o.alpha_composite(im);o.putalpha(e);return o
def word(txt,like):
    """RunCN / RunWorld under the runner, in the plain bold of the series' own intro GIF, as wide as the Run50 mark."""
    from PIL import ImageFont
    f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',200);b=f.getbbox(txt);im=Image.new('RGBA',(b[2]-b[0],b[3]-b[1]),(0,0,0,0));ImageDraw.Draw(im).text((-b[0],-b[1]),txt,font=f,fill=(0,0,0,255))
    c=Image.new('RGBA',(round(im.height*like.width/like.height),im.height),(0,0,0,0));c.alpha_composite(im.resize((min(im.width,c.width),im.height)),((c.width-min(im.width,c.width))//2,0));return c
def frames(key):
    _,c0,c1,o,parts=RACES[key];A,B,live=base(key);g=Image.open(R/'tools/runners/img/light.gif');g.seek(g.n_frames-1);w=g.convert('RGBA').crop((0,280,280,335));w=w.crop(w.getbbox());w=word(o['word'],w) if 'word' in o else w;w=w.resize((212,round(212*w.height/w.width)),Image.LANCZOS)
    off,capoff=o.get('off',999),o.get('capoff',999);out=[];fj=flying('tee' if 'tee' in o else 'jacket',o) if 'off' in o else None;fc=flying('cap',o) if 'cap' in o else flying('visor',o) if 'visoroff' in o else None;capoff=o.get('visoroff',capoff)
    drop=[(s,layer(k,B)) for (_,k),(s,_) in zip(o.get('outfits',()),o.get('outfits',())[1:])]
    for t in range(N):
        i=t%12;im=(A[[k for s,k in o['days'] if s<=t][-1]] if 'days' in o else A[[k for s,k in o['outfits'] if s<=t][-1]] if 'outfits' in o else B if key=='sf' and t<off else A)[i]
        for (_,k0),(s,k1) in zip(o.get('days',()),o.get('days',())[1:]): # the next day's clothes fade in over the same stride
            if s-4<=t<s+4:im=Image.blend(A[k0][i],A[k1][i],(t-s+4.5)/8)
        if key=='ny' and t>=o['cape']:
            im=B[i].copy();c=o['cape']
            if t<c+4:y=[134,160,186,210][t-c];im.paste(A[i].crop((0,y,W,276)),(0,y))
        if 'ball' in o and t>=o['ball']+8:im=B[i].copy()
        ps=POSES.get(key);hand=None
        if ps and ps[1]<=t<ps[2]:
            v=min(ramp(t,ps[1]-1,ps[1]+5),1 if ps[2]==N else ramp(-t,-ps[2],-ps[2]+4));im,hand=live(i,ps[0],v)
        j=o.get('jacket') if t<off else None;h=o.get('cap') if t<capoff else None;L=o.get('lens');ln=L and mix(L[0],L[1],ramp(t,L[2]-4,L[2]+6));vz=o.get('visor') if t<o.get('visoroff',999) else None;bn=o.get('band');bn=bn and t<bn[1] and bn[0]
        if j or h or ln or vz or bn:im=worn(im,i,o,ln,j,h,bool(j and j[2]),vz,bn)
        bk,bd=sketch();fr,fd=sketch()
        for m,(x,y,l) in enumerate(((40,92,34),(24,140,46),(48,206,30))):
            s=(i*9+m*17)%30;bd.line(((x-s*.6)*Q,y*Q,(x-s*.6+l)*Q,y*Q),fill=(mix(c0,c1,t/N),(150,166,180),mix(mix(c0,(255,255,255),.35),mix(c1,(255,255,255),.35),t/N))[m],width=6*Q)
        for n,a,b in parts:sky(n,t,a,b,bd,fd)
        for start,s,sx,sy in((off,fj,146,136),(capoff,fc,150,52),*((s,z,146,136) for s,z in drop)):
            v=(t-start)/15
            if s and 0<=v<1:z=s.rotate(8+170*v,Image.BICUBIC);x=sx-225*v**1.15;y=sy-(120*v-70*v*v)*(.3 if s is fc else 1);fr.paste(z,(round((x-75)*Q),round((y-75)*Q)),z)
        if 'ball' in o and 0<=t-o['ball']<8: # a volunteer's pass comes in from the front and lands in his arm
            v=(t-o['ball'])/8;z=football().rotate(-200*(1-v),Image.BICUBIC);x,y=300-123*v,96+50*v-44*math.sin(v*math.pi);fr.paste(z,(round((x-30)*Q),round((y-30)*Q)),z)
        if 'ball' in o and hand:z=football();fr.paste(z,(round((hand[0]-28)*Q),round((hand[1]-42)*Q)),z)
        f=bk.resize((W,H),Image.LANCZOS);f.alpha_composite(im);f.alpha_composite(fr.resize((W,H),Image.LANCZOS));u=ramp(t,18,64);c=Image.new('RGBA',w.size,mix(c0,c1,u)+(255,));c.putalpha(w.getchannel('A'));f.alpha_composite(c,(44,290));out.append(edge(f))
    return out
def main(key,out=None):
    fr=frames(key);O=Path(out) if out else R/'assets'/RACES[key][0];O.mkdir(parents=True,exist_ok=True)
    REF=Image.new('RGB',(W*7,H),'white')
    for j in range(7):REF.paste(fr[2+j*13].convert('RGB'),(j*W,0))
    REF=REF.quantize(200 if 'days' in RACES[key][3] else 96,method=Image.Quantize.MEDIANCUT,dither=0);ps=[]
    for f in fr:q=f.convert('RGB').quantize(palette=REF,dither=0);q.paste(255,mask=f.getchannel('A').point(lambda v:0 if v else 255));q.info['transparency']=255;ps.append(q)
    ps[0].save(O/'runner.gif',save_all=True,append_images=ps[1:],duration=65,loop=0,transparency=255,disposal=2);fr[60].save(O/'runner-still.png');print(key,(O/'runner.gif').stat().st_size//1024,'KB',flush=True)
if __name__=='__main__':main(*sys.argv[1:])

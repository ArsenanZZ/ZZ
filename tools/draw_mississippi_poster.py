"""Simple three-colour Mississippi poster: one linocut palm bent by the race-day gale.

Usage: draw_mississippi_poster.py out.png [title font] [digit font]
"""
import io,sys
import cv2,numpy as np,resvg_py
from PIL import Image,ImageDraw,ImageFont
CREAM,TEAL,SAND=(248,236,208),(8,74,82),(232,164,44)
W,H,Q=1600,1000,2
h=lambda c:'#%02x%02x%02x'%c
P=lambda *p:'M'+' L'.join('%.1f %.1f'%tuple(q) for q in p)+'Z'
rnd=np.random.default_rng(40)
def bez(a,b,c,d,n=60):
    t=np.linspace(0,1,n)[:,None];a,b,c,d=map(np.array,(a,b,c,d))
    return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
def ribbon(p,w):
    d=np.gradient(p,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;n=np.stack([-d[:,1],d[:,0]],1)*np.asarray(w)[:,None]/2
    return P(*(p+n),*(p-n)[::-1])
def leaf(o,ang,l,w,bend=0):
    """One pointed leaflet."""
    t=np.linspace(0,1,14);a=ang+bend*t;s=np.stack([np.cumsum(np.cos(a)),np.cumsum(np.sin(a))],1)*l/14
    return ribbon(np.array(o)+s,w*np.sin(np.pi*np.clip(t*.8+.2,0,1))**.7+.4)
def frond(o,c1,c2,e,l,w=19,wind=.0):
    p=bez(o,c1,c2,e);out=[ribbon(p,np.linspace(11,3,len(p)))]
    for k in np.linspace(4,57,17).astype(int):
        d=p[min(k+1,59)]-p[k-1];a=np.arctan2(d[1],d[0]);f=k/59;s=l*(.62+.86*np.sin(np.pi*min(1,f*.8+.18)))*(1-.35*f)
        for sg in(-1,1):
            q=a+sg*(.7-.38*f)+rnd.uniform(-.06,.06);out.append(leaf(p[k],q*(1-wind)+.1*wind,s*rnd.uniform(.88,1.1)*(1 if sg>0 else .74),w,(.42 if sg>0 else .3)))
    ribs.append(ribbon(p[3:54],5*np.sin(np.pi*np.linspace(.1,1,51))+.4));return ' '.join(out)
ribs=[]
C=np.array((1105,268))
F=[((1010,170),(1120,70),(1270,96),92),((1150,130),(1300,60),(1470,92),104),((1200,190),(1360,150),(1568,206),108),
   ((1210,262),(1380,250),(1560,356),106),((1190,310),(1330,330),(1476,484),100),((1140,340),(1240,400),(1300,556),88),((1050,330),(1090,420),(1150,520),66)]
back=[0,2,5];palm=lambda ids:' '.join(frond(C,*F[i][:3],F[i][3]) for i in ids)
trunk=bez((905,800),(905,620),(985,430),(1105,262));tw=np.interp(np.linspace(0,1,60),[0,.08,.3,1],[74,58,44,34])
rings=[]
for k in range(3,58,3):
    d=trunk[k+1]-trunk[k-1];d=d/np.linalg.norm(d);n=np.array([-d[1],d[0]]);w=tw[k]/2;a=trunk[k]-n*w*1.05;b=trunk[k]+n*w*rnd.uniform(.25,.75);m=(a+b)/2-d*7
    rings.append('M%.1f %.1f Q%.1f %.1f %.1f %.1f Q%.1f %.1f %.1f %.1fZ'%(*a,*(m-d*3),*b,*(m+d*4),*a))
def gust(x,y,l,a,p,w):
    xs=np.linspace(x,x+l,70);t=np.linspace(0,1,70);ys=y+a*np.sin(xs/190+p)-10*t;return ribbon(np.stack([xs,ys],1),w*np.sin(np.pi*t)**.6+.5)
gusts=[gust(60,372,620,9,.4,9),gust(250,410,560,8,1.6,6),gust(28,470,330,7,2.6,6),gust(470,482,390,8,.2,9),gust(330,545,480,6,3,6),gust(1290,560,290,8,1,7),gust(1180,612,400,6,2,6)]
line=lambda f:[(x,f(x)) for x in range(-20,1641,10)]
sea=line(lambda x:596+5*np.sin(x/70))+[(1640,820),(-20,820)]
dune=line(lambda x:700-26*np.sin(x/330+.5)-8*np.sin(x/120))+[(1640,820),(-20,820)]
def wave(y,x0,x1,p,w):
    xs=np.linspace(x0,x1,80);t=np.linspace(0,1,80);return ribbon(np.stack([xs,y+6*np.sin(xs/46+p)],1),w*(.3+.7*abs(np.sin(xs/210+p)))*np.sin(np.pi*t)**.35+.4)
waves=[wave(618,-20,760,0,9),wave(622,980,1640,1,8),wave(643,180,1100,2,10),wave(660,-20,420,4,8),wave(650,1180,1640,3,8)]
ripples=[wave(*v) for v in((738,40,560,1,6),(757,300,840,3,7),(742,1050,1560,2,6),(764,1120,1640,5,7),(770,-20,280,0,6))]
grass=' '.join(leaf((x,y),-1.35+rnd.uniform(-.2,.5),rnd.uniform(70,130),9,1.1) for x,y in[(140+i*9,712) for i in range(9)]+[(1370+i*9,722) for i in range(10)]+[(838+i*8,706) for i in range(4)])
grains=''.join('<circle cx="%.0f" cy="%.0f" r="%.1f"/>'%(rnd.uniform(40,1560),678-abs(rnd.normal(0,60)),rnd.uniform(1.6,4)) for _ in range(90))
# lighthouse
L=305;lamp=[P((L-26,600),(L-15,452),(L+15,452),(L+26,600)),P((L-23,452),(L-23,444),(L+23,444),(L+23,452)),P((L-13,444),(L-13,418),(L+13,418),(L+13,444)),P((L-18,418),(L,398),(L+18,418))]
c,t,s=h(CREAM),h(TEAL),h(SAND);HX=17
def art():
    o=f'<path d="{P(*sea)}" fill="{t}"/><path d="{" ".join(waves)}" fill="{c}"/>'
    o+=f'<path d="{" ".join(gusts)}" fill="{s}"/>'
    o+=f'<path d="{" ".join(lamp)}" fill="{t}" stroke="{c}" stroke-width="7" paint-order="stroke"/><path d="{P((L-7,440),(L-7,423),(L+7,423),(L+7,440))}" fill="{s}"/><path d="{P((L-12,590),(L-6,470),(L-1,470),(L-4,590))}" fill="{c}"/>'
    o+=f'<path d="{P(*dune)}" fill="{s}" stroke="{c}" stroke-width="10" paint-order="stroke"/><path d="{" ".join(ripples)}" fill="{c}"/><g fill="{s}">{grains}</g>'
    o+=f'<path d="{grass}" fill="{t}"/>'
    o+=f'<path d="{palm(back)}" fill="{s}"/>'
    o+=f'<path d="{ribbon(trunk,tw)}" fill="{t}" stroke="{c}" stroke-width="14" stroke-linejoin="round" paint-order="stroke"/><path d="{" ".join(rings)}" fill="{c}"/>'
    o+=f'<path d="{palm([1,3,4,6])}" fill="{t}" stroke="{c}" stroke-width="5" paint-order="stroke"/><path d="{" ".join(ribs)}" fill="{c}"/>'
    return o
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W*Q}" height="{H*Q}" viewBox="0 0 {W} {H}"><defs>
<filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="2.4" xChannelSelector="R" yChannelSelector="G"/></filter>
<clipPath id="a"><rect x="17" y="17" width="{W-34}" height="765"/></clipPath></defs>
<rect width="{W}" height="{H}" fill="{c}"/><g clip-path="url(#a)"><g filter="url(#cut)">{art()}</g></g></svg>'''
im=Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg)))).convert('RGB').resize((W*Q,H*Q))
a=np.asarray(im).astype(float).copy()
CN=sys.argv[2] if len(sys.argv)>2 else 'C:/Windows/Fonts/NotoSerifSC-VF.ttf'
EN=sys.argv[3] if len(sys.argv)>3 else 'C:/Windows/Fonts/impact.ttf'
def words(txt,font,box,col,gap=0,fat=0):
    """Fit words into box, then roughen the edge a little, like cut lino."""
    global a
    x0,y0,x1,y1=[v*Q for v in box];f=ImageFont.truetype(font,600);g=[];wide=fat
    if '-VF' in font:f.set_variation_by_axes([900])
    for ch in txt:
        fat=3 if ch=='密' else wide
        m=Image.new('L',(900,900),0);ImageDraw.Draw(m).text((100,60),ch,font=f,fill=255,stroke_width=fat,stroke_fill=255);b=m.getbbox();g.append((m,b,ch))
    if ord(txt[0])>255:tiles=[m.crop(b).resize((600,640)) for m,b,_ in g];sp=int(gap)
    else:
        top=min(b[1] for m,b,ch in g if b);bot=max(b[3] for m,b,ch in g if b);tiles=[m.crop((b[0],top,b[2],bot)) if b else Image.new('L',(90,bot-top)) for m,b,_ in g];sp=int(gap)
    w=sum(t.width for t in tiles)+sp*(len(tiles)-1);row=Image.new('L',(w,tiles[0].height));x=0
    for q in tiles:row.paste(q,(x,0));x+=q.width+sp
    m=np.asarray(row.resize((x1-x0,y1-y0),Image.LANCZOS)).astype('float32')/255
    n=cv2.GaussianBlur(rnd.random(m.shape).astype('float32'),(0,0),5);n=(n-n.mean())/n.std()
    m=np.clip((cv2.GaussianBlur(m,(0,0),2)-.5+n*.05)*3.4+.5,0,1)[...,None];z=np.s_[y0:y1,x0:x1];a[z]=a[z]*(1-m)+np.array(col)*m
words('密西西比',CN,(48,52,868,308),TEAL,34,10)
R=lambda x0,y0,x1,y1,col:a.__setitem__(np.s_[y0*Q:y1*Q,x0*Q:x1*Q],col)
R(18,794,390,982,TEAL);R(1144,794,1582,982,TEAL);R(401,794,1133,982,SAND)
words('2026',EN,(58,818,350,958),CREAM,22);words('RUN50 40',EN,(1172,818,1554,958),CREAM,16)
words('比洛克西',CN,(452,812,1082,966),TEAL,60,8)
for x0,y0,x1,y1 in((12,12,W-12,17),(12,782,W-12,787),(12,12,17,987),(W-17,12,W-12,987)):R(x0,y0,x1,y1,TEAL)
n=cv2.GaussianBlur(rnd.random((H*Q,W*Q)).astype('float32'),(0,0),1.7);n=(n-n.mean())/n.std()
ink=(abs(a-np.array(CREAM)).max(2)>60);sp=np.clip((n-2.7)*2,0,.8)*ink;a=a*(1-sp[...,None])+np.array(CREAM)*sp[...,None]
g=cv2.GaussianBlur(rnd.random((H*Q,W*Q)).astype('float32'),(0,0),2.5);a+=((g-g.mean())/g.std()*2.4)[...,None]
Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((W,H),Image.LANCZOS).save(sys.argv[1])
# Homepage cover: same scene behind a rounded gold plaque rim (poster and cover stay separate files).
if len(sys.argv)>4:
    p=Image.open(sys.argv[1]).crop((17,17,W-17,H-17)).resize(((W-60)*Q,(H-60)*Q),Image.LANCZOS);c=Image.new('RGB',(W*Q,H*Q),'white')
    def ring(i,r,col):
        m=Image.new('L',c.size,0);ImageDraw.Draw(m).rounded_rectangle((i*Q,i*Q,(W-i)*Q-1,(H-i)*Q-1),r*Q,fill=255);c.paste(col,(0,0,*c.size),m) if isinstance(col,tuple) else c.paste(col,(0,0),m)
    ring(1,46,(92,58,14))
    for k in range(20):
        v=np.sin(np.pi*(k+1)/21)**1.3;ring(3+k,44-k,tuple(int(a+(b-a)*v) for a,b in zip((150,98,26),(250,214,128))))
    ring(23,24,(74,46,12));ring(26,21,(226,180,84));ring(30,18,TEAL)
    full=Image.new('RGB',c.size,TEAL);full.paste(p,((c.width-p.width)//2,(c.height-p.height)//2));ring(33,15,full)
    c.resize((W,H),Image.LANCZOS).save(sys.argv[4],quality=93)

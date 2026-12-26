"""Simple three-colour Maryland poster: one linocut blue crab, harbour water, the original lettering.

Replaces the poster half (top 1000 rows) of assets/baltimore-plain-20261226/poster-map.jpg.
Lettering is taken from assets/run50-baltimore-2026/poster.jpg and flattened to one colour.
"""
import io,sys
import cv2,numpy as np,resvg_py
from PIL import Image
OUT='assets/baltimore-plain-20261226/poster-map.jpg'
CREAM,NAVY,RED=(247,229,196),(12,42,70),(200,52,38)
W,H,Q=1600,1000,2
h=lambda c:'#%02x%02x%02x'%c
P=lambda *p:'M'+' L'.join('%g %g'%q for q in p)+'Z'
def smooth(pts,k=.5):
    n=len(pts);d='M%g %g'%pts[0]
    for i in range(n):
        a,b,c,e=pts[i-1],pts[i],pts[(i+1)%n],pts[(i+2)%n];k6=k/3
        d+=' C%g %g %g %g %g %g'%(b[0]+(c[0]-a[0])*k6,b[1]+(c[1]-a[1])*k6,c[0]-(e[0]-b[0])*k6,c[1]-(e[1]-b[1])*k6,*c)
    return d+'Z'
# left half of the crab; the right half is its mirror about x=870
legs=[smooth([(212,560),(186,640),(204,712),(264,768),(302,722),(252,668),(232,606)]),
 smooth([(282,760),(330,728),(440,744),(545,778),(608,826),(480,842),(340,826)]),
 smooth([(304,808),(206,826),(142,900),(160,946),(244,918),(300,866)]),
 smooth([(158,960),(214,952),(224,1082),(176,1018)],.35),
 smooth([(402,924),(426,872),(506,856),(596,878),(612,938),(544,986),(436,972)]),
 smooth([(306,936),(372,904),(428,950),(428,1034),(372,1086),(298,1078),(272,1010)]),
 smooth([(628,852),(712,908),(642,944),(612,900)],.3)]
arm=smooth([(300,624),(340,556),(392,532),(446,556),(512,612),(500,722),(392,700)],.45)
wrist=smooth([(262,418),(330,418),(368,474),(346,546),(290,606),(226,570),(196,498),(214,440)])
spines=[P((248,346),(202,432),(214,462),(258,410)),P((390,466),(368,528),(412,530)),P((430,518),(424,552),(462,560))]
hand='M276 400 C286 300 410 190 560 146 C660 116 780 108 840 152 C826 166 796 160 768 166 L744 188 L712 182 L690 204 L652 198 L632 226 L600 224 C580 250 556 262 540 280 C590 292 620 280 650 256 L674 262 L696 238 L722 246 L746 218 L774 222 C800 210 822 204 836 206 C806 268 700 318 640 352 C560 400 500 436 360 432 Z'
tipU='M536 250 C556 196 640 160 720 146 C770 138 812 140 840 152 C826 166 796 160 768 166 L744 188 L712 182 L690 204 L652 198 L632 226 L600 224 C580 250 556 262 540 280 Z'
tipL='M650 256 L674 262 L696 238 L722 246 L746 218 L774 222 C800 210 822 204 836 206 C806 268 720 306 652 344 C668 310 640 290 650 256 Z'
shellL=[(870,424),(846,442),(802,414),(784,456),(728,430),(716,472),(648,454),(642,502),(586,496),(590,542),(526,544),(542,590),(488,606),(414,636)]
body='M870 424 '+' '.join('L%g %g'%p for p in shellL[1:])+' C470 700 560 800 660 868 C730 910 800 916 870 916'
R=lambda x,y:(1740-x,y)
bodyfull='M'+' L'.join('%g %g'%p for p in shellL)+' C470 700 560 800 660 868 C730 910 800 916 870 916 C940 916 1010 910 1080 868 C1180 800 1270 700 1326 636 '+' '.join('L%g %g'%R(*p) for p in reversed(shellL[1:-1]))+'Z'
def cut(x1,y1,x2,y2,w):
    """One tapered gouge mark."""
    dx,dy=x2-x1,y2-y1;n=(dx*dx+dy*dy)**.5;nx,ny=-dy/n*w/2,dx/n*w/2;mx,my=(x1+x2)/2,(y1+y2)/2
    return 'M%g %g Q%g %g %g %g Q%g %g %g %gZ'%(x1,y1,mx+nx*2,my+ny*2,x2,y2,mx-nx*2,my-ny*2,x1,y1)
rnd=np.random.default_rng(37);J=lambda s:float(rnd.uniform(-s,s))
marks=[]
for i in range(11):                                   # light on the shell, fanning out
    x=596+i*25.5;y=640-172*(1-((870-x)/330)**2)**.5;marks.append(cut(x,y,x+(870-x)*.14,y+48+i*3.2,9))
for i in range(9):marks.append(cut(560+i*32,770+i*13+J(4),612+i*27,752+i*11+J(4),8))
for i in range(8):marks.append(cut(330+i*25,330-i*18+J(4),362+i*25,344-i*17+J(4),9))
for i in range(4):marks.append(cut(236+i*24,470+i*4,246+i*24,520+i*8,8))
for i in range(4):marks.append(cut(372+i*28,590+i*8,378+i*28,640+i*10,8))
for i in range(5):marks.append(cut(350+i*42,762+i*8,386+i*42,776+i*8,8))
for i in range(4):marks.append(cut(440+i*38,896+J(3),452+i*38,934,8))
for i in range(4):marks.append(cut(310+i*26,972+i*3,306+i*27,1030+i*2,8))
for i in range(3):marks.append(cut(196+i*30,876-i*12,188+i*32,906-i*10,5))
seam='M560 664 C640 616 720 616 752 640 C766 676 786 690 800 700 M800 700 C824 684 846 680 870 680 M800 700 C792 736 806 758 812 768 C790 800 772 830 768 858'
def half():
    c,n,r=h(CREAM),h(NAVY),h(RED);o=''
    for d in legs:o+=f'<path d="{d}" fill="{n}" stroke="{c}" stroke-width="13" paint-order="stroke"/>'
    for d in (arm,wrist):o+=f'<path d="{d}" fill="{n}" stroke="{c}" stroke-width="13" paint-order="stroke"/>'
    for d in spines:o+=f'<path d="{d}" fill="{r}" stroke="{c}" stroke-width="8" paint-order="stroke"/>'
    o+=f'<path d="{hand}" fill="{n}" stroke="{c}" stroke-width="13" paint-order="stroke"/><path d="{tipU}" fill="{r}"/><path d="{tipL}" fill="{r}"/><circle cx="520" cy="268" r="15" fill="{c}"/>'
    return o
top=f'<path d="{" ".join(marks)}" fill="{h(CREAM)}"/><path d="{seam}" fill="none" stroke="{h(CREAM)}" stroke-width="8" stroke-linecap="round"/>'
mir=lambda s:s+f'<g transform="translate(1740 0) scale(-1 1)">{s}</g>'
def wave(y,a,l,p,thick):
    up=[(x,y+a*np.sin(x/l+p)+a*.35*np.sin(x/l*2.3+p*2)) for x in range(-20,1640,20)]
    dn=[(x,yy+thick*(.35+.65*abs(np.sin(x/330+p*1.7)))) for x,yy in reversed(up)]
    return P(*up,*dn)
sea=[(x,628+15*np.sin(x/150+.6)+6*np.sin(x/61)) for x in range(-20,1640,10)]+[(1640,800),(-20,800)]
waves=''.join(f'<path d="{wave(*v)}" fill="{h(CREAM)}"/>' for v in((662,11,150,.9,9),(696,12,170,2.2,15),(733,11,190,3.9,10),(764,9,210,5.2,12)))
A=(17,17,W-17,782) # art panel
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W*Q}" height="{H*Q}" viewBox="0 0 {W} {H}"><defs>
<filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="2" xChannelSelector="R" yChannelSelector="G"/></filter>
<clipPath id="a"><rect x="{A[0]}" y="{A[1]}" width="{A[2]-A[0]}" height="{A[3]-A[1]}"/></clipPath></defs>
<rect width="{W}" height="{H}" fill="{h(CREAM)}"/><g clip-path="url(#a)"><g filter="url(#cut)"><path d="{P(*sea)}" fill="{h(NAVY)}"/>{waves}
<g transform="translate(652 116) scale(.592)">{mir(half())}<path d="{bodyfull}" fill="{h(NAVY)}" stroke="{h(CREAM)}" stroke-width="14" stroke-linejoin="round" paint-order="stroke"/>{mir(top)}</g></g></g></svg>'''
im=Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg)))).convert('RGB').resize((W*Q,H*Q))
a=np.asarray(im).astype(float).copy()
# lettering
src=np.asarray(Image.open('assets/run50-baltimore-2026/poster.jpg').convert('RGB'));big=cv2.resize(src,(W*Q,H*Q),interpolation=cv2.INTER_CUBIC)
def clean(m):
    m=cv2.GaussianBlur(m.astype('float32'),(0,0),2.2);return np.clip((m-.5)*3+.5,0,1)[...,None]
lum=big.max(2);blue=big[...,2].astype(int)
b=(lum>150).astype('uint8');b[Q*330:]=0
b=cv2.erode(b,np.ones((5,5),'uint8'));_,lab,st,_=cv2.connectedComponentsWithStats(b,connectivity=4)
# title strokes: bright islands closed in by the dark outline
ids=[i for i in range(1,len(st)) if st[i][4]>1500*Q and 30*Q<=st[i][0] and st[i][0]+st[i][2]<850*Q and st[i][1]>22*Q and st[i][1]+st[i][3]<312*Q and np.median(blue[lab==i])>140]
if '-v' in sys.argv:print([tuple(int(v)//Q for v in st[i]) for i in ids])
t=cv2.dilate(np.isin(lab,ids).astype('uint8'),np.ones((9,9),'uint8'));t=clean(t);a=a*(1-t)+np.array(NAVY)*t
for (x0,x1),col in(((15,389),NAVY),((400,1135),RED),((1146,1586),NAVY)):
    Y0,Y1=792,980;s=np.s_[Y0*Q:Y1*Q,x0*Q:x1*Q];m=(lum[s]>158)&(blue[s]>95);m=cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_CLOSE,np.ones((7,7),'uint8'))
    m[:3*Q]=0;m[-3*Q:]=0;m[:,:3*Q]=0;m[:,-3*Q:]=0;m=clean(m);a[s]=np.array(col)*(1-m)+np.array(CREAM)*m
for x0,y0,x1,y1 in((12,12,W-12,17),(12,782,W-12,786),(12,12,17,786),(W-17,12,W-12,786)):a[y0*Q:y1*Q,x0*Q:x1*Q]=NAVY
# print texture: missed ink specks and paper tooth
n=cv2.GaussianBlur(rnd.random((H*Q,W*Q)).astype('float32'),(0,0),1.7);n=(n-n.mean())/n.std()
ink=(abs(a-np.array(CREAM)).max(2)>60);sp=np.clip((n-2.75)*2,0,.8)*ink;a=a*(1-sp[...,None])+np.array(CREAM)*sp[...,None]
g=cv2.GaussianBlur(rnd.random((H*Q,W*Q)).astype('float32'),(0,0),2.5);a+=((g-g.mean())/g.std()*2.4)[...,None]
o=Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((W,H),Image.LANCZOS)
if '-t' in sys.argv:o.save(sys.argv[-1])
else:
    full=Image.open(OUT).convert('RGB');full.paste(o,(0,0));full.save(OUT,quality=93,subsampling=0);print(full.size)

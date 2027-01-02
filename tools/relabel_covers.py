"""Change only the number plate on the older RunCN covers (user 2027-01-02: RunCN counts finished full marathons; halves go to Travel).
The old letters are painted over from the plate around them, the new ones get the old letters' colour and bevel. Everything else in the picture stays.
Always starts from the covers of commit BASE, so it can be run again. Usage: python tools/relabel_covers.py <out folder, or "site" to write in place>"""
import io,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1];BASE='6304042f'
J=lambda a,b,c,d:('j',(a,b,c,d)) # box on the 630 px wide enlargement of the corner from 62% / 76%
E=lambda a,b,c,d:('e',(a,b,c,d)) # box on a 316x178 thumbnail
M='cover-medal-%s.jpg';H='home-running-16x9/%s.webp'
ITEMS=[(M%'dalian-trail',J(250,10,578,145),'RUNCN 11'),(M%'guilin',J(210,30,572,180),'RUNCN 13'),(M%'guiyang-marathon-climb',J(222,28,602,192),'RUNCN 10'),(M%'haikou-marathon',J(202,60,578,200),'TRAVEL'),
 (M%'harbin-marathon',J(232,38,575,175),'RUNCN 3'),(M%'hk',J(207,36,568,172),'RUNCN 14'),(M%'lanzhou-marathon',J(225,10,565,165),'RUNCN 9'),(M%'ningbo-dongqian-lake-marathon',J(217,28,573,178),'RUNCN 12'),
 (M%'shanghai-vertical-marathon',J(247,23,577,183),'TRAVEL'),(M%'west-lake-half-marathon',J(208,38,577,190),'TRAVEL'),(M%'wuhan-graduation',J(248,12,560,155),'TRAVEL'),(M%'wuhan-han-marathon',J(238,2,553,138),'RUNCN 8'),
 (M%'wuhan-marathon-2018',J(212,5,568,152),'RUNCN 8'),(M%'wuhan-wuxi-marathon-notes',J(238,12,568,172),'RUNCN 7'),(M%'xiamen-marathon',J(225,15,586,172),'RUNCN 6'),(M%'xian-city-wall-marathon',J(208,5,562,148),'TRAVEL'),
 (M%'xiangyang',J(212,12,556,138),'RUNCN 8'),('runcn-chuxiong-cover-20261011.jpg',J(145,2,604,188),'RUNCN 15'),('runcn-harbin-2026/cover.jpg',J(96,-8,600,212),'RUNCN 3'),('runcn-lhasa-cover-20261011.jpg',J(125,3,580,180),'RUNCN 16'),
 ('runcn-liupanshui-cover-20261009.jpg',J(150,3,570,160),'RUNCN 10'),('runcn-qinghai-cover-20261011.jpg',J(104,14,606,212),'RUNCN 17'),
 (H%'steel-tank-story',E(243,141,309,166),'RUNCN'),(H%'three-city-pilgrimage',E(234,146,307,169),'RUNCN'),(H%'xiamen-marathon',E(238,147,305,168),'RUNCN 6'),(H%'wuhan-wuxi-marathon-notes',E(239,141,308,166),'RUNCN 7'),
 (H%'wuhan-marathon-2018',E(236,146,306,165),'RUNCN 8'),(H%'xian-city-wall-marathon',E(237,146,305,166),'TRAVEL'),(H%'lanzhou-marathon',E(237,145,308,167),'RUNCN 9'),(H%'guiyang-marathon-climb',E(240,149,308,170),'RUNCN 10'),
 (H%'haikou-marathon',E(232,151,308,172),'TRAVEL'),(H%'wuhan-han-marathon',E(240,141,306,163),'RUNCN 8'),(H%'dalian-trail',E(240,143,308,166),'RUNCN 11'),(H%'wuhan-graduation',E(243,149,308,171),'TRAVEL'),
 (H%'harbin-marathon',E(238,147,310,170),'RUNCN 3'),(H%'west-lake-half-marathon',E(241,146,308,169),'TRAVEL'),(H%'xiangyang-marathon-faithful-v2',E(234,136,294,155),'RUNCN 8')]
# RunWorld counts countries (user 2027-01-02)
for n,z,jb,eb in(('singapore-sundown-marathon',2,(185,55,578,165),(219,140,306,165)),('bangkok-marathon',3,(165,60,585,165),(231,146,310,168)),('mexico',5,(212,52,572,160),(229,142,306,164)),('pisa',6,(180,42,560,150),(228,143,309,165))):
    s='RUN WORLD 0%d'%z if n=='pisa' else 'RUNWORLD 0%d'%z;h=n if n.endswith('marathon') else n+'-marathon'
    ITEMS+=[(M%n,J(*jb),s),(M%('en-'+n),J(*jb),s),(H%h,E(*eb),s)]
def relabel(name,box,text):
    im=Image.open(io.BytesIO(subprocess.run(['git','show',f'{BASE}:assets/{name}'],cwd=R,capture_output=True,check=True).stdout)).convert('RGB');W,Ht=im.size;kind,b=box
    if kind=='j':k=.38*W/630;x0,y0,x1,y1=[int(v) for v in(.62*W+b[0]*k,.76*Ht+b[1]*k,.62*W+b[2]*k,.76*Ht+b[3]*k)]
    else:k=W/316;x0,y0,x1,y1=[int(v*k) for v in b]
    a=np.asarray(im).copy();c=a[y0:y1,x0:x1].copy();lum=cv2.cvtColor(c,cv2.COLOR_RGB2GRAY).astype(float);h,w=lum.shape
    t,_=cv2.threshold(lum.astype(np.uint8),0,255,cv2.THRESH_OTSU);hi=lum>t;ring=np.r_[hi[:3].ravel(),hi[-3:].ravel()];m=(hi if ring.mean()<.5 else ~hi).astype(np.uint8) # letters: the side that is not the plate
    n,lab,st,_=cv2.connectedComponentsWithStats(m);keep=[i for i in range(1,n) if st[i,3]>.3*h and st[i,0]>1 and st[i,0]+st[i,2]<w-1 and st[i,2]<.5*w];m=np.isin(lab,keep).astype(np.uint8)
    assert m.any(),(name,'no letters found in the box')
    ys,xs=np.where(m);bx0,bx1,by0,by1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;bh=by1-by0
    # letter colour row by row, from the inside of the old letters
    ins=cv2.erode(m,np.ones((3,3),np.uint8));col=np.zeros((h,3))
    good=[y for y in range(by0,by1) if ins[y].sum()>4];vals=np.array([np.median(c[y][ins[y]>0],0) for y in good]);col[:]=np.stack([np.interp(np.arange(h),good,cv2.GaussianBlur(vals[:,i:i+1].astype(np.float32),(1,0),sigmaX=0.1,sigmaY=max(2,bh/18)).ravel()) for i in range(3)],1)
    hole=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(bh*.085)+3,)*2));hole[:2]=hole[-2:]=0
    plate=c[hole==0];base=cv2.inpaint(c,hole,5,cv2.INPAINT_TELEA).astype(np.float32);base=np.where(hole[...,None]>0,cv2.GaussianBlur(base,(0,0),bh/9),base)
    g=np.random.default_rng(3).normal(0,1,(h,w,1)).astype(np.float32);base+=np.where(hole[...,None]>0,g*min(4,plate.std()*.15),0)
    heavy=m[by0:by1,bx0:bx1].mean()>.5;q=4;f=ImageFont.truetype('C:/Windows/Fonts/'+('impact.ttf' if heavy else 'bahnschrift.ttf'),600)
    if not heavy:f.set_variation_by_axes([700,75])
    l,tp,r,bt=f.getbbox(text);g=Image.new('L',(r-l,bt-tp));ImageDraw.Draw(g).text((-l,-tp),text,font=f,fill=255)
    old=(bx1-bx0)/bh;tw=min(bx1-bx0,bh*(r-l)/(bt-tp)*(1 if heavy else .92)) if len(text)<8 or text[-2]==' ' else bx1-bx0
    if text=='TRAVEL':tw=(bx1-bx0)*.84
    if text=='RUNCN':tw=(bx1-bx0)*.72
    tw=int(tw);g=g.resize((tw,bh),Image.LANCZOS);layer=Image.new('L',(w,h));layer.paste(g,((bx0+bx1-tw)//2,by0));n_=np.asarray(layer).astype(np.float32)/255
    u=(n_>.5).astype(np.uint8);d=cv2.distanceTransform(u,cv2.DIST_L2,5);lim=max(1.5,bh*.045);hg=cv2.GaussianBlur(np.minimum(d,lim),(0,0),.7);gy,gx=np.gradient(hg);nn=np.sqrt(gx*gx+gy*gy+1);lit=(gx+gy*1.25)/nn
    s=max(1,int(bh*.045));sh=cv2.GaussianBlur(np.roll(n_,(s,s),(0,1)),(0,0),bh*.04);edge=cv2.GaussianBlur(cv2.dilate(n_,np.ones((3,3))),(0,0),.7)
    o=base*(1-.55*sh*(1-n_))[...,None];o=o*(1-.55*edge[...,None]*(1-n_[...,None]))
    flat=np.abs(vals-np.median(vals,0)).mean();face=col[:,None,:]+(lit*(70 if not heavy else 55))[...,None];o=o*(1-n_[...,None])+face*n_[...,None]
    a[y0:y1,x0:x1]=np.clip(o,0,255);return Image.fromarray(a)
if __name__=='__main__':
    out=Path(sys.argv[1]) if sys.argv[1]!='site' else R/'assets'
    def one(it):
        name,box,text=it
        try:im=relabel(name,box,text)
        except AssertionError as e:print(e);return
        p=out/name;p.parent.mkdir(parents=True,exist_ok=True);im.save(p,quality=93,**({'method':4} if name.endswith('webp') else {'subsampling':0}))
    with ThreadPoolExecutor(6) as ex:list(ex.map(one,ITEMS))
    if sys.argv[1]!='site':
        S=Image.new('RGB',(5*385,-(-len(ITEMS)//5)*120),'white')
        for i,(n,_,_) in enumerate(ITEMS):
            if not (out/n).exists():continue
            im=Image.open(out/n);W,H_=im.size;c=im.crop((int(W*.6),int(H_*.74),W,H_));c=c.resize((380,int(c.height*380/c.width)));S.paste(c.crop((0,0,380,118)),(i%5*385,i//5*120))
        S.save(out/'sheet.jpg',quality=92)

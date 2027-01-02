"""Homepage cover from the in-article poster: same scene and words, embossed like a metal licence plate with a round rim.
Usage: python tools/plate_cover.py <mississippi|tulsa|guangan|yichang|changsha> out.jpg"""
import sys
import numpy as np, cv2
from PIL import Image
W,H=1600,1000;M=34;Rr=58
SRC=dict(harbin18=('assets/harbin2018-plain-20270218/poster-map.jpg',(206,210,216)),harbin17=('assets/harbin2017-plain-20270205/poster-map.jpg',(214,166,70)),hefei17=('assets/hefei-plain-20270204/poster-map.jpg',(214,166,70)),ordos17=('assets/ordos-plain-20270203/poster-map.jpg',(214,166,70)),mississippi=('assets/mississippi-plain-20261226/poster-map.jpg',(214,166,70)),tulsa=('assets/tulsa-plain-20261231/poster-map.jpg',(206,210,216)),guangan=('assets/guangan-plain-20270128/poster-map.jpg',(214,166,70)),yichang=('assets/yichang-plain-20270129/poster-map.jpg',(206,210,216)),changzhi17=('assets/changzhi-plain-20270202/poster-map.jpg',(206,210,216)),wuhan17=('assets/wuhan2017-plain-20270201/poster-map.jpg',(206,210,216)),yuanan=('assets/yuanan-plain-20270131/poster-map.jpg',(214,166,70)),changsha=('assets/changsha-plain-20270130/poster-map.jpg',(206,210,216)))
def rr(m,r):
    a=np.zeros((H,W),np.uint8);cv2.rectangle(a,(m+r,m),(W-1-m-r,H-1-m),255,-1);cv2.rectangle(a,(m,m+r),(W-1-m,H-1-m-r),255,-1)
    for x in(m+r,W-1-m-r):
        for y in(m+r,H-1-m-r):cv2.circle(a,(x,y),r,255,-1,cv2.LINE_AA)
    return a
def light(h,k):
    gy,gx=np.gradient(h);n=np.sqrt(gx*gx+gy*gy+1);return ((gx+gy*1.25)/n)*k
def build(key):
    p,rim=SRC[key];im=np.asarray(Image.open(p).convert('RGB').crop((0,0,W,H)))
    # drop the flat poster frame, fit the picture inside the rim
    c=22;im=cv2.resize(im[c:H-c,c:W-c],(W-2*M,H-2*M),interpolation=cv2.INTER_AREA);a=np.zeros((H,W,3),np.uint8);a[M:H-M,M:W-M]=im
    s=cv2.bilateralFilter(a,9,60,9).astype(int);R,G,B=s[...,0],s[...,1],s[...,2]
    cream=(R>205)&(G>195)&(B>160);gold=(R>190)&(G>130)&(G<205)&(B<110);rail=int(H*.775)
    up=np.zeros((H,W),bool)
    if key=='tulsa':up=cream|gold
    elif key in('guangan','yichang','changsha','yuanan','wuhan17','changzhi17','ordos17','hefei17','harbin17','harbin18'):
        # the flat posters: cream shapes, the title and the city name, and one main shape stand up; everything else stays flat
        # key: (title colour, colour of the city name, [(colour of the main shape, x0, y0, x1, y1)])
        near=lambda c,d=58:np.abs(s-np.array(c)).sum(2)<d;y0=np.arange(H)[:,None];x0=np.arange(W)[None];box=lambda a,b,c,d:(x0>W*a)&(y0>H*b)&(x0<W*c)&(y0<H*d)
        PALE_,INK_,main={'yuanan':((250,240,214),(24,58,52),[]),'wuhan17':((244,238,222),(22,34,54),[((232,178,58),.5,0,1,.6)]),'changzhi17':((252,232,190),(44,26,28),[((246,190,86),.45,0,1,.75)]),
         'ordos17':((252,236,208),(20,20,46),[]),'guangan':((246,234,208),(30,26,32),[((30,26,32),.42,.2,.69,.64)]),'yichang':((250,242,220),(16,50,60),[((204,76,48),.5,.3,.72,.72)]),
         'changsha':((250,242,222),(32,52,56),[((232,118,36),.45,0,.9,.68),((62,112,74),.6,0,.9,.2)]),'harbin17':((252,240,222),(20,58,54),[]),'harbin18':((255,246,226),(18,34,70),[((226,160,86),0,.3,1,.75)]),'hefei17':((250,240,216),(28,40,48),[((200,52,38),.5,0,.95,.6)])}[key]
        up=near(PALE_,44)|(near(INK_,90)&box(0,0,.36,.37)&(key in('yuanan','yichang','changsha','hefei17','harbin17')))|(near(INK_,90)&box(.26,.79,.7,1))
        for c_,*b_ in main:
            w_=near(c_,80)&box(*b_)
            if key=='guangan':w_=cv2.morphologyEx(w_.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19)))>0 # the wood grain leaves pinholes in the black cat
            up|=w_
        if key in('hefei17','yichang','changsha','harbin17','harbin18'):up[rail:]=near(PALE_,70)[rail:] # pale city name on a coloured panel
    else:
        dark=(R<70)&(G<125);up[:rail]=dark[:rail]|gold[:rail];up[rail:]=cream[rail:]
        mid=(np.arange(W)>W*.25)&(np.arange(W)<W*.71);up[rail:,mid]=dark[rail:,mid]
    m=cv2.morphologyEx(up.astype(np.uint8)*255,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));m=cv2.GaussianBlur(m,(0,0),1.6);m=(m>127).astype(np.uint8)*255
    if key=='mississippi':  # sea and sand stay flat, only the palm trunk rises there
        flat=np.zeros((H,W),bool);flat[int(H*.588):int(H*.772)]=True
        y0=np.arange(H)[:,None];x0=np.arange(W)[None];trunk=(x0>957-y0*.106)&(x0<1030-y0*.13);m[flat&(~trunk|gold)]=0
    n,lab,st,_=cv2.connectedComponentsWithStats(m);m=np.where(st[:,4][lab]>700,m,0).astype(np.uint8)
    d=cv2.distanceTransform(m,cv2.DIST_L2,5);h=cv2.GaussianBlur(np.minimum(d,10).astype(np.float32),(0,0),1.3)
    f=a.astype(np.float32)
    sh=cv2.GaussianBlur(np.roll(m,(9,8),(0,1)),(0,0),6).astype(np.float32)/255;out=1-m/255.
    f*=(1-.55*sh*out)[...,None]
    edge=cv2.dilate(m,np.ones((7,7),np.uint8));e=((edge>0)&(m==0)).astype(np.float32);e=cv2.GaussianBlur(e,(0,0),.8)
    f=f*(1-.75*e[...,None])+np.array((30,22,18))*.75*e[...,None]
    f+=(light(h,62)*(m/255.))[...,None]
    y=np.linspace(0,1,H)[:,None];f*=(1.07-.16*y)[...,None]
    # metal rim
    o,i=rr(3,Rr),rr(M+2,Rr-26);ring=np.clip(o.astype(np.float32)-i,0,255)/255
    t=cv2.distanceTransform((o>127).astype(np.uint8),cv2.DIST_L2,5);prof=np.sin(np.clip(t/(M),0,1)*np.pi*2)*5+np.sin(np.clip(t/M,0,1)*np.pi)*9
    lm=light(cv2.GaussianBlur(prof.astype(np.float32),(0,0),1.5),115)
    x=np.linspace(0,1,W)[None];sheen=18*np.sin((x+y)*9)
    metal=np.array(rim,np.float32)[None,None]+(lm+sheen)[...,None]
    inner=cv2.GaussianBlur(255-i,(0,0),11).astype(np.float32)/255;f*=(1-.55*inner)[...,None]
    f=f*(1-ring[...,None])+metal*ring[...,None];k=(o/255.)[...,None];f=f*k+255*(1-k)
    return Image.fromarray(np.clip(f,0,255).astype(np.uint8))
if __name__=='__main__':build(sys.argv[1]).save(sys.argv[2],quality=92,subsampling=0)

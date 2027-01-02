"""Homepage cover from the in-article poster: same scene and words, embossed like a metal licence plate with a round rim.
Usage: python tools/plate_cover.py <mississippi|tulsa|guangan|yichang|changsha> out.jpg"""
import sys
import numpy as np, cv2
from PIL import Image
W,H=1600,1000;M=34;Rr=58
SRC=dict(hefei17=('assets/hefei-plain-20270204/poster-map.jpg',(214,166,70)),ordos17=('assets/ordos-plain-20270203/poster-map.jpg',(214,166,70)),mississippi=('assets/mississippi-plain-20261226/poster-map.jpg',(214,166,70)),tulsa=('assets/tulsa-plain-20261231/poster-map.jpg',(206,210,216)),guangan=('assets/guangan-plain-20270128/poster-map.jpg',(214,166,70)),yichang=('assets/yichang-plain-20270129/poster-map.jpg',(206,210,216)),changzhi17=('assets/changzhi-plain-20270202/poster-map.jpg',(206,210,216)),wuhan17=('assets/wuhan2017-plain-20270201/poster-map.jpg',(206,210,216)),yuanan=('assets/yuanan-plain-20270131/poster-map.jpg',(214,166,70)),changsha=('assets/changsha-plain-20270130/poster-map.jpg',(206,210,216)))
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
    elif key in('guangan','yichang','changsha','yuanan','wuhan17','changzhi17','ordos17','hefei17'):
        up=cream|gold;k=(R<60)&(G<70)&(B<80)
        if key=='yichang':up[:rail,:int(W*.34)]|=k[:rail,:int(W*.34)];up[rail:,:int(W*.25)]|=k[rail:,:int(W*.25)]
        if key=='yuanan':up=cream|((R>215)&(G<120));up[rail:]|=((R>190)&(G>130)&(B<120))[rail:]&(np.arange(W)>W*.26)[None];up[rail:,int(W*.7):]&=cream[rail:,int(W*.7):];up[:rail,:int(W*.31)]|=k[:rail,:int(W*.31)];up[rail:,:int(W*.25)]|=k[rail:,:int(W*.25)]
        if key=='wuhan17': # title, canopy, pagoda roofs and bridge; the panel of the year and its dark figures are told apart by place
            x0=np.arange(W)[None];up=(cream&((G<235)|(B<238)))|((R>205)&(G>140)&(B<110));up[:int(H*.64),int(W*.3):int(W*.96)]&=~((B>225)&(R<215))[:int(H*.64),int(W*.3):int(W*.96)];up[rail:,:int(W*.25)]=((R<90)&(B<150))[rail:,:int(W*.25)]
        if key=='changzhi17': # dark title and year, the roofs, the pale sun, the lime city name
            w0=np.arange(W)[None];up=cream|((R<80)&(G>80)&(G<150)&(B>70)&(B<140));up[:rail,:int(W*.31)]|=((R<85)&(G<75))[:rail,:int(W*.31)];up[int(H*.33):rail,:int(W*.455)]=False;up[:int(H*.06)]&=(w0>W*.4);up[rail:]=cream[rail:]&(w0>W*.7);up[rail:,:int(W*.25)]|=((R<110)&(G<90))[rail:,:int(W*.25)];up[rail:]|=((R>150)&(G>170)&(B<130))[rail:]&(w0>W*.25)&(w0<W*.71)
        if key=='ordos17': # title and stars, the yurt and the pale camels, the melon; the sand stays flat
            up=cream|((R>215)&(G>180)&(G<235)&(B<130));up[:int(H*.46),int(W*.55):int(W*.93)]|=((R>200)&(G<110)&(B<120))[:int(H*.46),int(W*.55):int(W*.93)];up[rail:,:int(W*.25)]|=k[rail:,:int(W*.25)]
        if key=='hefei17': # title, white walls, the red sun with its crayfish sunk in, the words of the panels
            w0=np.arange(W)[None];up=cream|((R>165)&(G<90)&(B<80)&(np.arange(H)[:,None]<H*.6));up[:int(H*.37),:int(W*.34)]|=k[:int(H*.37),:int(W*.34)]
        if key=='guangan':up[:rail]|=k[:rail]
        if key=='changsha':up|=(R>225)&(G>110)&(G<175)&(B<90)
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

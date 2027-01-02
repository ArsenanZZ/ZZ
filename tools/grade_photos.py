"""grade2.py <article> [ids...]: level, crop and colour one article's photos from the untouched originals.
Plan line: id dir:srcno [x0,y0,x1,y1] [pre=x0,y0,x1,y1 crop before levelling] [rot=deg, + when uprights lean right, - when they lean left] [vk=deg, keystone]
  [k=sun|rain|water|night|indoor|food|face|paper] [ev=] [haze=0..1] [wb=] [vib=] [warm=] [dn=] [grey=0..1, takes the lilac or cream out of a cloudy sky; .85 for k=rain] [flip=1, turns a mirrored selfie back so writing reads right]
Order follows the tutorials: level -> crop -> white balance -> haze -> light -> colour -> a touch of sharpening.
Light, colour and geometry only: nothing in a picture is added, removed or reshaped."""
import sys;from pathlib import Path;from concurrent.futures import ThreadPoolExecutor
import numpy as np,cv2
from PIL import Image,ImageOps,ImageDraw
n=sys.argv[1];only=set(sys.argv[2:]);W=np.array([.299,.587,.114],np.float32);cv2.setNumThreads(2)
I={p.parent.name:dict(l.split('\t') for l in p.read_text('utf8').strip().split('\n')) for p in Path('.').glob('*/index.txt')}
O=Path(f'G6/{n}');O.mkdir(parents=True,exist_ok=True)
# The look of the author's own edits: true blacks, clean whites, neutral grey, real colour. No colour cast, no lifted-shadow "film" look.
# mid: brightness wanted in the middle; con: global contrast; veil: how much flat grey veil to clear; lift: shadow help for backlit people; wb: how far greys go to neutral
K=dict(field=dict(mid=.56,con=.42,veil=.45,lift=.85,vib=.22,wb=.60),
       dawn=dict(mid=.33,con=.48,veil=.20,lift=.15,vib=.16,wb=.20),
       sun=dict(mid=.46,con=.50,veil=.55,lift=.25,vib=.16,wb=.55),
       water=dict(mid=.47,con=.45,veil=.50,lift=.15,vib=.20,wb=.45),
       rain=dict(mid=.46,con=.45,veil=.40,lift=.20,vib=.16,wb=.55),
       night=dict(mid=.22,con=.30,veil=.10,lift=.05,vib=.08,wb=.25),
       indoor=dict(mid=.43,con=.35,veil=.25,lift=.20,vib=.08,wb=.60),
       food=dict(mid=.47,con=.35,veil=.20,lift=.15,vib=.14,wb=.40),
       face=dict(mid=.49,con=.30,veil=.45,lift=.30,vib=.06,wb=.55),
       paper=dict(mid=.52,con=.30,veil=.20,lift=.10,vib=.08,wb=.60))
S=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def gf(g,p,r,e):
    b=lambda x:cv2.boxFilter(x,-1,(2*r+1,2*r+1),borderType=cv2.BORDER_REFLECT);mg,mp=b(g),b(p);a=(b(g*p)-mg*mp)/(b(g*g)-mg*mg+e);return b(a)*g+b(mp-a*mg)
def fit(a):
    # out-of-range colour loses colour, never light: folds in a red shirt stay visible
    Y=np.clip(a@W,0,1)[...,None];d=a-Y;u=np.maximum(np.maximum(d[...,0],d[...,1]),d[...,2])[...,None];v=-np.minimum(np.minimum(d[...,0],d[...,1]),d[...,2])[...,None]
    k=np.minimum(1,np.minimum((1-Y)/np.maximum(u,1e-4),Y/np.maximum(v,1e-4)));return Y+d*k
def level(m,o):
    r,v,s0=float(o.get('rot',0)),float(o.get('vk',0)),float(o.get('sk',0))   # sk: level a facade seen from the side (deg, + when it falls to the right)
    if not(r or v or s0):return m
    a=np.asarray(m);h,w=a.shape[:2];c,s=np.cos(np.radians(r)),np.sin(np.radians(r));cx,cy=w/2,h/2
    R=np.array([[1,0,cx],[0,1,cy],[0,0,1.]])@np.array([[c,s,0],[-s,c,0],[0,0,1.]])@np.array([[1,0,-cx],[0,1,-cy],[0,0,1.]])
    p=np.radians(v)/w;P=np.array([[1,0,cx],[0,1,cy],[0,0,1.]])@np.array([[1,0,0],[0,1,0],[0,-p,1.]])@np.array([[1,0,-cx],[0,1,-cy],[0,0,1.]])
    K0=np.array([[1,0,cx],[0,1,cy],[0,0,1.]])@np.array([[1,0,0],[-np.tan(np.radians(s0)),1,0],[0,0,1.]])@np.array([[1,0,-cx],[0,1,-cy],[0,0,1.]]);H=K0@P@R;out=cv2.warpPerspective(a,H,(w,h),flags=cv2.INTER_LANCZOS4);mask=cv2.erode(cv2.warpPerspective(np.full((h,w),255,np.uint8),H,(w,h),flags=cv2.INTER_NEAREST),np.ones((3,3)))
    for k in np.linspace(0,.30,121):                      # largest centred window without empty corners
        x0,y0=int(w*k)+2,int(h*k)+2
        if min(mask[y0,x0:w-x0].min(),mask[h-y0-1,x0:w-x0].min(),mask[y0:h-y0,x0].min(),mask[y0:h-y0,w-x0-1].min())>0:break
    return Image.fromarray(out[y0:h-y0,x0:w-x0])
def look(m,o):
    p=K[o.get('k','sun')];f=lambda k:float(o.get('n'+k,p[k]))
    a=np.asarray(m).astype(np.float32)/255;h,w=a.shape[:2];R=max(h,w)
    mx,mn=a.max(2),a.min(2);g=(mx-mn<.14)&(mx>.15)&(mx<.95)
    if g.mean()>.05:
        c=np.median(a[g],0);c=c/(c@W);a=np.clip(a*np.clip(1/c,.86,1.16)[None,None]**f('wb'),0,1)
    # veil: haze or lens flare is a smooth layer of light on top; take part of it off, smoothly
    dk=cv2.erode(a.min(2),np.ones((R//60|1,R//60|1)));v=cv2.GaussianBlur(gf(a@W,dk,R//12,2e-3).astype(np.float32),(0,0),R/40);v=np.clip(v,0,.55)*f('veil')
    a=fit(np.clip((a-v[...,None])/(1-v[...,None]),0,1))
    L=a@W;lo,hi=(float(x) for x in np.percentile(L[::2,::2],(.5,99.6)));lo=min(lo,.16);hi=max(hi,.62 if o.get('k')!='night' else .8)
    N=np.clip((L-lo)/(hi-lo)*.985+.008,0,1)                                   # black is black, white is white
    md=float(np.median(N));G=float(np.clip(np.log(f('mid'))/np.log(np.clip(md,.05,.9)),.55,1.20));N=N**G
    b=gf(N.astype(np.float32),N.astype(np.float32),R//20,.02);N=N*(1+f('lift')*S(1-b,.60,.95)*S(N,.02,.18)) # only large dark areas, and pure black stays
    c=f('con');N=N+c*.34*(N-.5)*4*N*(1-N)*.5                                  # one global S curve: no halos, texture as shot
    tx=float(o.get('tex',0))
    if tx:                                                                    # body: real blacks instead of a grey veil, then relief at the scale of bricks, tiles and cloth; edges are kept, so no halos
        p3=float(np.percentile(N[::2,::2],3));k=np.clip(p3-.035,0,.17)*min(tx,1);N=np.clip((N-k)/(1-k),0,1)
        N=np.clip(N,0,1)**float(np.clip(np.log(f('mid')-.015)/np.log(np.clip(float(np.median(N)),.05,.9)),.80,1.10))
        b1=gf(N.astype(np.float32),N.astype(np.float32),max(2,R//36),.012);b2=gf(N.astype(np.float32),N.astype(np.float32),max(2,R//160),.004)
        w_=S(N,.02,.16)*(1-S(N,.84,.98));N=N+tx*w_*(np.clip(N-b1,-.14,.14)*.34+np.clip(N-b2,-.08,.08)*.30)
    N=np.clip(N,0,1);r=(N/np.maximum(L,.012))[...,None];r=np.clip(r,0,3.2);x=a*r
    Y=(x@W)[...,None];C=x-Y;k=np.maximum(r,1)**(-.28 if o.get('k')!='field' else -.08);x=fit(Y+(N[...,None]-Y)+C*k)          # brighter must not mean louder
    mx,mn=x.max(2),x.min(2);sat=(mx-mn)/(mx+.03);red=S(x[...,0]-np.maximum(x[...,1],x[...,2]),.22,.5)
    skin=S(x[...,0]-x[...,2],.06,.16)*(x[...,0]>x[...,1])*(x[...,1]>x[...,2])*(1-S(sat,.55,.75))
    Y=(x@W)[...,None];k=1+f('vib')*S(sat,.05,.16)*(1-sat)*(1-.7*skin)-.10*red;x=fit(Y+(x-Y)*k[...,None]);x=x*np.array([1+float(o.get('warm',0)),1,1-float(o.get('warm',0))],np.float32)
    gr=float(o.get('grey',.85 if o.get('k')=='rain' else 0))
    if gr:                                       # an overcast sky is grey: take the phone's lilac or cream cast out of bright, almost colourless areas
        Y=x@W;sa=(x.max(2)-x.min(2))/(x.max(2)+.03);m=S(Y,.45,.72)*(1-S(sa,.13,.24))*np.clip(1.6-np.linspace(0,2.2,h),0,1)[:,None];m=cv2.GaussianBlur(m.astype(np.float32),(0,0),R/300)[...,None]*gr;x=x*(1-m)+Y[...,None]*np.array([.985,1,1.02],np.float32)*m
    sk=float(o.get('sky',0))
    if sk:
        Y=(x@W);bright=S(Y,.50,.80)*(1-S((x.max(2)-x.min(2))/(x.max(2)+.03),.16,.34));v=np.linspace(1,0,h)[:,None]**.9;m=cv2.GaussianBlur((bright*v).astype(np.float32),(0,0),R/50)*bright;x=x*(1-sk*m)[...,None]*(1+m[...,None]*sk*np.array([-.10,0,.14],np.float32))
    gd=float(o.get('gold',.0 if o.get('k')!='field' else 1))
    if gd:                                       # flowers in bloom: more light in the yellow, grey-green kept fresh; the overcast sky and far hills lean to blue
        mx,mn=x.max(2),x.min(2);sa=(mx-mn)/(mx+.03);yl=S(sa,.35,.65)*S(x[...,1]/(x[...,0]+1e-3),.62,.78)*(1-S(x[...,1]/(x[...,0]+1e-3),1.02,1.15));yl=cv2.GaussianBlur(yl.astype(np.float32),(0,0),R/500)
        Y=(x@W)[...,None];x=fit(x*(1+gd*.30*yl*np.clip((.97-mx)/.40,0,1))[...,None]);x=np.where((yl>.02)[...,None],(x@W)[...,None]+(x-(x@W)[...,None])*(1+.10*gd*yl)[...,None],x);x=fit(x);gy=(1-S(sa,.10,.26))*S(x@W,.18,.45)*np.clip(1.25-np.linspace(0,1.5,h),0,1)[:,None];x=x*(1+gd*(gy*(1-S(x@W,.86,.98)))[...,None]*np.array([-.01,.045,.105],np.float32))
    sp=float(o.get('tone',0))
    if sp:
        Y=(x@W)[...,None];lo=(1-S(Y,.05,.45))*S(Y,.0,.06);hi=S(Y,.45,.85)*(1-.75*skin[...,None])*(1-S(Y,.90,1));x=x+sp*(lo*np.array([-.018,.002,.034],np.float32)+hi*np.array([.030,.010,-.034],np.float32))
    x=x.astype(np.float32);Y=np.clip(x@W,0,1).astype(np.float32);e=Y-cv2.GaussianBlur(Y,(0,0),.9);e=np.sign(e)*np.clip(np.abs(e)-.006,0,.035);x=x+(e*.28)[...,None]
    return Image.fromarray((np.clip(x,0,1)*255+.5).astype('uint8'))
def cut(m,t):x0,y0,x1,y1=map(float,t.split(','));w,h=m.size;return m.crop((int(w*x0),int(h*y0),int(w*x1),int(h*y1)))
def one(l):
    q=l.split();i,s=q[:2];d,s=s.split(':');o=dict(x.split('=') for x in q[2:] if '=' in x);c=[x for x in q[2:] if '=' not in x]
    m=ImageOps.exif_transpose(Image.open(I[d][s])).convert('RGB')
    if 'flip' in o:m=ImageOps.mirror(m)      # selfies saved mirrored: writing reads the right way round again
    if 'turn' in o:m=m.rotate(float(o['turn']),expand=True)
    if 'pre' in o:m=cut(m,o['pre'])
    m=level(m,o)
    if c:m=cut(m,c[0])
    z=m.width;T=min(max(z,1080),1440);m=m.resize((T,round(m.height*T/m.width)),Image.LANCZOS);m=look(m,o)
    m.save(O/f'img-{i}.webp',quality=90,method=4);return i,m,z
L=[l for l in open(f'G4/{n}.txt',encoding='utf8').read().split('\n') if l.strip() and l[0]!='#' and (not only or l.split()[0] in only)]
with ThreadPoolExecutor(5) as e:R=list(e.map(one,L))
for s in range(0,len(R),20):
    c=Image.new('RGB',(5*400,4*400),'white');q=ImageDraw.Draw(c)
    for j,(i,m,z) in enumerate(R[s:s+20]):t=m.copy();t.thumbnail((394,384));c.paste(t,(j%5*400,j//5*400));q.text((j%5*400+2,j//5*400+386),f'{i} {z}',fill='red')
    c.save(f'G6/{n}-{("t"+R[0][0]+"-") if only else ""}{s//20+1}.jpg',quality=88)
print(n,len(R),'small',[(i,z) for i,m,z in R if z<950])

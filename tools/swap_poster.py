"""Put a new poster from draw_simple_posters.py above the medal map of an existing poster-map.jpg.

Usage: swap_poster.py <state> <poster.png> <old poster-map.jpg> <out.jpg>
The map is lifted from inside its old frame, so its title, medal and arrow stay as they were.
"""
import sys
import numpy as np
from PIL import Image
from match_map_frame import SEA,strip
LINE={'nashville':(250,236,206),'grand-rapids':(255,236,204),'buckeye':(255,232,194),'el-dorado':(255,243,212),'roanoke':(255,246,224),'derby25':(255,244,220),'omaha':(252,234,196),'maine':(240,236,218),'delaware':(252,232,204),'connecticut':(250,240,214),'massachusetts':(252,236,206),'minnesota':(236,240,214),'rhode-island':(250,246,232),'atlantic-city':(252,240,206),
 'new-york':(250,238,206),'cleveland':(242,240,230),'chicago':(248,244,232),'derby23':(255,246,226),'derby24':(255,247,228),'pittsburgh':(255,242,206),'baton-rouge':(255,246,220),'baltimore':(255,244,220),'mississippi':(255,246,224)}
state,poster,old,out=sys.argv[1:5];o,e=12,17
im=Image.open(old).convert('RGB');a=np.asarray(im).astype(int);h,w=a.shape[:2];s=abs(a-SEA).max(2)<16
y0=next(y for y in range(h//2,h) if s[y,60:-60].mean()>.8);y1=next(y for y in range(h-1,y0,-1) if s[y,60:-60].mean()>.8)
x0=next(x for x in range(w) if s[y0+30:y1-30,x].mean()>.8);x1=next(x for x in range(w-1,0,-1) if s[y0+30:y1-30,x].mean()>.8)
M=im.crop((x0+1,y0+1,x1,y1));P=Image.open(poster).convert('RGB');W,H=P.size;mw=W-2*e;mh=round(M.height*mw/M.width);M=M.resize((mw,mh),Image.LANCZOS);t=e-o
R=Image.new('RGB',(W,H+t+mh+e),LINE[state]);R.paste(P,(0,0));T=R.height-H;r=(int(H*.12),int(H*.5));q=o-2
R.paste(strip(P.crop((0,r[0],q,r[1])),o,T),(0,H));R.paste(strip(P.crop((W-q,r[0],W,r[1])),o,T),(W-o,H))
R.paste(strip(P.crop((e,H-6,W-e,H-1)),W,o),(0,R.height-o));R.paste(M,(e,H+t))
R.save(out,quality=93,subsampling=0);print(state,(x0,y0,x1,y1),im.size,'->',R.size)

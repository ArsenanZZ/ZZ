"""Give the map half of poster-map.jpg the poster's own frame, so both read as one picture.

Usage: match_map_frame.py <state>=<poster-map.jpg> ...   (run once, after fill_alaska_gap.py)
FRAME: outer band width, inner line end, line colour, rows to trim off the poster's bottom.
"""
import sys
import numpy as np
from PIL import Image,ImageOps
FRAME={
 'minnesota':(9,16,(243,200,133),0),'connecticut':(7,13,(238,204,112),0),'rhode-island':(8,14,(222,224,224),0),
 'massachusetts':(13,18,(9,10,9),0),'maine':(12,17,(240,236,218),0),'omaha':(12,17,(252,234,196),0),
 'harbin18':(12,17,(255,246,226),0),'pittsburgh':(12,17,(255,242,206),0),'green-bay':(12,17,(255,246,222),0),'grand-rapids':(12,17,(255,236,204),0),'yuanan':(12,17,(250,240,214),0),'wuhan17':(12,17,(244,238,222),0),'changzhi17':(12,17,(252,232,190),0),'ordos17':(12,17,(252,236,208),0),'hefei17':(12,17,(250,240,216),0),'harbin17':(12,17,(252,240,222),0),'wuhan18':(12,17,(255,246,214),0),'xian':(12,17,(255,244,220),0),'guiyang':(12,17,(252,244,224),0),'lanzhou':(12,17,(252,240,214),0),'wuxi':(12,17,(250,240,232),0),'xiamen':(12,17,(246,241,226),0),'guangan':(12,17,(246,234,208),0),'yichang':(12,17,(250,242,220),0),'changsha':(12,17,(250,242,222),0),'hongkong':(12,17,(255,243,226),0),'guilin':(12,17,(255,244,218),0),'xiangyang':(12,17,(255,246,226),0),'harbin26':(12,17,(255,248,236),0),'xining':(12,17,(255,249,234),0),'lhasa':(12,17,(255,250,236),0),'chuxiong':(12,17,(255,240,210),0),'liupanshui':(12,17,(236,246,240),0),'keene':(12,17,(255,242,214),0),'baton-rouge':(12,17,(255,246,220),0),'roanoke':(12,17,(255,248,228),0),'fargo':(12,17,(255,246,226),0),'el-dorado':(12,17,(255,245,216),0),'mad-river':(12,17,(255,248,224),0),'hatfield':(12,17,(255,247,230),0),'derby21':(12,17,(255,249,232),0),'derby23':(12,17,(255,246,226),0),'derby24':(12,17,(255,247,228),0),'derby25':(12,17,(255,246,226),0),'louisville24':(12,17,(255,246,226),0),'cincinnati':(12,17,(255,244,228),0),'greer':(12,17,(255,249,230),0),'little-rock':(12,17,(255,243,230),0),'oak-island':(12,17,(255,244,230),0),'miami':(12,17,(255,246,228),0),'orlando':(12,17,(255,244,226),0),'buckeye':(12,17,(255,236,204),0),'huntsville':(12,17,(250,240,216),0),'tulsa':(12,17,(252,238,208),0),'louisville':(12,17,(252,236,204),0),'cleveland':(12,17,(242,240,230),0),'new-york':(12,17,(250,238,206),0),'san-francisco':(12,17,(246,240,224),0),'indianapolis':(12,17,(252,242,214),0),'honolulu':(12,17,(255,244,222),0),'atlanta':(12,17,(248,242,214),0),'denver':(12,17,(255,242,224),0),'anchorage':(12,17,(250,251,248),0),'st-joseph':(12,17,(250,238,206),0),'chicago':(12,17,(248,244,232),0),'nashville':(12,17,(240,176,58),0),'west-virginia':(12,17,(244,236,206),0),'san-antonio':(12,17,(250,232,198),0),'baltimore':(12,17,(14,44,66),0),'mississippi':(12,17,(8,74,82),0),'atlantic-city':(7,14,(248,236,200),11)}
RUNCN={'guiyang','harbin18','xian','lanzhou','wuhan18','wuxi','xiamen','harbin17','wuhan17','changzhi17','ordos17','hefei17','yuanan','guangan','yichang','changsha','hongkong','guilin','xiangyang','harbin26','xining','lhasa','liupanshui','chuxiong'} # these maps are plain rectangles with land up to the edge
SEA=np.array([170,217,243])
def strip(band,w,h):
    """Tile a piece of the poster's own edge, mirrored, to w x h."""
    out=Image.new('RGB',(w,h));x=y=0;k=0
    if h>w:
        band=band.resize((w,band.height))
        while y<h:out.paste(ImageOps.flip(band) if k%2==0 else band,(0,y));y+=band.height;k+=1
    else:
        band=band.resize((band.width,h))
        while x<w:out.paste(band if k%2==0 else ImageOps.mirror(band),(x,0));x+=band.width;k+=1
    return out
def main(state,path):
    im=Image.open(path).convert('RGB');a=np.asarray(im).astype(int);h,W=a.shape[:2]
    gold=(abs(a[:,60:-60]-[196,158,98]).max(2)<25).mean(1);H=next(y for y in range(h//3,h) if gold[y]>.9)
    o,e,line,cut=FRAME[state]
    m=a[H+5:h-13,14:W-14].copy();mh,mw=m.shape[:2] # map without its old frame
    yy,xx=np.mgrid[:mh,:mw];near=np.minimum(np.minimum(xx,mw-1-xx),np.minimum(yy,mh-1-yy))<34
    pale=near&(m[...,0]>174)&(m.min(2)>165);m[pale&(state not in RUNCN)]=SEA # white slivers left by the map's rounded corners
    mapw=W-2*e;maph=round(mh*mapw/mw);m=Image.fromarray(m.astype('uint8')).resize((mapw,maph),Image.LANCZOS)
    P=im.crop((0,0,W,H-cut));H-=cut;t=e-o
    out=Image.new('RGB',(W,H+t+maph+e),line);out.paste(P,(0,0));T=out.height-H
    r=(int(H*.12),int(H*.5));s=max(3,o-2)
    out.paste(strip(P.crop((0,r[0],s,r[1])),o,T),(0,H));out.paste(strip(P.crop((W-s,r[0],W,r[1])),o,T),(W-o,H))
    out.paste(strip(P.crop((e,H-6,W-e,H-1)),W,o),(0,out.height-o));out.paste(m,(e,H+t))
    out.save(path,quality=93,subsampling=0);print(state,im.size,'->',out.size,int(pale.sum()))
if __name__=='__main__':
    for x in sys.argv[1:]:main(*x.split('='))

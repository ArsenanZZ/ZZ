"""Fill the hollow Alaska panhandle in a poster-map.jpg (the base map has the gap).

Usage: python tools/fill_alaska_gap.py assets/<state>-plain-<date>/poster-map.jpg ...
Running it again on a fixed map changes nothing.
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

def near(v):return (abs(v[...,0]-212)<28)&(abs(v[...,1]-96)<30)&(abs(v[...,2]-74)<32)

def fill(path):
    image=Image.open(path).convert('RGB');w,h=image.size
    box=(int(w*.165),h-int(w*.062),int(w*.22),h-int(w*.008))
    a=np.array(image.crop(box));v=a.astype(int);total=v.sum(2)
    red=near(v)
    body=np.array(image.crop((int(w*.09),h-int(w*.14),int(w*.16),h-int(w*.07)))) # the main part of Alaska
    labels,count=ndimage.label((total>=230)&~red);H,W=red.shape;hole=np.zeros_like(red)
    for i in range(1,count+1):
        part=labels==i;y,x=np.where(part)
        if len(y)>=40 and y.min()>0 and x.min()>0 and y.max()<H-1 and x.max()<W-1:hole|=part
    if not hole.any():return 0
    # cover the pale rim as well, but stop at the ink outline
    area=ndimage.binary_dilation(hole,iterations=2,mask=total>300)|ndimage.binary_dilation(hole,iterations=3,mask=red)|hole
    a[area]=np.median(body[near(body.astype(int))],axis=0);image.paste(Image.fromarray(a),box[:2])
    image.save(path,quality=92,subsampling=0);return int(area.sum())

if __name__=='__main__':
    for path in sys.argv[1:]:print(path,fill(path),'pixels filled')

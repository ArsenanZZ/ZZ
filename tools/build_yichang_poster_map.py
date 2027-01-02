"""Yichang, Hubei (Travel) poster-map: simple poster above a wide photo of the race, no map and no number (user 2027-01-02).

Usage: build_yichang_poster_map.py <poster.png from draw_simple_posters.py yichang>
Then:  match_map_frame.py yichang=<poster-map.jpg>.
"""
import sys
from PIL import Image,ImageDraw,ImageOps
import build_medal_maps as maps
P=Image.open(sys.argv[1]).convert('RGB');M=Image.open(maps.ROOT/'run50/wechat-new/media/yichang/full-20270106/YIC-237.webp').convert('RGB');W,H=P.size;M=ImageOps.fit(M,(1440,960),Image.LANCZOS) if M.width/M.height>1.5 else M;b=12;iw=W-2*b;ih=round(M.height*iw/M.width);M=M.resize((iw,ih),Image.LANCZOS)
o=Image.new('RGB',(W,H+ih+b),(16,50,60));o.paste(P,(0,0));ImageDraw.Draw(o).rectangle((b-4,H-1,W-b+3,H+ih+3),fill=(196,158,98));o.paste(M,(b,H+3))
o.save(maps.ROOT/'assets/yichang-plain-20270129/poster-map.jpg',quality=95,subsampling=0);print(o.size)

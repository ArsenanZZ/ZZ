"""Guiyang, Guizhou (RunCN, province 10) poster-map: simple poster above the China map.

Usage: build_guiyang_poster_map.py <poster.png from draw_simple_posters.py guiyang>
Then:  match_map_frame.py guiyang=<poster-map.jpg>.
"""
import sys
from PIL import Image,ImageDraw
import build_medal_maps as maps
P=Image.open(sys.argv[1]).convert('RGB');M=Image.open(maps.ROOT/'assets/runcn-medal-maps-20261231/guiyang.jpg').convert('RGB');W,H=P.size;b=12;iw=W-2*b;ih=round(M.height*iw/M.width);M=M.resize((iw,ih),Image.LANCZOS)
o=Image.new('RGB',(W,H+ih+b),(44,30,26));o.paste(P,(0,0));ImageDraw.Draw(o).rectangle((b-4,H-1,W-b+3,H+ih+3),fill=(196,158,98));o.paste(M,(b,H+3))
o.save(maps.ROOT/'assets/guiyang-plain-20270221/poster-map.jpg',quality=95,subsampling=0);print(o.size)

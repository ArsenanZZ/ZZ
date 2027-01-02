"""Harbin 2017, Heilongjiang (RunCN 6) poster-map: simple poster above the China map.

Usage: build_harbin17_poster_map.py <poster.png from draw_simple_posters.py harbin17>
Then:  match_map_frame.py harbin17=<poster-map.jpg>.
"""
import sys
from PIL import Image,ImageDraw
import build_medal_maps as maps
P=Image.open(sys.argv[1]).convert('RGB');M=Image.open(maps.ROOT/'assets/runcn-medal-maps-20261231/harbin17.jpg').convert('RGB');W,H=P.size;b=12;iw=W-2*b;ih=round(M.height*iw/M.width);M=M.resize((iw,ih),Image.LANCZOS)
o=Image.new('RGB',(W,H+ih+b),(20,58,54));o.paste(P,(0,0));ImageDraw.Draw(o).rectangle((b-4,H-1,W-b+3,H+ih+3),fill=(196,158,98));o.paste(M,(b,H+3))
o.save(maps.ROOT/'assets/harbin2017-plain-20270205/poster-map.jpg',quality=95,subsampling=0);print(o.size)

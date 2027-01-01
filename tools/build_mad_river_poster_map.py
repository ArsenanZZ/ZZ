"""Florida (state 27, Mad River Valley, Vermont) poster-map: simple poster above the first-15-states map.

Usage: build_mad_river_poster_map.py <poster.png from draw_simple_posters.py mad-river>
Then:  fill_alaska_gap.py and match_map_frame.py mad-river=<poster-map.jpg>, once each.
"""
import sys
from PIL import Image,ImageDraw
import build_medal_maps as maps
P=Image.open(sys.argv[1]).convert('RGB');M=Image.open(maps.ROOT/'assets/run50-medal-maps-20261230/vt.jpg').convert('RGB');W,H=P.size;b=12;iw=W-2*b;ih=round(M.height*iw/M.width);M=M.resize((iw,ih),Image.LANCZOS)
o=Image.new('RGB',(W,H+ih+b),(24,52,44));o.paste(P,(0,0));ImageDraw.Draw(o).rectangle((b-4,H-1,W-b+3,H+ih+3),fill=(196,158,98));o.paste(M,(b,H+3))
o.save(maps.ROOT/'assets/mad-river-plain-20270117/poster-map.jpg',quality=95,subsampling=0);print(o.size)

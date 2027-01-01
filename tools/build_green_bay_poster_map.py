"""Florida (state 20, Green Bay, Wisconsin) poster-map: simple poster above the first-15-states map.

Usage: build_green_bay_poster_map.py <poster.png from draw_simple_posters.py green-bay>
Then:  fill_alaska_gap.py and match_map_frame.py green-bay=<poster-map.jpg>, once each.
"""
import sys
from PIL import Image,ImageDraw
import build_medal_maps as maps
P=Image.open(sys.argv[1]).convert('RGB');M=Image.open(maps.ROOT/'assets/run50-medal-maps-20261230/wi.jpg').convert('RGB');W,H=P.size;b=12;iw=W-2*b;ih=round(M.height*iw/M.width);M=M.resize((iw,ih),Image.LANCZOS)
o=Image.new('RGB',(W,H+ih+b),(18,56,44));o.paste(P,(0,0));ImageDraw.Draw(o).rectangle((b-4,H-1,W-b+3,H+ih+3),fill=(196,158,98));o.paste(M,(b,H+3))
o.save(maps.ROOT/'assets/green-bay-plain-20270105/poster-map.jpg',quality=95,subsampling=0);print(o.size)

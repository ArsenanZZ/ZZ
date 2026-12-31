"""Arizona (state 29, Buckeye) poster-map: simple poster above the first-29-states map.

Usage: build_buckeye_poster_map.py <poster.png from draw_simple_posters.py buckeye>
Then:  fill_alaska_gap.py and match_map_frame.py buckeye=<poster-map.jpg>, once each.
"""
import sys
from PIL import Image,ImageDraw
import build_medal_maps as maps
P=Image.open(sys.argv[1]).convert('RGB');M=maps.render('buckeye');W,H=P.size;b=12;iw=W-2*b;ih=round(M.height*iw/M.width);M=M.resize((iw,ih),Image.LANCZOS)
o=Image.new('RGB',(W,H+ih+b),(54,20,50));o.paste(P,(0,0));ImageDraw.Draw(o).rectangle((b-4,H-1,W-b+3,H+ih+3),fill=(196,158,98));o.paste(M,(b,H+3))
o.save(maps.ROOT/'assets/buckeye-plain-20261231/poster-map.jpg',quality=95,subsampling=0);print(o.size)

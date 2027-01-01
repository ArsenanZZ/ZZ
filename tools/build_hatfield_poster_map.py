"""Florida (state 1, South Williamson, Kentucky) poster-map: simple poster above the first-15-states map.

Usage: build_hatfield_poster_map.py <poster.png from draw_simple_posters.py hatfield>
Then:  fill_alaska_gap.py and match_map_frame.py hatfield=<poster-map.jpg>, once each.
"""
import sys
from PIL import Image,ImageDraw
import build_medal_maps as maps
P=Image.open(sys.argv[1]).convert('RGB');M=Image.open(maps.ROOT/'assets/run50-medal-maps-20261230/ky-hatfield.jpg').convert('RGB');W,H=P.size;b=12;iw=W-2*b;ih=round(M.height*iw/M.width);M=M.resize((iw,ih),Image.LANCZOS)
o=Image.new('RGB',(W,H+ih+b),(32,28,58));o.paste(P,(0,0));ImageDraw.Draw(o).rectangle((b-4,H-1,W-b+3,H+ih+3),fill=(196,158,98));o.paste(M,(b,H+3))
o.save(maps.ROOT/'assets/hatfield-plain-20270118/poster-map.jpg',quality=95,subsampling=0);print(o.size)

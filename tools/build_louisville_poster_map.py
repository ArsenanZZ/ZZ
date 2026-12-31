"""Kentucky (state 1, Louisville) poster-map: simple poster above the first-state map.

Usage: build_louisville_poster_map.py <poster.png from draw_simple_posters.py louisville>
Then:  fill_alaska_gap.py and match_map_frame.py louisville=<poster-map.jpg>, once each.
"""
import sys
from PIL import Image,ImageDraw
from build_old_run50_maps import ROOT,m as maps
K='run50-medals/ky-louisville'
maps.STATES[K]=maps.STATES[K][:7]+('M1500 660 C1350 560 980 800 ${x-28} ${y+18}',) # keeps clear of the TN label
maps.maps.CITY_DOTS[:]=[d for d in maps.maps.CITY_DOTS if d[1]!='Williamson'] # that race came later
P=Image.open(sys.argv[1]).convert('RGB');M=maps.render('run50-medals/ky-louisville');W,H=P.size;b=12;iw=W-2*b;ih=round(M.height*iw/M.width);M=M.resize((iw,ih),Image.LANCZOS)
o=Image.new('RGB',(W,H+ih+b),(48,24,26));o.paste(P,(0,0));ImageDraw.Draw(o).rectangle((b-4,H-1,W-b+3,H+ih+3),fill=(196,158,98));o.paste(M,(b,H+3))
o.save(ROOT/'assets/louisville-plain-20261231/poster-map.jpg',quality=95,subsampling=0);print(o.size)

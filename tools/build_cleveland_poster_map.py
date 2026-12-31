"""Ohio (state 2, Cleveland) poster-map: simple poster above the first-2-states map.

Usage: build_cleveland_poster_map.py <poster.png from draw_simple_posters.py cleveland>
Then:  fill_alaska_gap.py and match_map_frame.py cleveland=<poster-map.jpg>, once each.
"""
import sys
from PIL import Image,ImageDraw
from build_old_run50_maps import ROOT,m as maps
P=Image.open(sys.argv[1]).convert('RGB');M=maps.render('run50-medals/oh-cleveland');W,H=P.size;b=12;iw=W-2*b;ih=round(M.height*iw/M.width);M=M.resize((iw,ih),Image.LANCZOS)
o=Image.new('RGB',(W,H+ih+b),(8,18,32));o.paste(P,(0,0));ImageDraw.Draw(o).rectangle((b-4,H-1,W-b+3,H+ih+3),fill=(196,158,98));o.paste(M,(b,H+3))
o.save(ROOT/'assets/cleveland-plain-20261231/poster-map.jpg',quality=95,subsampling=0);print(o.size)

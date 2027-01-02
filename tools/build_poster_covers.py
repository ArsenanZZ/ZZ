"""Third cover set for the article lists (user 2027-01-02): the flat posters, beside the photos and the medal covers.
Usage: build_poster_covers.py <folder of 1600x1000 posters named like the states in draw_simple_posters.py>
Writes assets/poster-covers-20270102/<state>.webp and data.posters (article file name -> cover) in journal/js/data.js.
west-virginia, baltimore and mississippi have their own drawing tools: crop them from the top 1000 rows of their poster-map.jpg.
An article without a poster simply keeps its photo in this view."""
import json,re,sys
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[1];src=Path(sys.argv[1]);OUT=R/'assets/poster-covers-20270102';OUT.mkdir(exist_ok=True)
ARTS='louisville derby21 cleveland new-york san-francisco indianapolis honolulu atlanta derby23 cincinnati denver anchorage st-joseph chicago nashville west-virginia san-antonio orlando miami oak-island little-rock greer derby24 pittsburgh green-bay hatfield grand-rapids keene louisville24 baton-rouge roanoke derby25 fargo el-dorado mad-river huntsville buckeye delaware minnesota connecticut rhode-island massachusetts maine omaha baltimore atlantic-city - - xiamen wuxi wuhan18 xian lanzhou guiyang haikou wuhan19 dalian beijing harbin19 hangzhou shanghai ningbo xiangyang guilin hongkong liupanshui chuxiong lhasa xining harbin26 singapore bangkok mexico pisa'.split()
SPLIT={'harbin-marathon-2018':'harbin18','guangan-marathon':'guangan','yichang-marathon':'yichang','changsha-marathon':'changsha','yuanan-marathon':'yuanan','wuhan-half-marathon-2017':'wuhan17','hefei-half-marathon-2017':'hefei17','changzhi-marathon-2017':'changzhi17','ordos-marathon-2017':'ordos17','harbin-marathon-2017':'harbin17'}
name=lambda u:re.sub(r'-(?:modern-rail|editorial|d-rail)\.html$','.html',u.split('?')[0]).split('/')[-1]   # same as normalizePath in news.js
p=R/'journal/js/data.js';b=p.read_bytes().decode('utf8');i=b.index('const data=')+11;e=b.index(',images=');d=json.loads(b[i:e])
assert len(ARTS)==len(d['arts'])
M={name(a['cn']):s for a,s in zip(d['arts'],ARTS) if s!='-'}
M|={name(x['path']):SPLIT[x['slug']] for x in d['splits']}
M|={'tulsa-route-66-marathon-2026.html':'tulsa','mississippi-gulf-coast-marathon-2026.html':'mississippi'}   # new stories read live from the CN page
for s in set(M.values()):
    im=Image.open(src/(s+'.png')).convert('RGB');assert abs(im.width/im.height-1.6)<.01,(s,im.size)
    im.resize((960,600),Image.LANCZOS).save(OUT/(s+'.webp'),quality=84,method=6)
d['posters']={k:f'/assets/poster-covers-20270102/{s}.webp' for k,s in M.items()}
old=b[i:e];new=json.dumps(d,ensure_ascii=False,separators=(',',':'));p.write_bytes((b[:i]+new+b[e:]).encode('utf8'));print(len(M),'covers; data.js',len(old),'->',len(new))

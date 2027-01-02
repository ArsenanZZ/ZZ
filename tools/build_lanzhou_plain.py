"""Build the plain-white (素白版) Lanzhou, Gansu (RunCN 14, 2018) article with the Delaware layout.

Text, photo order and captions: tools/data/lanzhou-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_lanzhou_poster_map.py
The previous edition stays at lanzhou-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/lanzhou-marathon-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/lanzhou/full-20270213/' # /assets photos are recompressed on publish
b.VERSION='20270213-plain'
b.ART=b.SHARED='/assets/lanzhou-plain-20270213/' # runner goes from the white T-shirt at the river to the teal race vest, then turns his cap round, sun all day
b.TEXT='tools/data/lanzhou-plain.txt'
b.SIZES='tools/data/lanzhou-plain-sizes.json'
b.PREFIX='LZ-';b.EDITION='lanzhou-plain';b.DOC='zh52'
b.H1=20
b.TITLE='RunCN #第14站｜甘肃：兰州马拉松｜跑在黄河边，先吃牛肉面'
b.DESCRIPTION='从武汉坐十九个小时火车到兰州，吃牛肉面，走黄河铁桥，再沿着黄河跑一个全马。每座天桥都站满了人。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-lanzhou-marathon.jpg?v=20260628-gpd-v1-lanzhou-wuxi'
b.OFFICIAL={'2496','2498','2499','2500','2505','2409','2505-2409'}
b.SIQI=set()
b.STRANGER={'2399','2403','2426','2494','2692-2456'}
b.UNCREDITED=set()
b.CREDITS={'2666':'摄影 / 燃烧的胖子','2685':'摄影 / 阿威','2687':'摄影 / 洛城'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('LZ-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

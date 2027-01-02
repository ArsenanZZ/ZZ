"""Build the plain-white (素白版) Harbin, Heilongjiang (RunCN 31, 2026) article with the Delaware layout.

Text, photo order and captions: tools/data/harbin26-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_harbin26_poster_map.py
The previous edition stays at harbin-marathon-2026-editorial-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/harbin-marathon-2026-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'editorial.html',NAME+'editorial-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/harbin26/full-20270112/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/harbin26-plain-20270112/' # runner wears the purple Harbin football shirt, teal cap then headband
b.TEXT='tools/data/harbin26-plain.txt'
b.SIZES='tools/data/harbin26-plain-sizes.json'
b.PREFIX='HB-';b.EDITION='harbin26-plain';b.DOC='zh69'
b.H1=20
b.TITLE='RunCN #第3省｜黑龙江#4：哈尔滨马拉松｜一口红肠一口格瓦斯'
b.DESCRIPTION='九月打车去冰雪大世界，领一张号码布。第二天嚼着红肠，端着格瓦斯，从江南跑到太阳岛，爸妈在栏杆那头等我。'
b.COVER='https://zhennanzhang.com/assets/runcn-harbin-2026/cover.jpg?v=20270220-province'
b.OFFICIAL={'111','113','140','142'}
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('HB-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

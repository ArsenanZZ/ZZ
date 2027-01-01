"""Build the plain-white (素白版) Grand Rapids, Michigan (2024) article with the Delaware layout.

Text, photo order and captions: tools/data/grand-rapids-plain.txt
Poster and map: draw_simple_posters.py, build_grand_rapids_poster_map.py
The previous edition stays at michigan-meadows-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/michigan-meadows-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/grand-rapids/full-20270106/' # /assets photos are recompressed on publish
b.VERSION='20270106-plain'
b.ART=b.SHARED='/assets/grand-rapids-plain-20270106/' # runner wears the cream Arsenal shirt and navy bandana
b.TEXT='tools/data/grand-rapids-plain.txt'
b.SIZES='tools/data/grand-rapids-plain-sizes.json'
b.PREFIX='MI-';b.EDITION='grand-rapids-plain';b.DOC='zh26'
b.H1=20
b.TITLE='Run50 #第21州｜密歇根：梅多马拉松｜密歇冷也能热得直冒烟'
b.DESCRIPTION='第21个州，密歇根，外号密歇冷。刚到大急流城，后视镜就没了。第二天摸黑在公园里绕六圈，像在炼丹炉里跑，最后跑出来三个四。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-michigan-meadows-cn-flat.jpg'
b.OFFICIAL={'001','030','031','212','213'}
b.SIQI={'084','036','025'}
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'006': '摄影 / Arsenan、Siqi'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('MI-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

"""Build the plain-white (素白版) Buckeye, Arizona (2026) article with the Delaware layout.

Text, photo order and captions: tools/data/buckeye-plain.txt
Poster and map: draw_simple_posters.py, build_buckeye_poster_map.py
The previous edition stays at arizona-phoenix-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/arizona-phoenix-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/buckeye/full-20261231/' # /assets photos are recompressed on publish
b.VERSION='20261231-plain'
b.ART=b.SHARED='/assets/buckeye-plain-20261231/' # runner wears this race's jersey
b.TEXT='tools/data/buckeye-plain.txt'
b.SIZES='tools/data/buckeye-plain-sizes.json'
b.PREFIX='AZ-';b.EDITION='buckeye-plain';b.DOC='zh36'
b.TITLE='Run50 #第29州｜亚利桑那：巴克艾马拉松｜有人从天上下来'
b.DESCRIPTION='第29个州，亚利桑那。2026年第一跑，沿着沙漠公路一路下坡，终点是个飞机场，天上还有人在跳伞。没想破四，结果破了；想看外星人，没看见。'
b.COVER='https://zhennanzhang.com/assets/home-running-16x9/arizona-phoenix-marathon.webp'
b.OFFICIAL=set('024 044'.split())
b.SIQI=set('010 022 055 056 066 081 087'.split())
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('AZ-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

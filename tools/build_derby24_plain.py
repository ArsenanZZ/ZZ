"""Build the plain-white (素白版) Louisville, Kentucky (2024) article with the Delaware layout.

Text, photo order and captions: tools/data/derby24-plain.txt
Poster and map: draw_simple_posters.py, build_derby24_poster_map.py
The previous edition stays at kentucky-derby-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/kentucky-derby-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/derby24/full-20270121/' # /assets photos are recompressed on publish
b.VERSION='20270121-plain'
b.ART=b.SHARED='/assets/derby24-plain-20270121/' # runner wears the red and sea green patterned Arsenal shirt, blue visor, white glasses with yellow lenses, neon green shoes
b.TEXT='tools/data/derby24-plain.txt'
b.SIZES='tools/data/derby24-plain-sizes.json'
b.PREFIX='KF-';b.EDITION='derby24-plain';b.DOC='zh22'
b.H1=20
b.TITLE='Run50 #第1州｜肯塔基：2024德比马拉松｜蓝草州跑四回终于破四'
b.DESCRIPTION='开着车追热气球，第四次跑德比马拉松。赛马场、易洛魁公园，一路上全是熟人，最后三小时五十七分，总算在主场破四了。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-kentucky-derby-cn-flat.jpg'
b.OFFICIAL={'086', '068', '087', '038', '027', '089', '072', '088', '069', '040', '071', '012', '018', '046', '061', '019', '020'}
b.SIQI={'082', '081'}
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'058': '摄影 / Jackie', '080': '摄影 / Arsenan、Siqi', '083': '摄影 / Arsenan、Siqi', '084': '摄影 / Arsenan、Siqi'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('KF-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

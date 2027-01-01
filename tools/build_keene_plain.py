"""Build the plain-white (素白版) Keene, New Hampshire (2024) article with the Delaware layout.

Text, photo order and captions: tools/data/keene-plain.txt
Poster and map: draw_simple_posters.py, build_keene_poster_map.py
The previous edition stays at new-hampshire-clarence-demar-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/new-hampshire-clarence-demar-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/keene/full-20270107/' # /assets photos are recompressed on publish
b.VERSION='20270107-plain'
b.ART=b.SHARED='/assets/keene-plain-20270107/' # runner wears the black Arsenal shirt and green visor, the red jacket comes off
b.TEXT='tools/data/keene-plain.txt'
b.SIZES='tools/data/keene-plain-sizes.json'
b.PREFIX='NH-';b.EDITION='keene-plain';b.DOC='zh27'
b.H1=20
b.TITLE='Run50 #第22州｜新罕布什尔：德马尔马拉松｜红叶小镇里碰见超人'
b.DESCRIPTION='第22个州，新罕布什尔。秋假只存在于通知里，开车十七个小时，先看尼亚加拉瀑布，再去基恩跑马。路边站着一个超人，二十二英里的牌子立在墓地里。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-new-hampshire-cn-flat.jpg'
b.OFFICIAL={'096'}
b.SIQI={'007', '015', '104', '103', '006'}
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'068': 'Penny Roll 视频截图', '004': '摄影 / Arsenan、Siqi'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('NH-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

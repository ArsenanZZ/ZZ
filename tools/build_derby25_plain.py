"""Build the plain-white (素白版) Louisville, Kentucky (2025) article with the Delaware layout.

Text, photo order and captions: tools/data/derby25-plain.txt
Poster and map: draw_simple_posters.py, build_derby25_poster_map.py
The previous edition stays at kentucky-derby-marathon-2025-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/kentucky-derby-marathon-2025-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/derby25/full-20270122/' # /assets photos are recompressed on publish
b.VERSION='20270122-plain'
b.ART=b.SHARED='/assets/derby25-plain-20270122/' # runner wears the navy shirt of the Friday 5K, then the orange Arsenal shirt with a white headband, a navy bandana in between, sunglasses and coral shoes
b.TEXT='tools/data/derby25-plain.txt'
b.SIZES='tools/data/derby25-plain-sizes.json'
b.PREFIX='KG-';b.EDITION='derby25-plain';b.DOC='zh31'
b.H1=20
b.TITLE='Run50 #第1州番外｜肯塔基：2025德比马拉松｜第五十场同事送蛋糕'
b.DESCRIPTION='周五晚上跑五公里，跨过俄亥俄河去印第安纳转一圈；周六跑第五十个马拉松。终点同事端出来一盘小蛋糕，还有一块奖牌差点忘了领。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-kentucky-derby-2025-cn-flat.jpg'
b.OFFICIAL={'091', '072', '083', '021', '052', '036', '070', '051', '056', '073', '080', '082', '064', '086'}
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'017': '摄影 / Arsenan、朋友', '020': '摄影 / Arsenan、同事', '097': '摄影 / Arsenan、同事', '104': '摄影 / Arsenan、同事', '105': '摄影 / Arsenan、同事'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('KG-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

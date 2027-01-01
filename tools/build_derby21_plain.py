"""Build the plain-white (素白版) Louisville, Kentucky (2021) article with the Delaware layout.

Text, photo order and captions: tools/data/derby21-plain.txt
Poster and map: draw_simple_posters.py, build_derby21_poster_map.py
The previous edition stays at kentucky-derby-marathon-2021-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/kentucky-derby-marathon-2021-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/derby21/full-20270119/' # /assets photos are recompressed on publish
b.VERSION='20270119-plain'
b.ART=b.SHARED='/assets/derby21-plain-20270119/' # runner wears the yellow zigzag club vest over a navy T-shirt, black visor, dark glasses
b.TEXT='tools/data/derby21-plain.txt'
b.SIZES='tools/data/derby21-plain-sizes.json'
b.PREFIX='KD-';b.EDITION='derby21-plain';b.DOC='zh1'
b.H1=20
b.TITLE='Run50 #第1州番外｜肯塔基：2021德比马拉松｜传奇跑者淋成落汤鸡'
b.DESCRIPTION='还是肯塔基，赛马和波本酒的老家。搬了家，淋着大雨跑完德比，考下了驾照，还发现很难对付的房东老头，天天在看哈尔滨的天气。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-kentucky-derby-2021-cn-flat.jpg'
b.OFFICIAL={'027', '023', '021', '025'}
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'032': '摄影 / 现场跑友', '035': '摄影 / Santosh', '036': '摄影 / Cindy', '038': '摄影 / Santosh'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('KD-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

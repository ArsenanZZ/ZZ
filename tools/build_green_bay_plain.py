"""Build the plain-white (素白版) Green Bay, Wisconsin (2024) article with the Delaware layout.

Text, photo order and captions: tools/data/green-bay-plain.txt
Poster and map: draw_simple_posters.py, build_green_bay_poster_map.py
The previous edition stays at green-bay-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/green-bay-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/green-bay/full-20270105/' # /assets photos are recompressed on publish
b.VERSION='20270105-plain'
b.ART=b.SHARED='/assets/green-bay-plain-20270105/' # runner wears the gold Arsenal shirt, the cap comes off inside the stadium
b.TEXT='tools/data/green-bay-plain.txt'
b.SIZES='tools/data/green-bay-plain-sizes.json'
b.PREFIX='WI-';b.EDITION='green-bay-plain';b.DOC='zh24'
b.H1=20
b.TITLE='Run50 #第20州｜威斯康辛：绿湾马拉松｜奶酪州里跑进橄榄球场'
b.DESCRIPTION='第20个州，威斯康辛。球迷头上顶着奶酪，十万人的小城有一支橄榄球队。穿着我妈寄来的阿森纳球衣，跑进兰博球场，出来的时候小孩冲我喊，曼城是冠军。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-green-bay-marathon.jpg'
b.OFFICIAL={'099', '115', '095', '103', '094', '093', '102', '005', '055', '113', '070', '106', '114', '098', '082', '104', '101'}
b.SIQI={'111'}
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('WI-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

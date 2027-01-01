"""Build the plain-white (素白版) Mad River Valley, Vermont (2025) article with the Delaware layout.

Text, photo order and captions: tools/data/mad-river-plain.txt
Poster and map: draw_simple_posters.py, build_mad_river_poster_map.py
The previous edition stays at mad-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/mad-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/mad-river/full-20270117/' # /assets photos are recompressed on publish
b.VERSION='20270117-plain'
b.ART=b.SHARED='/assets/mad-river-plain-20270117/' # runner wears the navy and sky blue Van Persie shirt, sky bandana, royal blue gaiter
b.TEXT='tools/data/mad-river-plain.txt'
b.SIZES='tools/data/mad-river-plain-sizes.json'
b.PREFIX='VT-';b.EDITION='mad-river-plain';b.DOC='zh34'
b.H1=20
b.TITLE='Run50 #第27州｜佛蒙特：疯河谷马拉松｜这里没有麦当劳'
b.DESCRIPTION='第27个州，佛蒙特。开十六个小时的车，穿过五个州，去一个没有麦当劳的山谷跑步。过几座带屋顶的老木桥，半路肚子疼，二十英里吃西瓜，终点看见了中国的国旗。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-mad-marathon-cn-flat.jpg'
b.OFFICIAL={'050', '098', '100'}
b.SIQI={'110', '115', '116'}
b.STRANGER=set()
b.UNCREDITED={'112','123'} # both of them are in it; photographer not recorded
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('VT-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

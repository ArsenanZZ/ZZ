"""Build the plain-white (素白版) Anchorage, Alaska article with the Delaware layout.

Text, photo order and captions: tools/data/anchorage-plain.txt
Poster and map: draw_simple_posters.py, build_anchorage_poster_map.py
The previous edition stays at anchorage-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/anchorage-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/anchorage/full-20261230/' # /assets photos are recompressed on publish
b.VERSION='20261230-plain'
b.ART=b.SHARED='/assets/anchorage-plain-20261230/' # runner wears this race's jersey
b.TEXT='tools/data/anchorage-plain.txt'
b.SIZES='tools/data/anchorage-plain-sizes.json'
b.PREFIX='AK-';b.EDITION='anchorage-plain';b.DOC='zh11'
b.TITLE='Run50 #第9州｜阿拉斯加：安克雷奇马拉松｜跑马路上遇见一只熊'
b.DESCRIPTION='第9个州，阿拉斯加。安克雷奇马拉松正好是Siqi的生日。我们先往北开，看雪山和冰川，等了两晚极光都没等到，跑马那天，Siqi却在路上遇见了一只小黑熊。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-anchorage-cn-flat.jpg'
b.OFFICIAL=set('157 161'.split())
b.SIQI=set('030 059 100 150 156 164'.split())
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'001': '资料图', '004': '资料图', '129': '志愿者', '132': '路边的人', '151': '资料图 / Facebook', '172': '资料图 / Facebook', '090': '摄影 / Arsenan、Siqi'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('AK-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

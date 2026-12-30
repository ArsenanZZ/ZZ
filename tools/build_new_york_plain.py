"""Build the plain-white (素白版) New York City, New York article with the Delaware layout.

Text, photo order and captions: tools/data/new-york-plain.txt
Poster and map: draw_simple_posters.py, build_new_york_poster_map.py
The previous edition stays at new-york-city-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/new-york-city-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/new-york/full-20261230/' # /assets photos are recompressed on publish
b.VERSION='20261230-plain'
b.ART=b.SHARED='/assets/new-york-plain-20261230/' # runner wears this race's jersey
b.TEXT='tools/data/new-york-plain.txt'
b.SIZES='tools/data/new-york-plain-sizes.json'
b.PREFIX='NY-';b.EDITION='new-york-plain';b.DOC='zh3'
b.TITLE='Run50 #第3州｜纽约：纽约马拉松｜50周年，我的首个大满贯'
b.DESCRIPTION='第3个州，纽约，我的第一个大满贯，正好是50周年。误入法拉盛，夜里坐船看自由女神，第二天穿着刚买的外套跑过五座桥。人少的时候偷偷走一会儿，看到摄影师，怎么也得有范。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-new-york-cn-flat.jpg'
b.OFFICIAL=set('097 102 114 116 117 119 120 121'.split())
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'057':'画作 / LeRoy Neiman，1983'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('NY-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

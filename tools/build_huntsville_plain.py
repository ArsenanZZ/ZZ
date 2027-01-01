"""Build the plain-white (素白版) Huntsville, Alabama (2025) article with the Delaware layout.

Text, photo order and captions: tools/data/huntsville-plain.txt
Poster and map: draw_simple_posters.py, build_huntsville_poster_map.py
The previous edition stays at rocket-city-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/rocket-city-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/huntsville/full-20261231/' # /assets photos are recompressed on publish
b.VERSION='20261231-plain'
b.ART=b.SHARED='/assets/huntsville-plain-20261231/' # runner wears this race's three layers
b.TEXT='tools/data/huntsville-plain.txt'
b.SIZES='tools/data/huntsville-plain-sizes.json'
b.PREFIX='AL-';b.EDITION='huntsville-plain';b.DOC='zh35'
b.TITLE='Run50 #第28州｜阿拉巴马：火箭城马拉松｜从大火箭底下跑过去'
b.DESCRIPTION='第28个州，阿拉巴马。零下的早上穿着东北大花袄起跑，一路换了三套衣服，从土星五号脚底下跑过去，最后在屋里冲线。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-rocket-city-cn-flat.jpg'
b.OFFICIAL=set('012 048 049 050 051 052 089 090 091 096 097'.split())
b.SIQI=set('006 009 020 021 030 033 036 043 044 072 074 077 104 105 113'.split())
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('AL-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

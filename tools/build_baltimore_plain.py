"""Build the plain-white (素白版) Baltimore article with the Delaware layout.

Text, photo order and captions: tools/data/baltimore-plain.txt
The previous edition stays at baltimore-marathon-2026-editorial-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/baltimore-marathon-2026-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'editorial.html',NAME+'editorial-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/baltimore/full-20261226/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/baltimore-plain-20261226/' # runner wears this race's shirt
b.TEXT='tools/data/baltimore-plain.txt'
b.SIZES='tools/data/baltimore-plain-sizes.json'
b.PREFIX='MD-';b.EDITION='baltimore-plain';b.DOC='zh44'
b.TITLE='Run50 #第37州｜马里兰：巴尔的摩马拉松｜昔日罪恶之都拿个螃蟹'
b.DESCRIPTION='专门请了一天假，和Siqi开车去巴尔的摩。穿过动物园，闻到糖厂，爬完伤心坡，拿到一只金色的大螃蟹。路边的大哥说，这个螃蟹还能开盖。'
b.COVER='https://zhennanzhang.com/assets/run50-baltimore-2026/cover.jpg?v=20261024'
b.OFFICIAL=set("008-3 008-4 008-9 012-1 012-3 013-5 014-2 014-4 014-7".split())
b.SIQI=set()
b.STRANGER={'014-9'}
b.UNCREDITED=set()
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES
 if not sizes.exists():
  found={}
  for f in sorted((b.ROOT/b.PHOTOS).glob('MD-*.webp')):
   with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
  sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build();b.reader()

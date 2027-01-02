"""Build the plain-white (素白版) Lhasa, Tibet (RunCN 29, 2026) article with the Delaware layout.

Text, photo order and captions: tools/data/lhasa-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_lhasa_poster_map.py
The previous edition stays at lhasa-half-marathon-editorial-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/lhasa-half-marathon-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'editorial.html',NAME+'editorial-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/lhasa/full-20270110/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/lhasa-plain-20270110/' # runner wears the dark green Arsenal shirt, a pink raincoat at the start
b.TEXT='tools/data/lhasa-plain.txt'
b.SIZES='tools/data/lhasa-plain-sizes.json'
b.PREFIX='LS-';b.EDITION='lhasa-plain';b.DOC='zh67'
b.H1=20
b.TITLE='RunCN #第16省｜西藏：拉萨半程马拉松｜跑向那个大大的房子'
b.DESCRIPTION='坐火车进藏，下车先擦玻璃。爬布达拉宫，一晚上去了三个派出所找相机。第二天的半马，没跑进关门时间，来之前我还嫌它是个半马。'
b.COVER='https://zhennanzhang.com/assets/runcn-lhasa-cover-20261011.jpg?v=20270220-province'
b.OFFICIAL={'001','084','103','114'}
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('LS-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

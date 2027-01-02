"""Build the plain-white (素白版) Yichang (RunCN 8, 2017) article with the Delaware layout.

Text, photo order and captions: tools/data/yichang-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_yichang_poster_map.py
Split from the combined 第7-9站 page; it has no earlier edition of its own. DOC is set when its journal reader copy is added.
"""
import json,re
from PIL import Image
import build_delaware_plain as b

b.SERIES='Travel'
b.PAGE='run50/wechat/yichang-marathon-editorial.html'
b.PHOTOS='run50/wechat-new/media/yichang/full-20270106/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/yichang-plain-20270129/'
b.TEXT='tools/data/yichang-plain.txt'
b.SIZES='tools/data/yichang-plain-sizes.json'
b.PREFIX='YIC-';b.EDITION='yichang-plain';b.DOC='zh233';b.SPLIT_PHOTO='297'
b.H1=20
b.TITLE='Travel｜湖北：宜昌半马｜导师老家桥真多'
b.DESCRIPTION='去研究生导师的老家，陪朋友跑人生第一个半马。长江上的大桥一座接一座，第二天坐船去了清江画廊。'
b.COVER='https://zhennanzhang.com/assets/yichang-plain-20270129/cover.jpg?v=20270220-province'
b.OFFICIAL={'600','601','602'}
b.SIQI=set()
b.STRANGER=set()
b.CREDITS={'092': '摄影 / Arsenan、朋友', '093': '摄影 / Arsenan、朋友'} # user 2027-01-01: everything else is Arsenan; with friends = Arsenan、朋友; race photos = official; names in watermarks stay
b.UNCREDITED=set()

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('YIC-*.webp')):
  with Image.open(f) as im:found[f.stem[4:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build()
 page=b.ROOT/b.PAGE;t=page.read_text('utf8')
 t,n=re.subn(r'<a href="[^"]*"[^>]*>(?:旧版（摄影杂志版）|唠嗑版)</a>','',t);assert n==2
 page.write_text(t,'utf8',newline='\n')
 if b.DOC:b.reader()

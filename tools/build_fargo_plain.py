"""Build the plain-white (素白版) Fargo, North Dakota (2025) article with the Delaware layout.

Text, photo order and captions: tools/data/fargo-plain.txt
Poster and map: draw_simple_posters.py, build_fargo_poster_map.py
The previous edition stays at fargo-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/fargo-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/fargo/full-20270115/' # /assets photos are recompressed on publish
b.VERSION='20270115-plain'
b.ART=b.SHARED='/assets/fargo-plain-20270115/' # runner: the pink Arsenal shirt; the grey headband and sleeves give way to a blue headband
b.TEXT='tools/data/fargo-plain.txt'
b.SIZES='tools/data/fargo-plain-sizes.json'
b.PREFIX='ND-';b.EDITION='fargo-plain';b.DOC='zh32'
b.H1=20
b.TITLE='Run50 #第25州｜北达科他：法戈马拉松｜路边站着一根大玉米'
b.DESCRIPTION='第25个州，北达科他，五十个州跑到一半。开十几个小时去法戈，睡了两晚的车，全马出发还晚了。穿着粉色的阿森纳球衣，跑过一条河，碰见一根皱着眉头的大玉米。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-fargo-cn-flat.jpg'
b.OFFICIAL={'026', '087', '094', '090', '086'}
b.SIQI={'107', '099'}
b.STRANGER=set()
b.UNCREDITED={'096'} # both of them are in it; photographer not recorded
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('ND-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

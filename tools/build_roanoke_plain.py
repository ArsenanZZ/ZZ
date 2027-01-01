"""Build the plain-white (素白版) Roanoke, Virginia (2025) article with the Delaware layout.

Text, photo order and captions: tools/data/roanoke-plain.txt
Poster and map: draw_simple_posters.py, build_roanoke_poster_map.py
The previous edition stays at blue-ridge-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/blue-ridge-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/roanoke/full-20270114/' # /assets photos are recompressed on publish
b.VERSION='20270114-plain'
b.ART=b.SHARED='/assets/roanoke-plain-20270114/' # runner: the charcoal jacket is given away for the blue T-shirt
b.TEXT='tools/data/roanoke-plain.txt'
b.SIZES='tools/data/roanoke-plain-sizes.json'
b.PREFIX='VA-';b.EDITION='roanoke-plain';b.DOC='zh30'
b.H1=20
b.TITLE='Run50 #第24州｜弗吉尼亚：蓝岭马拉松｜圣诞节的星星没舍得拆'
b.DESCRIPTION='第24个州，弗吉尼亚。全美最难的公路马拉松，山顶立着一颗大星星，圣诞节搭的，一直没拆。起点有位冻得发抖的阿姨，我的外套后来穿在了别人身上。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-blue-ridge-cn-flat.jpg'
b.OFFICIAL={'081'}
b.SIQI={'095', '092'}
b.STRANGER=set()
b.UNCREDITED={'091'} # both of them are in it; photographer not recorded
b.CREDITS={'056': '志愿者', '089': '朋友赠图'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('VA-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

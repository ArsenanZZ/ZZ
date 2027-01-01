"""Build the plain-white (素白版) Denver, Colorado article with the Delaware layout.

Text, photo order and captions: tools/data/denver-plain.txt
Poster and map: draw_simple_posters.py, build_denver_poster_map.py
The previous edition stays at denver-colfax-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/denver-colfax-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/denver/full-20261230/' # /assets photos are recompressed on publish
b.VERSION='20261230-plain'
b.ART=b.SHARED='/assets/denver-plain-20261230/' # runner wears this race's jersey
b.TEXT='tools/data/denver-plain.txt'
b.SIZES='tools/data/denver-plain-sizes.json'
b.PREFIX='CO-';b.EDITION='denver-plain';b.DOC='zh10'
b.TITLE='Run50 #第8州｜科罗拉多：丹佛马拉松｜跑在一英里高的城市'
b.DESCRIPTION='第8个州，科罗拉多。老同学在丹佛请吃川菜，我和Siqi顺便跑了个Colfax马拉松，路上穿过一座消防站，还两次跑进了野马队的体育场。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-denver-cn-flat.jpg'
b.OFFICIAL=set('059 069 077 078 079 091 109 110 113 126 128 136'.split())
b.SIQI=set('007 008 033 034 147'.split())
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'004': '资料图', '027': '资料图', '029': '工作人员', '100': '路人', '009': '摄影 / Arsenan、Siqi、朋友'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('CO-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

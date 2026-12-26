"""Build the plain-white (素白版) West Virginia article with the Delaware layout.

Text, photo order and captions: tools/data/west-virginia-plain.txt
Poster and map: draw_simple_posters.py, build_west_virginia_poster_map.py
The previous edition stays at west-virginia-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/west-virginia-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/west-virginia/full-20261226/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/west-virginia-plain-20261226/' # runner wears this race's jersey
b.TEXT='tools/data/west-virginia-plain.txt'
b.SIZES='tools/data/west-virginia-plain-sizes.json'
b.PREFIX='WV-';b.EDITION='west-virginia-plain';b.DOC='zh15'
b.TITLE='Run50 #第13州｜西弗吉尼亚：马歇尔大学马拉松｜抱着橄榄球冲线'
b.DESCRIPTION='第13个州，西弗吉尼亚。在亨廷顿的大学校园里跑两圈，遇上切尔西的兄弟，手里接过一朵花，最后抱着橄榄球冲进球场，时隔五年再破四。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-west-virginia-cn-flat.jpg'
b.OFFICIAL=set('066 103 137 145 153 155'.split())
b.SIQI=set('016 017 028 031 038 172 176 185'.split())
b.STRANGER={'168','174'}
b.UNCREDITED=set()
b.CREDITS={k:'资料图' for k in '002 003 004 010 029'.split()}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('WV-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build();b.reader()

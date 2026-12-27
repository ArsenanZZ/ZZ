"""Build the plain-white (素白版) Chicago, Illinois article with the Delaware layout.

Text, photo order and captions: tools/data/chicago-plain.txt
Poster and map: draw_simple_posters.py, build_chicago_poster_map.py
The previous edition stays at chicago-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/chicago-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/chicago/full-20261227/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/chicago-plain-20261227/' # runner wears this race's jersey
b.TEXT='tools/data/chicago-plain.txt'
b.SIZES='tools/data/chicago-plain-sizes.json'
b.PREFIX='IL-';b.EDITION='chicago-plain';b.DOC='zh13'
b.TITLE='Run50 #第11州｜伊利诺伊：芝加哥马拉松｜我第2颗星，Siqi第1颗'
b.DESCRIPTION='第11个州，伊利诺伊。芝加哥是我的第2个大满贯，Siqi的第1个。误了早班机，起点大屏幕里基普图姆正在破世界纪录，跑完又折回去接Siqi，一天冲了两次线。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-chicago-cn-flat.jpg'
b.OFFICIAL=set('001 048 067 069 081 117 122 150 152 162 178 179 180 181 185'.split())
b.SIQI=set('031 049'.split())
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={**{k:'资料图' for k in '013'.split()},'114':'志愿者','140':'路人'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('IL-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build();b.reader()

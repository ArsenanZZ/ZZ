"""Build the plain-white (素白版) Nashville, Tennessee article with the Delaware layout.

Text, photo order and captions: tools/data/nashville-plain.txt
Poster and map: draw_simple_posters.py, build_nashville_poster_map.py
The previous edition stays at nashville-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/nashville-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/nashville/full-20261227/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/nashville-plain-20261227/' # runner wears this race's jersey
b.TEXT='tools/data/nashville-plain.txt'
b.SIZES='tools/data/nashville-plain-sizes.json'
b.PREFIX='TN-';b.EDITION='nashville-plain';b.DOC='zh14'
b.TITLE='Run50 #第12州｜田纳西：纳什维尔马拉松｜音乐之城晒出大盐粒子'
b.DESCRIPTION='第12个州，田纳西。误入百老汇音乐街，遇上马里奥和粉色公主，十月底快30度，在只有一个补给点的绿道上晒了八英里，最后跑进棒球场，赛后还打了两盘乒乓球。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-nashville-cn-flat.jpg'
b.OFFICIAL=set('062 068 071 133 134 163'.split())
b.SIQI=set('169 170 175'.split())
b.STRANGER={'160'}
b.UNCREDITED=set()
b.CREDITS={**{k:'资料图' for k in '003 006 008 012 013'.split()},'044':'路人','172':'志愿者'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('TN-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build();b.reader()

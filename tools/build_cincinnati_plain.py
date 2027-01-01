"""Build the plain-white (素白版) Cincinnati, Ohio (2023) article with the Delaware layout.

Text, photo order and captions: tools/data/cincinnati-plain.txt
Poster and map: draw_simple_posters.py, build_cincinnati_poster_map.py
The previous edition stays at cincinnati-flying-pig-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/cincinnati-flying-pig-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/cincinnati/full-20270124/' # /assets photos are recompressed on publish
b.VERSION='20270124-plain'
b.ART=b.SHARED='/assets/cincinnati-plain-20270124/' # runner wears black Louisville jersey 45 over blue sleeves, black visor; clear glasses in the rain, green sunglasses along the river
b.TEXT='tools/data/cincinnati-plain.txt'
b.SIZES='tools/data/cincinnati-plain-sizes.json'
b.PREFIX='OI-';b.EDITION='cincinnati-plain';b.DOC='zh9'
b.H1=20
b.TITLE='Run50 #第2州番外｜俄亥俄：辛辛那提飞猪马拉松｜大雨里飞猪变飞鱼'
b.DESCRIPTION='二十五周年的飞猪马拉松，刚过桥进肯塔基就下起大雨，比赛喊停也没人停。后面碰见粉红色的大飞猪，投篮没进，冲过了终点猪。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-cincinnati-cn-flat.jpg'
b.OFFICIAL={'120', '074', '117', '068', '116', '033', '032', '006', '083', '079', '118', '078', '069'}
b.SIQI={'093', '088', '017', '087'}
b.STRANGER=set()
b.UNCREDITED={'018','084'} # both of us are in them; photographer not recorded
b.CREDITS={'013': '资料图', '022': '资料图'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('OI-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

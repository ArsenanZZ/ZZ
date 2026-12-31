"""Build the plain-white (素白版) Louisville, Kentucky (2020) article with the Delaware layout.

Text, photo order and captions: tools/data/louisville-plain.txt
Poster and map: draw_simple_posters.py, build_louisville_poster_map.py
The previous edition stays at louisville-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/louisville-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/louisville/full-20261231/' # /assets photos are recompressed on publish
b.VERSION='20261231-plain'
b.ART=b.SHARED='/assets/louisville-plain-20261231/' # runner wears this race's jersey
b.TEXT='tools/data/louisville-plain.txt'
b.SIZES='tools/data/louisville-plain-sizes.json'
b.PREFIX='KY-';b.EDITION='louisville-plain';b.DOC='zh0'
b.TITLE='Run50 #第1州｜肯塔基：路易斯维尔马拉松｜没驾照，打车去跑马'
b.DESCRIPTION='第1个州，肯塔基。2020年，车停在家门口，驾照还没考下来，只好打车去郊外的公园，跑我在北美的第一个全马。把包交给美国大兵，立冬这天，跑出了东南亚的感觉。'
b.COVER='https://zhennanzhang.com/assets/home-running-16x9/louisville-marathon.webp'
b.OFFICIAL=set('001 005 006 008 009 010 015 019 020 021 022 023'.split())
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'002':'资料 / 悦跑圈','028':'资料 / Runner’s World'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('KY-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

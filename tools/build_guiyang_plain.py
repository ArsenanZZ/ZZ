"""Build the plain-white (素白版) Guiyang, Guizhou (RunCN, province 10, 2018) article with the Delaware layout.

Text, photo order and captions: tools/data/guiyang-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_guiyang_poster_map.py
The previous edition stays at guiyang-marathon-climb-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/guiyang-marathon-climb-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/guiyang/full-20270221/' # /assets photos are recompressed on publish
b.VERSION='20270221-plain'
b.ART=b.SHARED='/assets/guiyang-plain-20270221/' # runner goes from the white T-shirt and yellow cap to the zigzag football shirt, through the water spray, then takes the cap off
b.TEXT='tools/data/guiyang-plain.txt'
b.SIZES='tools/data/guiyang-plain-sizes.json'
b.PREFIX='GY-';b.EDITION='guiyang-plain';b.DOC='zh53'
b.H1=20
b.TITLE='RunCN #第10省｜贵州：贵阳马拉松｜爬坡跑马，去见王阳明'
b.DESCRIPTION='一块钱抢来的全马名额，爬升六百七十五米。跑完去修文看王阳明住过的山洞，再去梵净山等一阵风把云吹开。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-guiyang-marathon-climb.jpg?v=20270221-plain'
b.OFFICIAL={'1001','1034','1038'}
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('GY-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

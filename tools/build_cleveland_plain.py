"""Build the plain-white (素白版) Cleveland, Ohio article with the Delaware layout.

Text, photo order and captions: tools/data/cleveland-plain.txt
Poster and map: draw_simple_posters.py, build_cleveland_poster_map.py
The previous edition stays at cleveland-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/cleveland-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/cleveland/full-20261231/' # /assets photos are recompressed on publish
b.VERSION='20261231-plain'
b.ART=b.SHARED='/assets/cleveland-plain-20261231/' # runner wears this race's jersey
b.TEXT='tools/data/cleveland-plain.txt'
b.SIZES='tools/data/cleveland-plain-sizes.json'
b.PREFIX='OH-';b.EDITION='cleveland-plain';b.DOC='zh2'
b.TITLE='Run50 #第2州｜俄亥俄：克利夫兰马拉松｜在摇滚老家冻得发抖'
b.DESCRIPTION='第2个州，俄亥俄。开车去克利夫兰，逛了摇滚名人堂，看了场骑士队的比赛，第二天摸黑起跑。本来想热身开了就脱掉外套，结果一路都没脱下来。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-cleveland-cn-flat.jpg'
b.OFFICIAL=set('045 056 057 076 077 078 079'.split())
b.SIQI=set('059 066 069 073 080 081'.split())
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('OH-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

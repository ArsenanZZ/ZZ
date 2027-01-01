"""Build the plain-white (素白版) Miami, Florida (2024) article with the Delaware layout.

Text, photo order and captions: tools/data/miami-plain.txt
Poster and map: draw_simple_posters.py, build_miami_poster_map.py
The previous edition stays at miami-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/miami-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/miami/full-20270101/' # /assets photos are recompressed on publish
b.VERSION='20270101-plain'
b.ART=b.SHARED='/assets/miami-plain-20270101/' # runner wears the yellow number 7 shirt
b.TEXT='tools/data/miami-plain.txt'
b.SIZES='tools/data/miami-plain-sizes.json'
b.PREFIX='MI-';b.EDITION='miami-plain';b.DOC='zh18'
b.H1=20
b.TITLE='Run50 #第15州｜佛罗里达#2：迈阿密马拉松｜穿C罗球衣去梅西主场'
b.DESCRIPTION='第15个州，又是佛罗里达。一张买错日期的机票，带我们去了迈阿密。穿着C罗的球衣，在梅西的主场，被太阳烤着跑完一个全马。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-miami-cn-flat.jpg'
b.OFFICIAL=set('004 036 045 047 050 052 055 056 057 071 072 073 076 077 078 080 081 082 087'.split())
b.SIQI=set('017 019 026 093 094 096 098 099'.split())
b.STRANGER=set('020'.split())
b.UNCREDITED=set()
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('MI-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

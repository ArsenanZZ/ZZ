"""Build the plain-white (素白版) Pittsburgh, Pennsylvania (2024) article with the Delaware layout.

Text, photo order and captions: tools/data/pittsburgh-plain.txt
Poster and map: draw_simple_posters.py, build_pittsburgh_poster_map.py
The previous edition stays at pittsburgh-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/pittsburgh-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/pittsburgh/full-20270104/' # /assets photos are recompressed on publish
b.VERSION='20270104-plain'
b.ART=b.SHARED='/assets/pittsburgh-plain-20270104/' # runner wears the black and white patterned Arsenal shirt and green bandana
b.TEXT='tools/data/pittsburgh-plain.txt'
b.SIZES='tools/data/pittsburgh-plain-sizes.json'
b.PREFIX='PA-';b.EDITION='pittsburgh-plain';b.DOC='zh23'
b.H1=20
b.TITLE='Run50 #第19州｜宾夕法尼亚：匹兹堡马拉松｜摇摆州跑得膝盖也在摇'
b.DESCRIPTION='第19个州，宾夕法尼亚。凌晨四点半开车去钢铁城匹兹堡，三条河，四百多座桥，到处是坡。补给站里有一种发绿的水，是酸黄瓜汁。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-pittsburgh-cn-flat.jpg'
b.OFFICIAL={'075', '002', '074', '031', '076', '084', '079', '006', '081', '073', '085', '037', '080', '005'}
b.SIQI={'088', '089', '012', '021', '019'}
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'013': '志愿者拍摄', '087': '志愿者拍摄'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('PA-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

"""Build the plain-white (素白版) Orlando, Florida (2024) article with the Delaware layout.

Text, photo order and captions: tools/data/orlando-plain.txt
Poster and map: draw_simple_posters.py, build_orlando_poster_map.py
The previous edition stays at disney-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/disney-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/orlando/full-20261231/' # /assets photos are recompressed on publish
b.VERSION='20261231-plain'
b.ART=b.SHARED='/assets/orlando-plain-20261231/' # runner wears this race's four shirts, one a day
b.TEXT='tools/data/orlando-plain.txt'
b.SIZES='tools/data/orlando-plain-sizes.json'
b.PREFIX='FL-';b.EDITION='orlando-plain';b.DOC='zh17'
b.H1=20
b.TITLE='Run50 #第15州｜佛罗里达：奥兰多迪士尼马拉松｜四天四场丢了把钥匙'
b.DESCRIPTION='第15个州，佛罗里达。先去基韦斯特跨年，再到奥兰多跑迪士尼的呆呆挑战：四天四场，48.6英里，六块奖牌，下雨那天还丢了车钥匙。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-disney-cn-flat.jpg'
b.OFFICIAL=set('155 173 174 224 227 228 229 235 236 257 259 268 275 293 298 304 310 311 312 315 324 339 345 366 372'.split())
b.SIQI=set('094 145 206 361'.split())
b.STRANGER=set('209 254 288'.split())
b.UNCREDITED=set()
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('FL-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

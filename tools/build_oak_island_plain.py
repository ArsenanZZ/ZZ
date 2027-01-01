"""Build the plain-white (素白版) Oak Island, North Carolina (2024) article with the Delaware layout.

Text, photo order and captions: tools/data/oak-island-plain.txt
Poster and map: draw_simple_posters.py, build_oak_island_poster_map.py
The previous edition stays at north-carolina-oak-island-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/north-carolina-oak-island-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/oak-island/full-20270101/' # /assets photos are recompressed on publish
b.VERSION='20270101-plain'
b.ART=b.SHARED='/assets/oak-island-plain-20270101/' # runner wears the lime Arsenal shirt and turns his cap round
b.TEXT='tools/data/oak-island-plain.txt'
b.SIZES='tools/data/oak-island-plain-sizes.json'
b.PREFIX='NC-';b.EDITION='oak-island-plain';b.DOC='zh19'
b.H1=20
b.TITLE='Run50 #第16州｜北卡罗莱纳：橡树岛马拉松｜奖牌比我的脸还大'
b.DESCRIPTION='第16个州，北卡罗莱纳。到起点的时候，跑全马的人已经跑没影了。在一座看不见海的海岛上追了一路，拿到一块比脸还大的奖牌。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-oak-island-cn-flat.jpg'
b.OFFICIAL=set('014 041 042 043 072'.split())
b.SIQI=set('001 091'.split())
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'006':'资料图','003':'制图 / Arsenan','011':'资料图'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('NC-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

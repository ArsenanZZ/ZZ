"""Build the plain-white (素白版) Mississippi article with the Delaware layout.

Text, photo order and captions: tools/data/mississippi-plain.txt
Poster and map: draw_mississippi_poster.py, build_mississippi_poster_map.py
A new article: no earlier edition. DOC is set when its journal reader copy is added.
"""
import json,re
from PIL import Image
import build_delaware_plain as b

b.PAGE='run50/wechat/mississippi-gulf-coast-marathon-2026-editorial.html'
b.PHOTOS='run50/wechat-new/media/mississippi/full-20261226/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/mississippi-plain-20261226/' # runner wears this race's shirt
b.TEXT='tools/data/mississippi-plain.txt'
b.SIZES='tools/data/mississippi-plain-sizes.json'
b.PREFIX='MS-';b.EDITION='mississippi-plain';b.DOC=None
b.TITLE='Run50 #第40州｜密西西比：墨西哥湾海岸马拉松｜顶着九级大风跑'
b.DESCRIPTION='第40个州，密西西比。顶着八九级大风，沿着墨西哥湾跑，帽子飞了，厕所倒了，沙子拍在脸上，最后一路跑进棒球场，领回一只海豚奖牌。'
b.COVER='https://zhennanzhang.com/assets/mississippi-plain-20261226/cover.jpg'
b.OFFICIAL={'m018','m105'}
b.SIQI={'m013','m120'}
b.STRANGER={'m016','m080','m117'}
b.UNCREDITED=set()
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES
 if not sizes.exists():
  found={}
  for f in sorted((b.ROOT/b.PHOTOS).glob('MS-*.webp')):
   with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
  sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build()
 page=b.ROOT/b.PAGE;t=page.read_text('utf8')
 t,n=re.subn(r'<a href="[^"]*"[^>]*>(?:旧版（摄影杂志版）|唠嗑版)</a>','',t);assert n==2
 page.write_text(t,'utf8',newline='\n')
 if b.DOC:b.reader()

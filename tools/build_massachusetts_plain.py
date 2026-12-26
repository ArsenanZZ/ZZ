"""Build the plain-white (素白版) Massachusetts article with the Delaware layout.

Text, photo order and captions: tools/data/massachusetts-plain.txt
The previous edition stays at massachusetts-holyoke-marathon-d-rail.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat-new/massachusetts-holyoke-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'d-rail.html',NAME+'d-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/massachusetts/full-20261226/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/massachusetts-plain-20261226/' # runner wears this race's shirt
b.TEXT='tools/data/massachusetts-plain.txt'
b.SIZES='tools/data/massachusetts-plain-sizes.json'
b.PREFIX='MA-';b.EDITION='massachusetts-plain';b.DOC='zh41'
b.TITLE='Run50 #第34州｜马萨诸塞：霍利奥克马拉松｜排球老家一圈一个坡'
b.DESCRIPTION='新英格兰六连赛第三天，在排球的老家绕着水库跑了十二圈，碰见一只不肯露脸的鹿。第四天去佛蒙特跑五公里，看廊桥，住进树林里的农场。'
b.COVER='https://zhennanzhang.com/assets/run50-cn-final-20261002/Run50-34-Massachusetts-Taller-Footer-Panels.jpg'
b.HERO_CREDIT='摄影 / Arsenan、Siqi'
b.OFFICIAL=set()
b.SIQI=set("15- 21-1 13- 18- 10 22- 22-1 38 37-4 14- 24- 26- 18-1 30- 36- 23- 50 65 68-1 83 87".split())
b.STRANGER=set()
b.UNCREDITED=set("13 16- 34-1 35- 35-1 37-2 27-1 47-1 48 66-1 67 73 74-3 84 85 79".split()) # photographer not recorded in the old article

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES
 if not sizes.exists():
  found={}
  for f in sorted((b.ROOT/b.PHOTOS).glob('MA-*.webp')):
   with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
  sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build();b.reader()

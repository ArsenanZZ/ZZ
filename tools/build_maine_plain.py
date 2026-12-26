"""Build the plain-white (素白版) Maine article with the Delaware layout.

Text, photo order and captions: tools/data/maine-plain.txt
The previous edition stays at maine-sanford-marathon-d-rail.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat-new/maine-sanford-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'d-rail.html',NAME+'d-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/maine/full-20261226/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/maine-plain-20261226/' # runner wears this race's shirt
b.TEXT='tools/data/maine-plain.txt'
b.SIZES='tools/data/maine-plain-sizes.json'
b.PREFIX='ME-';b.EDITION='maine-plain';b.DOC='zh42'
b.TITLE='Run50 #第35州｜缅因：桑福德马拉松｜热狗日跑完六天四马'
b.DESCRIPTION='新英格兰六连赛最后两天。先在新罕布什尔跑五公里，跟农场的Paul告别，再到缅因来回跑十四圈，正好赶上热狗日，最后和Siqi一起冲过终点。'
b.COVER='https://zhennanzhang.com/assets/run50-cn-final-20261002/Run50-35-Maine-Taller-Footer-Panels.jpg'
b.HERO_CREDIT='摄影 / Arsenan、Siqi、赛事官方'
b.OFFICIAL=set("26 25-1 27-2 33 38 37 33-2 29 40 42 47 29-1".split())
b.SIQI=set("10-1 08 07 11 14 31 39 37-1 44 46 44-1 01 03 13 17 19-1 29-2 41-1".split())
b.STRANGER=set()
b.UNCREDITED=set() # no credit in the old article: Arsenan, except shots he is in that are not selfies (Siqi)

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES
 if not sizes.exists():
  found={}
  for f in sorted((b.ROOT/b.PHOTOS).glob('ME-*.webp')):
   with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
  sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build();b.reader()

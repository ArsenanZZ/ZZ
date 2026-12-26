"""Build the plain-white (素白版) Rhode Island article with the Delaware layout.

Text, photo order and captions: tools/data/rhode-island-plain.txt
The previous edition stays at rhode-island-woonsocket-marathon-d-rail.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat-new/rhode-island-woonsocket-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'d-rail.html',NAME+'d-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/rhode-island/full-20261225/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/rhode-island-plain-20261225/' # runner wears this race's shirt
b.TEXT='tools/data/rhode-island-plain.txt'
b.SIZES='tools/data/rhode-island-plain-sizes.json'
b.PREFIX='RI-';b.EDITION='rhode-island-plain';b.DOC='zh40'
b.TITLE='Run50 #第33州｜罗得岛：文索基特马拉松｜全美最小的州跑十六圈'
b.DESCRIPTION='新英格兰六连赛第二天，凌晨三点四十出门，沿着铁轨边的步道来回跑十六圈。Siqi举着加油牌拍了一路，还见到了一直没见过面的网友。'
b.COVER='https://zhennanzhang.com/assets/run50-cn-final-20261002/Run50-33-Rhode-Island-No-Connector.jpg'
b.HERO_CREDIT='摄影 / Arsenan、Siqi'
b.OFFICIAL=set()
b.SIQI=set("004-1 004-2 0015 0015-1 020 005-1 005-2 0013 009 0011 008 0010 0013-2 007-1 0012-1 0012-2 0017 0016 006 018-3 018-4 0014 019 021 021-1 026 027-1 028 001".split())
b.STRANGER=set()
b.UNCREDITED=set() # no credit in the old article: Arsenan, except shots he is in that are not selfies (Siqi)

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES
 if not sizes.exists():
  found={}
  for f in sorted((b.ROOT/b.PHOTOS).glob('RI-*.webp')):
   with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
  sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build();b.reader()

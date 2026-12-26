"""Build the plain-white (素白版) Omaha article with the Delaware layout.

Text, photo order and captions: tools/data/omaha-plain.txt
The previous edition stays at omaha-marathon-editorial-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/omaha-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'editorial.html',NAME+'editorial-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/omaha/full-20261226/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/omaha-plain-20261226/' # runner wears this race's shirt
b.TEXT='tools/data/omaha-plain.txt'
b.SIZES='tools/data/omaha-plain-sizes.json'
b.PREFIX='NE-';b.EDITION='omaha-plain';b.DOC='zh43'
b.TITLE='Run50 #第36州｜内布拉斯加：奥马哈马拉松｜股神老家多跑三公里'
b.DESCRIPTION='中秋节下班出发，开车去巴菲特老家跑马。离收摊三分钟领到号码布，绕错路多跑了三公里，跨过大桥跑到爱荷华，和Siqi一起跑完第36个州。'
b.COVER='https://zhennanzhang.com/assets/run50-cn-final-20261002/Run50-36-Nebraska-Taller-Footer-Panels.jpg'
b.HERO_CREDIT='摄影 / Arsenan、Siqi、赛事官方'
b.OFFICIAL=set("17-2 22-1-2 28-8-4 28-99-1 50-11".split())
b.SIQI=set("02 51 54".split())
b.STRANGER=set()
b.UNCREDITED={'55'} # both of them are in it; photographer not recorded
b.CREDITS={'44':'摄影 / 志愿者'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES
 if not sizes.exists():
  found={}
  for f in sorted((b.ROOT/b.PHOTOS).glob('NE-*.webp')):
   with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
  sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build();b.reader()

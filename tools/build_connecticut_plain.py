"""Build the plain-white (素白版) Connecticut article with the Delaware layout.

Text, photo order and captions: tools/data/connecticut-plain.txt
The previous edition stays at connecticut-simsbury-marathon-d-rail.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat-new/connecticut-simsbury-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'d-rail.html',NAME+'d-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/connecticut/full-20261225/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/connecticut-plain-20261225/' # runner wears this race's shirt
b.TEXT='tools/data/connecticut-plain.txt'
b.SIZES='tools/data/connecticut-plain-sizes.json'
b.PREFIX='CT-';b.EDITION='connecticut-plain';b.DOC='zh39'
b.TITLE='Run50 #第32州｜康涅狄格：辛斯伯里马拉松｜六天四马第一天慢慢跑'
b.DESCRIPTION='新英格兰六连赛第一天，和 Siqi 先去看了尼亚加拉瀑布，再到辛斯伯里跑马。凌晨五点起跑，十二圈，每圈都路过同一排小鸭子。'
b.COVER='https://zhennanzhang.com/assets/run50-cn-final-20261002/Run50-32-Connecticut-Sculpted-Relief-Preview.jpg'
b.HERO_CREDIT='摄影 / Arsenan、Siqi'
b.OFFICIAL=set()
b.SIQI={'2','11','11-1','24','25','26','30-0','30-1','30-2','41','42','44','50','50-1','51','52','52-1','55','55-1','56','61-1'}
b.STRANGER=set()

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES
 if not sizes.exists():
  found={}
  for f in sorted((b.ROOT/b.PHOTOS).glob('CT-*.webp')):
   with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
  sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build();b.reader()

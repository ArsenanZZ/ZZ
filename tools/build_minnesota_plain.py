"""Build the plain-white (素白版) Minnesota article with the Delaware layout.

Text, photo order and captions: tools/data/minnesota-plain.txt
The previous edition is minnesota-med-city-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat-new/minnesota-med-city-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/minnesota/full-20260920/'
b.ART=b.SHARED='/assets/minnesota-plain-20261225/' # runner wears this race's shirt
b.TEXT='tools/data/minnesota-plain.txt'
b.SIZES='tools/data/minnesota-plain-sizes.json'
b.PREFIX='MN-';b.EDITION='minnesota-plain';b.DOC='zh38'
b.H1=19.5
b.TITLE='Run50 #第31州｜明尼苏达：罗切斯特马拉松｜一万多个湖，生日跑进四小时'
b.DESCRIPTION='和 Siqi 去明尼苏达跑马，从机场边的农田沿赞布罗河跑进罗切斯特。忘带了能量胶，还是跑进了四小时，跑完才知道今天过生日。'
b.COVER='https://zhennanzhang.com/run50/wechat-new/media/minnesota/cover-imagegen-v2.webp'
b.OFFICIAL={'020','021','021-1','028','029'}
b.SIQI={'010','011','035','036','037'}
b.STRANGER={'007','038','039'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES
 if not sizes.exists():
  found={}
  for f in sorted((b.ROOT/b.PHOTOS).glob('MN-*.webp')):
   with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
  sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build();b.reader()

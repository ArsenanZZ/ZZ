"""Build the plain-white (素白版) Ordos marathon (RunCN 5, 2017, run into the night) article with the Delaware layout.

Text, photo order and captions: tools/data/ordos-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_ordos17_poster_map.py
Split from the combined 第1-6站 page; it has no earlier edition of its own. DOC is set when its journal reader copy is added.
"""
import json,re
from PIL import Image
import build_delaware_plain as b

b.SERIES='RunCN'
b.PAGE='run50/wechat/ordos-marathon-2017-editorial.html'
b.PHOTOS='run50/wechat-new/media/ordos/full-20270203/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/ordos-plain-20270203/'
b.TEXT='tools/data/ordos-plain.txt'
b.SIZES='tools/data/ordos-plain-sizes.json'
b.PREFIX='ORD-';b.EDITION='ordos-plain';b.DOC='zh238';b.SPLIT_PHOTO='0842'
b.H1=20
b.TITLE='RunCN #第2省｜内蒙古：鄂尔多斯马拉松｜从天亮跑到天黑'
b.DESCRIPTION='2017年8月，我从北京坐硬座去鄂尔多斯。下午五点起跑，跑过日落，跑到满城亮灯，二十八公里岔气撞墙，最后靠一块西瓜跑到终点。第二天还去响沙湾骑了骆驼。'
b.COVER='https://zhennanzhang.com/assets/ordos-plain-20270203/cover.jpg?v=20270220-province'
b.OFFICIAL={'1540','0010'}
b.SIQI=set()
b.STRANGER={'0912'}
b.CREDITS={'0148':'摄影 / 同行朋友','0215':'摄影 / 同行朋友','1441-1443':'摄影 / 同行朋友','0868':'截图 / Arsenan','1542':'证书 / 赛事官方'}
b.UNCREDITED=set()

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('ORD-*.webp')):
  with Image.open(f) as im:found[f.stem[4:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build()
 page=b.ROOT/b.PAGE;t=page.read_text('utf8')
 t,n=re.subn(r'<a href="[^"]*"[^>]*>(?:旧版（摄影杂志版）|唠嗑版)</a>','',t);assert n==2
 page.write_text(t,'utf8',newline='\n')
 if b.DOC:b.reader()

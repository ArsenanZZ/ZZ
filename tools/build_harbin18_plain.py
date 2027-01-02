"""Build the plain-white (素白版) Harbin marathon (RunCN 3, 2018, his second time) article with the Delaware layout.

Text, photo order and captions: tools/data/harbin18-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_harbin18_poster_map.py
A new article with no earlier edition. DOC is set when its journal reader copy is added.
"""
import json,re
from PIL import Image
import build_delaware_plain as b

b.SERIES='RunCN'
b.PAGE='run50/wechat/harbin-marathon-2018-editorial.html'
b.PHOTOS='run50/wechat-new/media/harbin2018/full-20270218/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/harbin2018-plain-20270218/'
b.TEXT='tools/data/harbin18-plain.txt'
b.SIZES='tools/data/harbin18-plain-sizes.json'
b.PREFIX='H18-';b.EDITION='harbin18-plain';b.DOC='zh246';b.SPLIT_PHOTO='8024'
b.H1=20
b.TITLE='RunCN #第3省｜黑龙江#2：哈尔滨马拉松｜三十八公里有饺子'
b.DESCRIPTION='2018年8月26日，我坐绿皮车回哈尔滨考雅思，顺便跑了第二次哈马。红肠、菇娘儿、格瓦斯，一路吃到三十八公里，坐下来吃了一碗饺子，五个多小时跑到太阳岛。'
b.COVER='https://zhennanzhang.com/assets/harbin2018-plain-20270218/cover.jpg?v=20270220-province'
b.OFFICIAL=set()
b.SIQI=set()
b.STRANGER=set()
b.CREDITS={'8023':'摄影 / 跑步维生素 badboy Jason','8024':'摄影 / 跑步维生素 Laofu','8025':'摄影 / 跑步维生素 踏雪','8026':'摄影 / 荒野 孤舟','8029':'摄影 / 何俊','8030':'摄影 / ML翔子','0827':'截图 / Arsenan',**dict.fromkeys(('8089','8091','8092','8099','0820','0536','8086','0765'),'摄影 / Arsenan、朋友')}
b.UNCREDITED=set()

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('H18-*.webp')):
  with Image.open(f) as im:found[f.stem[4:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build()
 page=b.ROOT/b.PAGE;t=page.read_text('utf8')
 t,n=re.subn(r'<a href="[^"]*"[^>]*>(?:旧版（摄影杂志版）|唠嗑版)</a>','',t);assert n==2
 page.write_text(t,'utf8',newline='\n')
 if b.DOC:b.reader()

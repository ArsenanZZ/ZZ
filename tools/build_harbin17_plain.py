"""Build the plain-white (素白版) Harbin marathon (RunCN 6, 2017, home) article with the Delaware layout.

Text, photo order and captions: tools/data/harbin17-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_harbin17_poster_map.py
Split from the combined 第1-6站 page; it has no earlier edition of its own. DOC is set when its journal reader copy is added.
"""
import json,re
from PIL import Image
import build_delaware_plain as b

b.SERIES='RunCN'
b.PAGE='run50/wechat/harbin-marathon-2017-editorial.html'
b.PHOTOS='run50/wechat-new/media/harbin2017/full-20270205/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/harbin2017-plain-20270205/'
b.TEXT='tools/data/harbin17-plain.txt'
b.SIZES='tools/data/harbin17-plain-sizes.json'
b.PREFIX='H17-';b.EDITION='harbin17-plain';b.DOC='zh240';b.SPLIT_PHOTO='0252'
b.H1=20
b.TITLE='RunCN #第3省｜黑龙江：哈尔滨马拉松｜回家吃了四十二公里'
b.DESCRIPTION='2017年8月26日，鄂尔多斯跑完才七天，我回家乡跑哈马。红肠、马迭尔、格瓦斯，一路吃过去，爸妈在终点加油。净成绩4小时19分57秒，第一次从头跑到尾。'
b.COVER='https://zhennanzhang.com/assets/harbin2017-plain-20270205/cover.jpg?v=20270220-province'
b.OFFICIAL=set()
b.SIQI=set()
b.STRANGER={'0370','0393','0395','0396','0397','0398','0399','0400','0403','0338'}
b.CREDITS={'0252':'摄影 / 跑步维生素','0270':'摄影 / 跑步维生素','0354':'摄影 / 跑步维生素','0341':'摄影 / 67','0345':'摄影 / 风从草原走过','0355':'摄影 / 何俊','0357':'摄影 / 万小玲','0329':'摄影 / 夏夏','0391':'证书 / 赛事官方','0344':'截图 / Arsenan'}
b.UNCREDITED=set()

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('H17-*.webp')):
  with Image.open(f) as im:found[f.stem[4:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build()
 page=b.ROOT/b.PAGE;t=page.read_text('utf8')
 t,n=re.subn(r'<a href="[^"]*"[^>]*>(?:旧版（摄影杂志版）|唠嗑版)</a>','',t);assert n==2
 page.write_text(t,'utf8',newline='\n')
 if b.DOC:b.reader()

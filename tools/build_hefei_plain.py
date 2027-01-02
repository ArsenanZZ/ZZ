"""Build the plain-white (素白版) Hefei half marathon (RunCN 3, 2017, on his birthday) article with the Delaware layout.

Text, photo order and captions: tools/data/hefei-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_hefei17_poster_map.py
Split from the combined 第1-6站 page; it has no earlier edition of its own. DOC is set when its journal reader copy is added.
"""
import json,re
from PIL import Image
import build_delaware_plain as b

b.SERIES='Travel'
b.PAGE='run50/wechat/hefei-marathon-2017-editorial.html'
b.PHOTOS='run50/wechat-new/media/hefei/full-20270204/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/hefei-plain-20270204/'
b.TEXT='tools/data/hefei-plain.txt'
b.SIZES='tools/data/hefei-plain-sizes.json'
b.PREFIX='HEF-';b.EDITION='hefei-plain';b.DOC='zh239';b.SPLIT_PHOTO='0174'
b.H1=20
b.TITLE='Travel｜安徽：合肥半程马拉松｜母亲节，也是我生日'
b.DESCRIPTION='2017年5月14日，母亲节，也是我的生日。我从武汉坐动车去合肥跑大圩半马，赛前逛了中科大，还吃了一大盆小龙虾。净成绩1小时31分43秒，到今天还是我的半马PB。'
b.COVER='https://zhennanzhang.com/assets/hefei-plain-20270204/cover.jpg?v=20270220-province'
b.OFFICIAL=set()
b.SIQI=set()
b.STRANGER={'0141'}
b.CREDITS={'0174':'摄影 / 风从草原走过','0163':'摄影 / 风从草原走过','0176':'摄影 / Limbo','0184':'摄影 / 三宅一生','0015':'截图 / Arsenan','0137':'截图 / Arsenan','0138':'截图 / Arsenan','0201':'摄影 / 家人','0332':'摄影 / 同学','0374':'摄影 / 跑友','0451':'摄影 / 跑友'}
b.UNCREDITED=set()

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('HEF-*.webp')):
  with Image.open(f) as im:found[f.stem[4:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build()
 page=b.ROOT/b.PAGE;t=page.read_text('utf8')
 t,n=re.subn(r'<a href="[^"]*"[^>]*>(?:旧版（摄影杂志版）|唠嗑版)</a>','',t);assert n==2
 page.write_text(t,'utf8',newline='\n')
 if b.DOC:b.reader()

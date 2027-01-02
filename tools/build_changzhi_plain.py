"""Build the plain-white (素白版) Changzhi marathon (RunCN 4, 2017, his first full) article with the Delaware layout.

Text, photo order and captions: tools/data/changzhi-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_changzhi17_poster_map.py
Split from the combined 第1-6站 page; it has no earlier edition of its own. DOC is set when its journal reader copy is added.
"""
import json,re
from PIL import Image
import build_delaware_plain as b

b.SERIES='RunCN'
b.PAGE='run50/wechat/changzhi-marathon-2017-editorial.html'
b.PHOTOS='run50/wechat-new/media/changzhi/full-20270106/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/changzhi-plain-20270202/'
b.TEXT='tools/data/changzhi-plain.txt'
b.SIZES='tools/data/changzhi-plain-sizes.json'
b.PREFIX='CZH-';b.EDITION='changzhi-plain';b.DOC='zh237';b.SPLIT_PHOTO='335'
b.H1=20
b.TITLE='RunCN #第1省｜山西：长治马拉松｜首个全马，越跑越黑'
b.DESCRIPTION='2017年7月，我以为山西凉快，就把第一个全马放在了长治。逛了上党门和城隍庙，二十一公里以后大太阳、大上坡，撞了墙，走走跑跑到了终点。'
b.COVER='https://zhennanzhang.com/assets/changzhi-plain-20270202/cover.jpg?v=20270220-province'
b.OFFICIAL=set()
b.SIQI=set()
b.STRANGER={'351'}
b.CREDITS={'353':'截图 / Arsenan','364':'截图 / Arsenan','374':'截图 / Arsenan','400':'摄影 / 长治县新闻中心','901':'照片截图 / Arsenan'}
b.UNCREDITED=set()

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('CZH-*.webp')):
  with Image.open(f) as im:found[f.stem[4:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build()
 page=b.ROOT/b.PAGE;t=page.read_text('utf8')
 t,n=re.subn(r'<a href="[^"]*"[^>]*>(?:旧版（摄影杂志版）|唠嗑版)</a>','',t);assert n==2
 page.write_text(t,'utf8',newline='\n')
 if b.DOC:b.reader()

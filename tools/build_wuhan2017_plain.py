"""Build the plain-white (素白版) Wuhan half marathon (RunCN 2, 2017) article with the Delaware layout.

Text, photo order and captions: tools/data/wuhan2017-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_wuhan17_poster_map.py
Split from the combined 第1-6站 page; it has no earlier edition of its own. DOC is set when its journal reader copy is added.
"""
import json,re
from PIL import Image
import build_delaware_plain as b

b.SERIES='Travel'
b.PAGE='run50/wechat/wuhan-half-marathon-2017-editorial.html'
b.PHOTOS='run50/wechat-new/media/wuhan2017/full-20270106/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/wuhan2017-plain-20270201/'
b.TEXT='tools/data/wuhan2017-plain.txt'
b.SIZES='tools/data/wuhan2017-plain-sizes.json'
b.PREFIX='WUH-';b.EDITION='wuhan2017-plain';b.DOC='zh236';b.SPLIT_PHOTO='163'
b.H1=20
b.TITLE='Travel｜湖北：武汉半马｜大雨里跑过长江大桥'
b.DESCRIPTION='2017年的汉马，满城都是黄衣服。从江汉路起跑，到长江大桥上下起了大雨，江城的人打着伞，一路喊着加油。'
b.COVER='https://zhennanzhang.com/assets/wuhan2017-plain-20270201/cover.jpg?v=20270220-province'
b.OFFICIAL={'172-174','175','354','180-183','222-187','189-193','198'}
b.SIQI=set()
b.STRANGER={'253','252','265','251','275','213','207'}
b.CREDITS={**dict.fromkeys(('300','603-675','620','680'),'摄影 / Arsenan、朋友'),'227':'截图 / Arsenan'}
b.UNCREDITED=set()

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('WUH-*.webp')):
  with Image.open(f) as im:found[f.stem[4:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build()
 page=b.ROOT/b.PAGE;t=page.read_text('utf8')
 t,n=re.subn(r'<a href="[^"]*"[^>]*>(?:旧版（摄影杂志版）|唠嗑版)</a>','',t);assert n==2
 page.write_text(t,'utf8',newline='\n')
 if b.DOC:b.reader()

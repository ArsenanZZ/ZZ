"""Build the plain-white (素白版) Yuan'an (RunCN 1, 2017) article with the Delaware layout.

Text, photo order and captions: tools/data/yuanan-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_yuanan_poster_map.py
Split from the combined 第1-6站 page; it has no earlier edition of its own. DOC is set when its journal reader copy is added.
"""
import json,re
from PIL import Image
import build_delaware_plain as b

b.SERIES='Travel'
b.PAGE='run50/wechat/yuanan-marathon-editorial.html'
b.PHOTOS='run50/wechat-new/media/yuanan/full-20270106/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/yuanan-plain-20270131/'
b.TEXT='tools/data/yuanan-plain.txt'
b.SIZES='tools/data/yuanan-plain-sizes.json'
b.PREFIX='YUA-';b.EDITION='yuanan-plain';b.DOC='zh235';b.SPLIT_PHOTO='150'
b.H1=20
b.TITLE='Travel｜湖北：远安半马｜传奇从油菜花里开始'
b.DESCRIPTION='从东北到武汉读研究生，194斤，出门跑了三个月，报了人生第一个半马。三月的远安全是油菜花，跑完手都拍红了。'
b.COVER='https://zhennanzhang.com/assets/yuanan-plain-20270131/cover.jpg?v=20270220-province'
b.OFFICIAL={'371'}
b.SIQI=set()
b.STRANGER={'359','403'}
b.CREDITS={**dict.fromkeys(('904','905','906','908','913'),'摄影 / Arsenan、朋友'),**dict.fromkeys(('065','239','409'),'截图 / Arsenan'),'451':'证书 / 赛事官方'}
b.UNCREDITED=set()

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('YUA-*.webp')):
  with Image.open(f) as im:found[f.stem[4:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build()
 page=b.ROOT/b.PAGE;t=page.read_text('utf8')
 t,n=re.subn(r'<a href="[^"]*"[^>]*>(?:旧版（摄影杂志版）|唠嗑版)</a>','',t);assert n==2
 page.write_text(t,'utf8',newline='\n')
 if b.DOC:b.reader()

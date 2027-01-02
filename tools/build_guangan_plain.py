"""Build the plain-white (素白版) Guang'an (RunCN 7, 2017) article with the Delaware layout.

Text, photo order and captions: tools/data/guangan-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_guangan_poster_map.py
Split from the combined 第7-9站 page; it has no earlier edition of its own. DOC is set when its journal reader copy is added.
"""
import json,re
from PIL import Image
import build_delaware_plain as b

b.SERIES='RunCN'
b.PAGE='run50/wechat/guangan-marathon-editorial.html'
b.PHOTOS='run50/wechat-new/media/guangan/full-20270106/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/guangan-plain-20270128/'
b.TEXT='tools/data/guangan-plain.txt'
b.SIZES='tools/data/guangan-plain-sizes.json'
b.PREFIX='GAN-';b.EDITION='guangan-plain';b.DOC='zh232';b.SPLIT_PHOTO='042'
b.H1=20
b.TITLE='RunCN #第4省｜四川：广安马拉松｜小平老家发了只猫'
b.DESCRIPTION='写论文写不下去，我一个人坐火车去了广安。下着小雨，起点就在邓小平故里门口，参赛包里有块猫形的牌子，跟着四小时的兔子跑了一个红色马拉松。'
b.COVER='https://zhennanzhang.com/assets/guangan-plain-20270128/cover.jpg?v=20270220-province'
b.OFFICIAL={'042'}
b.SIQI=set()
b.STRANGER={'030','103'}
b.CREDITS={'101': '摄影 / 新华网', '102': '摄影 / 朋友', '112': '摄影 / 朋友', '113': '摄影 / 朋友', '051': '摄影 / Arsenan、朋友', '061': '摄影 / Arsenan、朋友', '091': '摄影 / Arsenan、朋友', '090': '截图 / Arsenan', '089': '证书 / 赛事官方'} # user 2027-01-01: everything else is Arsenan; with friends = Arsenan、朋友; race photos = official; names in watermarks stay
b.UNCREDITED=set()

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('GAN-*.webp')):
  with Image.open(f) as im:found[f.stem[4:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build()
 page=b.ROOT/b.PAGE;t=page.read_text('utf8')
 t,n=re.subn(r'<a href="[^"]*"[^>]*>(?:旧版（摄影杂志版）|唠嗑版)</a>','',t);assert n==2
 page.write_text(t,'utf8',newline='\n')
 if b.DOC:b.reader()

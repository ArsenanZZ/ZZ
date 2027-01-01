"""Build the plain-white (素白版) El Dorado, Kansas (2025) article with the Delaware layout.

Text, photo order and captions: tools/data/el-dorado-plain.txt
Poster and map: draw_simple_posters.py, build_el_dorado_poster_map.py
The previous edition stays at hell-on-gravel-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/hell-on-gravel-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/el-dorado/full-20270116/' # /assets photos are recompressed on publish
b.VERSION='20270116-plain'
b.ART=b.SHARED='/assets/el-dorado-plain-20270116/' # runner wears the blue patterned Arsenal shirt, black visor over a blue headband, lime shoes
b.TEXT='tools/data/el-dorado-plain.txt'
b.SIZES='tools/data/el-dorado-plain-sizes.json'
b.PREFIX='KS-';b.EDITION='el-dorado-plain';b.DOC='zh33'
b.H1=20
b.TITLE='Run50 #第26州｜堪萨斯：地狱砂石马拉松｜冠军跑进了人家农田'
b.DESCRIPTION='第26个州，堪萨斯。全马加起来不到十个人，跑一条笔直的砂石路，喝了一罐值一个州的冰可乐。最后拐错弯跑进了人家农田，从反方向跑回终点，志愿者说，你是第一个。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-hell-on-gravel-cn-flat.jpg'
b.OFFICIAL={'078', '077', '070', '059', '047', '062', '071', '066', '039', '067', '069', '063', '051', '068', '080', '076'}
b.SIQI={'092', '086'}
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'085': '摄影 / Arsenan、朋友', '089': '摄影 / Arsenan'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('KS-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

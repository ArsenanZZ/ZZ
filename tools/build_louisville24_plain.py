"""Build the plain-white (素白版) Louisville, Kentucky (2024) article with the Delaware layout.

Text, photo order and captions: tools/data/louisville24-plain.txt
Poster and map: draw_simple_posters.py, build_louisville24_poster_map.py
The previous edition stays at louisville-marathon-2024-editorial-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/louisville-marathon-2024-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'editorial.html',NAME+'editorial-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/louisville24/full-20270123/' # /assets photos are recompressed on publish
b.VERSION='20270123-plain'
b.ART=b.SHARED='/assets/louisville24-plain-20270123/' # runner wears the black Adidas Runners shirt, denim visor, coral shoes; green sunglasses from mile ten, and the doctoral gown in December
b.TEXT='tools/data/louisville24-plain.txt'
b.SIZES='tools/data/louisville24-plain-sizes.json'
b.PREFIX='KH-';b.EDITION='louisville24-plain';b.DOC='zh28'
b.H1=20
b.TITLE='Run50 #第1州番外｜肯塔基：2024路易斯维尔马拉松｜读完博士再跑一趟'
b.DESCRIPTION='2020年在这里跑了美国的第一个全马，四年以后博士答辩过了，再回来跑一趟。十二月爸妈来参加毕业典礼，一家人看瀑布、住小木屋，还救了一架无人机。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-louisville-2024-cn-flat.jpg'
b.OFFICIAL={'007', '008', '062', '024', '025', '023'}
b.SIQI={'107'}
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'053': '摄影 / 志愿者', '064': '摄影 / Arsenan、家人', '071': '摄影 / Arsenan、家人', '072': '摄影 / Arsenan、家人', '075': '摄影 / Arsenan、家人', '077': '摄影 / Arsenan、家人', '078': '摄影 / Arsenan、家人', '079': '摄影 / Arsenan、家人', '080': '摄影 / Arsenan、家人', '083': '摄影 / Arsenan、家人', '084': '摄影 / Arsenan、家人', '086': '摄影 / Arsenan、家人', '088': '摄影 / Arsenan、家人', '089': '摄影 / Arsenan、家人', '090': '摄影 / Arsenan、家人', '092': '摄影 / Arsenan、家人', '097': '摄影 / Arsenan、家人', '099': '摄影 / Arsenan、家人', '102': '摄影 / Arsenan、家人', '103': '摄影 / Arsenan、家人', '104': '摄影 / Arsenan、家人', '105': '摄影 / Arsenan、家人', '106': '摄影 / Arsenan、家人', '108': '摄影 / Arsenan、家人', '110': '摄影 / Arsenan、家人', '111': '摄影 / Arsenan、家人', '112': '摄影 / Arsenan、家人', '113': '摄影 / Arsenan、家人', '114': '摄影 / Arsenan、家人', '115': '摄影 / Arsenan、家人', '085': '摄影 / Arsenan、朋友', '096': '摄影 / 我爸'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('KH-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

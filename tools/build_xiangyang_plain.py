"""Build the plain-white (素白版) Xiangyang, Hubei (RunCN 24, 2025) article with the Delaware layout.

Text, photo order and captions: tools/data/xiangyang-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_xiangyang_poster_map.py
The previous edition stays at xiangyang-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/xiangyang-marathon-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/xiangyang/full-20270125/' # /assets photos are recompressed on publish
b.VERSION='20270125-plain'
b.ART=b.SHARED='/assets/xiangyang-plain-20270125/' # runner drops the black jacket and runs in the yellow shirt
b.TEXT='tools/data/xiangyang-plain.txt'
b.SIZES='tools/data/xiangyang-plain-sizes.json'
b.PREFIX='XY-';b.EDITION='xiangyang-plain';b.DOC='zh62'
b.H1=20
b.TITLE='RunCN #第24站｜湖北：襄阳马拉松｜每公里都站着大侠'
b.DESCRIPTION='回国补办婚礼，胖了十几斤，还是忍不住跑了个马。冒雨骑东湖，逛襄阳古城，第二天穿着黄球衣，两次跑过汉江，追上四小时的兔子。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-xiangyang.jpg?v=20260628-hubei-abstract'
b.OFFICIAL={'076','078','083','087','107','112','116','119'}
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={**{k:'摄影 / 婚礼摄影师' for k in('006','008','009','010','011','012','013','014')},'032':'摄影 / 武大校友','044':'摄影 / 路人','124':'摄影 / 志愿者'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('XY-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

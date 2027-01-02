"""Build the plain-white (素白版) Xiamen, Fujian (RunCN 10, 2018) article with the Delaware layout.

Text, photo order and captions: tools/data/xiamen-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_xiamen_poster_map.py
The previous edition stays at xiamen-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/xiamen-marathon-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/xiamen/full-20270206/' # /assets photos are recompressed on publish
b.VERSION='20270206-plain1'
b.ART=b.SHARED='/assets/xiamen-plain-20270206/' # runner goes from his jacket to a lilac raincoat to the black Arsenal shirt, in rain all the way
b.TEXT='tools/data/xiamen-plain.txt'
b.SIZES='tools/data/xiamen-plain-sizes.json'
b.PREFIX='XM-';b.EDITION='xiamen-plain';b.DOC='zh48'
b.H1=20
b.TITLE='RunCN #第10站｜福建：厦门马拉松｜环岛路大雨跑进340'
b.DESCRIPTION='2018年的第一个马拉松。半夜骑车到曾厝垵，雨里逛厦大，右胳膊写武大，左胳膊写珞珈。大雨下了一路，手机也泡坏了，净成绩3小时39分33秒，PB快了一刻钟还多。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-xiamen-marathon.jpg?v=20260628-xiamen-fujian-v5'
b.OFFICIAL=set()
b.SIQI=set()
b.STRANGER={'0550'}
b.UNCREDITED=set()
b.CREDITS={**dict.fromkeys(('0475','0474','0477','0482','0483','0484','0486','0488','0742'),'摄影 / 跑步维生素'),'0490':'摄影 / 大福','0523':'摄影 / 我是好银','0606':'摄影 / 临风','0615':'摄影 / 无由','0640':'摄影 / 火星男','0651':'摄影 / 陈小忍','0687':'摄影 / 自然卷','0773':'摄影 / 宋志国','0762':'摄影 / 风从草原走过','0617':'证书 / 赛事官方','0526':'截图 / Arsenan'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('XM-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

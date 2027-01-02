"""Build the plain-white (素白版) Wuxi, Jiangsu (RunCN 11, 2018) article with the Delaware layout.

Text, photo order and captions: tools/data/wuxi-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_wuxi_poster_map.py
The previous edition stays at wuhan-wuxi-marathon-notes-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/wuhan-wuxi-marathon-notes-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/wuxi/full-20270210/' # /assets photos are recompressed on publish
b.VERSION='20270210-plain2'
b.ART=b.SHARED='/assets/wuxi-plain-20270207/' # runner goes from a blue hoodie to the orange pacer vest to the bright green race shirt, clouds giving way to sun
b.TEXT='tools/data/wuxi-plain.txt'
b.SIZES='tools/data/wuxi-plain-sizes.json'
b.PREFIX='WX-';b.EDITION='wuxi-plain';b.DOC='zh49'
b.H1=20
b.TITLE='RunCN #第11站｜江苏：无锡马拉松｜樱花树下慢慢跑'
b.DESCRIPTION='前一天在东湖樱花半马当215的兔子，当天晚上赶到无锡，第二天陪学姐跑全马。穿过鼋头渚的樱花和江南大学，八根香蕉，593张照片，五小时十分钟。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-wuhan-wuxi-marathon-notes.jpg?v=20260628-gpd-v1-lanzhou-wuxi'
b.OFFICIAL=set()
b.SIQI=set()
b.STRANGER={'7002','7005','7028','0106','0253','0379','0410','0037','0482'}
b.UNCREDITED=set()
b.CREDITS={**dict.fromkeys(('8530','8533','0535','0539'),'摄影 / 跑步维生素'),**dict.fromkeys(('8011','8524'),'摄影 / 陈卫华'),**dict.fromkeys(('0474','0473','0478','0479'),'摄影 / Arsenan、童哥'),'8528':'摄影 / 小熊','8529':'摄影 / 大力朋友','0536':'摄影 / 陈默','0538':'摄影 / 宋志国'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('WX-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

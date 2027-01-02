"""Build the plain-white (素白版) Xining, Qinghai (RunCN 30, 2026) article with the Delaware layout.

Text, photo order and captions: tools/data/xining-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_xining_poster_map.py
The previous edition stays at qinghai-xining-marathon-editorial-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/qinghai-xining-marathon-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'editorial.html',NAME+'editorial-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/xining/full-20270111/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/xining-plain-20270111/' # runner wears the red University of Louisville shirt, cap then headband
b.TEXT='tools/data/xining-plain.txt'
b.SIZES='tools/data/xining-plain-sizes.json'
b.PREFIX='XN-';b.EDITION='xining-plain';b.DOC='zh68'
b.H1=20
b.TITLE='RunCN #第17省｜青海：西宁高原马拉松｜踩着盐湖水跑全马'
b.DESCRIPTION='就带了一双鞋。前一天在日月山湿了一次，在茶卡盐湖又湿了一次，第二天穿着它，在西宁的小雨里跑完一场全马。'
b.COVER='https://zhennanzhang.com/assets/runcn-qinghai-cover-20261011.jpg?v=20270220-province'
b.OFFICIAL={'093','097','098','106','109','111','114'}
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('XN-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

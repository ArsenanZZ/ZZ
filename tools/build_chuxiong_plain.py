"""Build the plain-white (素白版) Chuxiong, Yunnan (RunCN 28, 2026) article with the Delaware layout.

Text, photo order and captions: tools/data/chuxiong-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_chuxiong_poster_map.py
The previous edition stays at chuxiong-marathon-editorial-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/chuxiong-marathon-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'editorial.html',NAME+'editorial-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/chuxiong/full-20270109/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/chuxiong-plain-20270109/' # runner wears the green and white hooped Sporting shirt and teal visor
b.TEXT='tools/data/chuxiong-plain.txt'
b.SIZES='tools/data/chuxiong-plain-sizes.json'
b.PREFIX='CX-';b.EDITION='chuxiong-plain';b.DOC='zh66'
b.H1=20
b.TITLE='RunCN #第15省｜云南：楚雄马拉松｜穿成毛毛虫跑火城'
b.DESCRIPTION='凉都跑完，来了火城。拖着箱子去起点，像搬家；一道绿一道白，像条毛毛虫。没赶上火把节，从羊汤锅一条街跑过去两回，跑完还得赶下午两点的高铁。'
b.COVER='https://zhennanzhang.com/assets/runcn-chuxiong-cover-20261011.jpg?v=20270220-province'
b.OFFICIAL={'001','066','067','073','078','087','101','105','112','115'}
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'003': '摄影 / Arsenan、朋友', '015': '摄影 / Arsenan、朋友', '016': '摄影 / Arsenan、朋友', '024': '摄影 / Arsenan、朋友', '037': '摄影 / Arsenan、朋友', '044': '摄影 / Arsenan、朋友', '045': '摄影 / Arsenan、朋友', '057': '摄影 / Arsenan、朋友', '111': '摄影 / Arsenan、朋友'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('CX-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

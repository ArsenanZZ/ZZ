"""Build the plain-white (素白版) Liupanshui, Guizhou (RunCN 27, 2026) article with the Delaware layout.

Text, photo order and captions: tools/data/liupanshui-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_liupanshui_poster_map.py
The previous edition stays at liupanshui-marathon-editorial-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/liupanshui-marathon-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'editorial.html',NAME+'editorial-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/liupanshui/full-20270108/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/liupanshui-plain-20270108/' # runner wears the navy pinstripe Spain shirt
b.TEXT='tools/data/liupanshui-plain.txt'
b.SIZES='tools/data/liupanshui-plain-sizes.json'
b.PREFIX='LPS-';b.EDITION='liupanshui-plain';b.DOC='zh65'
b.H1=20
b.TITLE='RunCN #第10省｜贵州#2：六盘水马拉松｜凉都把我晒黑了'
b.DESCRIPTION='2018年没中签，2026年补上。回国不到一周，去贵州六盘水跑马拉松，前一天还钻了趟乌蒙山。都说这里十九度，前半程，是。'
b.COVER='https://zhennanzhang.com/assets/runcn-liupanshui-cover-20261009.jpg?v=20270220-province'
b.OFFICIAL={'048','049','050','051','052','053','055','057','059','065','070','071','072','073'}
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'006': '摄影 / Arsenan、朋友', '017': '摄影 / Arsenan、朋友', '024': '摄影 / Arsenan、朋友', '025': '摄影 / Arsenan、朋友', '026': '摄影 / Arsenan、朋友', '027': '摄影 / Arsenan、朋友', '028': '摄影 / Arsenan、朋友', '035': '摄影 / Arsenan、朋友', '064': '摄影 / Arsenan、朋友', '069': '摄影 / Arsenan、朋友', '074': '摄影 / Arsenan、朋友', '076': '摄影 / Arsenan、朋友', '077': '摄影 / Arsenan、朋友'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('LPS-*.webp')):
  with Image.open(f) as im:found[f.stem[4:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

"""Build the plain-white (素白版) Wuhan, Hubei (RunCN 12, 2018) article with the Delaware layout.

Text, photo order and captions: tools/data/wuhan18-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_wuhan18_poster_map.py
The previous edition stays at wuhan-marathon-2018-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/wuhan-marathon-2018-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/wuhan2018/full-20270208/' # /assets photos are recompressed on publish
b.VERSION='20270208-plain1'
b.ART=b.SHARED='/assets/wuhan18-plain-20270208/' # runner goes from a denim jacket to the yellow race shirt and red visor, haze giving way to sun
b.TEXT='tools/data/wuhan18-plain.txt'
b.SIZES='tools/data/wuhan18-plain-sizes.json'
b.PREFIX='W18-';b.EDITION='wuhan18-plain';b.DOC='zh50'
b.H1=20
b.TITLE='RunCN #第12站｜湖北：武汉马拉松｜跑过宿舍门口'
b.DESCRIPTION='2018年武汉马拉松，第一次在武汉跑全马。过长江大桥，进东湖，室友和师弟等在宿舍门口。衣服背后印着八个字，别跑太快，咱得吃饱。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-wuhan-marathon-2018.jpg?v=20260628-hubei-abstract'
b.OFFICIAL=set()
b.SIQI=set()
b.STRANGER={'0125','0362'}
b.UNCREDITED=set()
b.CREDITS={**dict.fromkeys(('0958','0960','0963','1022'),'摄影 / 跑步维生素'),**dict.fromkeys(('0075','0099','0631','0734','0754','0763','0750','0962'),'摄影 / Arsenan、朋友')}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('W18-*.webp')):
  with Image.open(f) as im:found[f.stem[4:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

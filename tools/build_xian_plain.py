"""Build the plain-white (素白版) Xi'an, Shaanxi (RunCN 13, 2019) article with the Delaware layout.

Text, photo order and captions: tools/data/xian-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_xian_poster_map.py
The previous edition stays at xian-city-wall-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/xian-city-wall-marathon-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/xian/full-20270214/' # /assets photos are recompressed on publish
b.VERSION='20270214-plain'
b.ART=b.SHARED='/assets/xian-plain-20270214/' # runner goes from the black T-shirt of the trip to the blue race shirt in the rain, then the denim jacket at Hukou
b.TEXT='tools/data/xian-plain.txt'
b.SIZES='tools/data/xian-plain-sizes.json'
b.PREFIX='XA-';b.EDITION='xian-plain';b.DOC='zh51'
b.H1=20
b.TITLE='RunCN #第13站｜陕西：西安城墙马拉松｜一公里换一个朝代'
b.DESCRIPTION='先看兵马俑和大雁塔，再冒着雨在西安老城墙上跑半马，晚上去爬华山，最后看壶口的黄河。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-xian-city-wall-marathon.jpg?v=20260628-xian-dalian-clean-a'
b.OFFICIAL=set()
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'0721':'摄影 / 大唐春天','0329':'摄影 / 菊子','0330':'摄影 / 贰叁','0429':'摄影 / 雪','0722':'摄影 / Jack.Te','0280':'摄影 / 海风13','0268':'摄影 / 娃娃','0335':'摄影 / 娃娃','0254':'摄影 / 志愿者'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('XA-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

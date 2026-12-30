"""Build the plain-white (素白版) San Francisco, California article with the Delaware layout.

Text, photo order and captions: tools/data/san-francisco-plain.txt
Poster and map: draw_simple_posters.py, build_san_francisco_poster_map.py
The previous edition stays at san-francisco-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/san-francisco-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/san-francisco/full-20261230/' # /assets photos are recompressed on publish
b.VERSION='20261230-plain'
b.ART=b.SHARED='/assets/san-francisco-plain-20261230/' # runner wears this race's jersey
b.TEXT='tools/data/san-francisco-plain.txt'
b.SIZES='tools/data/san-francisco-plain-sizes.json'
b.PREFIX='SF-';b.EDITION='san-francisco-plain';b.DOC='zh4'
b.TITLE='Run50 #第4州｜加州：旧金山马拉松｜雾里跑两遍金门大桥'
b.DESCRIPTION='第4个州，加州。和Siqi拉着箱子爬坡，披着红毯子看金门大桥的日落，骑车游城，第二天在雾里把大桥跑了两遍。冷得不行的绿色长袖，后半程又热得脱下来丢在了路边。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-san-francisco-cn-flat.jpg'
b.OFFICIAL=set('077 078 088 096 097 100 101 102 122 130 131'.split())
b.SIQI=set('019 021 036 048'.split())
b.STRANGER=set('090 099'.split())
b.UNCREDITED=set()
b.CREDITS={'001':'资料图','016':'摄影 / Anastasia'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('SF-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

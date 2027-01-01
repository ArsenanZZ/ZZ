"""Build the plain-white (素白版) Greer, South Carolina (2024) article with the Delaware layout.

Text, photo order and captions: tools/data/greer-plain.txt
Poster and map: draw_simple_posters.py, build_greer_poster_map.py
The previous edition stays at south-carolina-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/south-carolina-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/greer/full-20270103/' # /assets photos are recompressed on publish
b.VERSION='20270103-plain'
b.ART=b.SHARED='/assets/greer-plain-20270103/' # runner wears the teal Arsenal shirt and green bandana
b.TEXT='tools/data/greer-plain.txt'
b.SIZES='tools/data/greer-plain-sizes.json'
b.PREFIX='SC-';b.EDITION='greer-plain';b.DOC='zh21'
b.H1=20
b.TITLE='Run50 #第18州｜南卡罗莱纳：反波士顿马拉松｜绕小区二十圈最慢有奖'
b.DESCRIPTION='第18个州，南卡罗莱纳。专门给跑不进波士顿的人办的马拉松，一个小区绕二十圈。我们迟到了半小时，也没人管，最热情的观众是一只狗。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-south-carolina-cn-flat.jpg'
b.OFFICIAL=set()
b.SIQI=set('002 003 049 056 063 081'.split())
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'062':'比赛志愿者拍摄','065':'比赛志愿者拍摄'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('SC-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

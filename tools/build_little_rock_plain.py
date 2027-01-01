"""Build the plain-white (素白版) Little Rock, Arkansas (2024) article with the Delaware layout.

Text, photo order and captions: tools/data/little-rock-plain.txt
Poster and map: draw_simple_posters.py, build_little_rock_poster_map.py
The previous edition stays at little-rock-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/little-rock-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/little-rock/full-20270102/' # /assets photos are recompressed on publish
b.VERSION='20270102-plain'
b.ART=b.SHARED='/assets/little-rock-plain-20270102/' # runner wears the maroon Arsenal shirt and red visor
b.TEXT='tools/data/little-rock-plain.txt'
b.SIZES='tools/data/little-rock-plain-sizes.json'
b.PREFIX='AR-';b.EDITION='little-rock-plain';b.DOC='zh20'
b.H1=20
b.TITLE='Run50 #第17州｜阿肯色：小石城马拉松｜克林顿老家全是恐龙'
b.DESCRIPTION='第17个州，阿肯色。为了一块霸王龙奖牌开车去了小石城，都说这儿人少狗多，跑了一圈，狗没看见，恐龙见了一路。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-little-rock-cn-flat.jpg'
b.OFFICIAL=set('030 034 035 057 058 059 060 067 076 078 081'.split())
b.SIQI=set('009 013 014 020 024 084'.split())
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'004':'资料图','005':'资料图','015':'志愿者拍摄'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('AR-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

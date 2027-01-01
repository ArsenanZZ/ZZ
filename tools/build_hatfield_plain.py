"""Build the plain-white (素白版) South Williamson, Kentucky (2024) article with the Delaware layout.

Text, photo order and captions: tools/data/hatfield-plain.txt
Poster and map: draw_simple_posters.py, build_hatfield_poster_map.py
The previous edition stays at hatfield-mccoy-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/hatfield-mccoy-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/hatfield/full-20270118/' # /assets photos are recompressed on publish
b.VERSION='20270118-plain'
b.ART=b.SHARED='/assets/hatfield-plain-20270118/' # runner wears the blue block-pattern Arsenal shirt, blue visor, gold sunglasses, pink shoes
b.TEXT='tools/data/hatfield-plain.txt'
b.SIZES='tools/data/hatfield-plain-sizes.json'
b.PREFIX='HM-';b.EDITION='hatfield-plain';b.DOC='zh25'
b.H1=20
b.TITLE='Run50 #第1州｜肯塔基#2：哈特菲尔德–麦考伊马拉松｜一头猪结下的世仇'
b.DESCRIPTION='又是肯塔基，这次去最东边的山里。两家人隔着一条河，因为一头猪，结了几十年的仇。从超市门口起跑，过一座嘎吱响的吊桥，终点站着拿长枪的白胡子。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-williamson-cn-flat.jpg'
b.OFFICIAL={'031', '073', '093', '096'}
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'101': '摄影 / Arsenan、Siqi', '103': '摄影 / Arsenan、Siqi', '117': '摄影 / Arsenan、Siqi'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('HM-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

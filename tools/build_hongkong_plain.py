"""Build the plain-white (素白版) Hong Kong (RunCN 26, 2025) article with the Delaware layout.

Text, photo order and captions: tools/data/hongkong-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_hongkong_poster_map.py
The previous edition stays at hong-kong-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/hong-kong-marathon-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/hongkong/full-20270127/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/hongkong-plain-20270127/' # runner runs from moonlight into the sun in the black and gold shirt
b.TEXT='tools/data/hongkong-plain.txt'
b.SIZES='tools/data/hongkong-plain-sizes.json'
b.PREFIX='HK-';b.EDITION='hongkong-plain';b.DOC='zh64'
b.H1=20
b.TITLE='RunCN #第14站｜香港：嘉里街道马拉松｜一个早上钻六次隧道'
b.DESCRIPTION='香港本地的跑马大神都没听过这场比赛。早上五点起跑，在高架和隧道里钻进钻出六次，中间有个像美食市集一样的补给站，跑完回胶囊旅馆眯一会，直接去机场飞回美国。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-hk.jpg?v=20270220-province'
b.OFFICIAL={'060','061','064','067','069','076','084','090','091','096','097','098'}
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'008':'摄影 / 家里人','113':'摄影 / 家里人','117':'摄影 / 家里人','038':'摄影 / 跑友','051':'摄影 / 奥地利大姐'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('HK-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

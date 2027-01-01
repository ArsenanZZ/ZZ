"""Build the plain-white (素白版) Guilin, Guangxi (RunCN 25, 2025) article with the Delaware layout.

Text, photo order and captions: tools/data/guilin-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_guilin_poster_map.py
The previous edition stays at guilin-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/guilin-marathon-'
b.SERIES='RunCN'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/guilin/full-20270126/' # /assets photos are recompressed on publish
b.VERSION='20270126-plain'
b.ART=b.SHARED='/assets/guilin-plain-20270126/' # runner wears the red Arsenal shirt under a fast-climbing sun and passes the water spray
b.TEXT='tools/data/guilin-plain.txt'
b.SIZES='tools/data/guilin-plain-sizes.json'
b.PREFIX='GL-';b.EDITION='guilin-plain';b.DOC='zh63'
b.H1=20
b.TITLE='RunCN #第25站｜广西：桂林马拉松｜甲天下的山水太晒了'
b.DESCRIPTION='修了一个月的牙，临走前来桂林跑个马，爸妈和大娘都来加油。前一天摸黑爬山看日出，比赛那天晒得跑跑走走，最后和一位穿梅西球衣的山东老哥一起冲了线。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-guilin.jpg?v=20260628-runcn-distinct-v1'
b.OFFICIAL={'051','052','054','055','056','057','058','059','060','063','064','065','067','074','075','076','079','080','081','116','117'}
b.SIQI=set()
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'013':'摄影 / 现场摄影师','038':'摄影 / 我爸','069':'摄影 / 路边的大叔','088':'摄影 / 大娘','089':'摄影 / 我妈','090':'摄影 / 我妈'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('GL-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

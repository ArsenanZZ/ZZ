"""Build the plain-white (素白版) Atlanta, Georgia article with the Delaware layout.

Text, photo order and captions: tools/data/atlanta-plain.txt
Poster and map: draw_simple_posters.py, build_atlanta_poster_map.py
The previous edition stays at atlanta-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/atlanta-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/atlanta/full-20261230/' # /assets photos are recompressed on publish
b.VERSION='20261230-plain'
b.ART=b.SHARED='/assets/atlanta-plain-20261230/' # runner wears this race's jersey
b.TEXT='tools/data/atlanta-plain.txt'
b.SIZES='tools/data/atlanta-plain-sizes.json'
b.PREFIX='GA-';b.EDITION='atlanta-plain';b.DOC='zh7'
b.TITLE='Run50 #第7州｜佐治亚：亚特兰大马拉松｜从奥运五环底下跑过'
b.DESCRIPTION='第7个州，佐治亚。提议的Ethan没来，我和Siqi两天开了16个小时的车，去亚特兰大跑了一场。路上有《行尸走肉》的那座桥，有尖叫的大学校园，最后从奥运五环底下跑过。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-atlanta-cn-flat.jpg'
b.OFFICIAL=set('025 028 042 046 048 049'.split())
b.SIQI=set('003 054'.split())
b.STRANGER={'053'}
b.UNCREDITED=set('036 051'.split()) # Arsenan is in them; the photographer is not recorded
b.CREDITS={'014':'资料图','029':'志愿者','040':'志愿者','060':'Facebook'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('GA-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

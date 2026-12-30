"""Build the plain-white (素白版) St. Joseph, Missouri article with the Delaware layout.

Text, photo order and captions: tools/data/st-joseph-plain.txt
Poster and map: draw_simple_posters.py, build_st_joseph_poster_map.py
The previous edition stays at st-joseph-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/st-joseph-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/st-joseph/full-20261227/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/st-joseph-plain-20261227/' # runner wears this race's jersey
b.TEXT='tools/data/st-joseph-plain.txt'
b.SIZES='tools/data/st-joseph-plain-sizes.json'
b.PREFIX='MO-';b.EDITION='st-joseph-plain';b.DOC='zh12'
b.TITLE='Run50 #第10州｜密苏里：圣约瑟夫马拉松｜埃米纳姆老家的第一届'
b.DESCRIPTION='第10个州，密苏里。去埃米纳姆出生的圣约瑟夫，跑第一届圣约瑟夫马拉松。号码布丢了，耳机忘了，路也跑错了，最后还是跑完了。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-st-joseph-cn-flat.jpg'
b.OFFICIAL=set('107 109 110'.split())
b.SIQI=set('038 039 045 098 100 112 118 123 131'.split())
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'013':'同行朋友','029':'同行朋友','031':'同行朋友','067':'志愿者','113':'志愿者','087':'路边观众','088':'路边观众','135':'婚礼摄影师','138':'婚礼摄影师'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('MO-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build();b.reader()

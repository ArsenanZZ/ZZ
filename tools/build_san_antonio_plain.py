"""Build the plain-white (素白版) San Antonio article with the Delaware layout.

Text, photo order and captions: tools/data/san-antonio-plain.txt
Poster and map: draw_simple_posters.py, build_san_antonio_poster_map.py
The previous edition stays at san-antonio-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/san-antonio-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/san-antonio/full-20261226/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/san-antonio-plain-20261226/' # runner wears this race's jersey
b.TEXT='tools/data/san-antonio-plain.txt'
b.SIZES='tools/data/san-antonio-plain-sizes.json'
b.PREFIX='TX-';b.EDITION='san-antonio-plain';b.DOC='zh16'
b.TITLE='Run50 #第14州｜德克萨斯：圣安东尼奥摇滚马拉松｜一路大裙子舞'
b.DESCRIPTION='第14个州，德克萨斯。逛河畔步道，看光影秀，跟着墨西哥乐队和大裙子舞跑过公园和美军基地，最后带着奖牌去见毕加索。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-san-antonio-cn-flat.jpg'
b.OFFICIAL=set('123 149 203 204 219 222'.split())
b.SIQI=set('057 099 230 236 246'.split())
b.STRANGER=set()
b.UNCREDITED={'069','237'} # both of them are in it; photographer not recorded
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('TX-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build();b.reader()

"""Build the plain-white (素白版) Atlantic City article with the Delaware layout.

Text, photo order and captions: tools/data/atlantic-city-plain.txt
The previous edition stays at atlantic-city-marathon-2026-editorial-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/atlantic-city-marathon-2026-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'editorial.html',NAME+'editorial-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/atlantic-city/full-20261226/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/atlantic-city-plain-20261226/' # runner wears this race's shirt
b.TEXT='tools/data/atlantic-city-plain.txt'
b.SIZES='tools/data/atlantic-city-plain-sizes.json'
b.PREFIX='NJ-';b.EDITION='atlantic-city-plain';b.DOC='zh45'
b.TITLE='Run50 #第38州｜新泽西：大西洋城马拉松｜在大富翁棋盘上跑马'
b.DESCRIPTION='昨天刚跑完巴尔的摩，今天接着跑大西洋城。进赌场领号码布，等老酒店的电梯，沿着海边的木栈道跑过灯塔和一头大象，带回一只能打开的海龟。'
b.COVER='https://zhennanzhang.com/assets/run50-atlantic-city-2026/cover.jpg?v=20261025'
b.OFFICIAL={'016-8-1','016-8-3'}
b.SIQI={'018-2','018-9'}
b.STRANGER={'017-6'}
b.UNCREDITED=set()
b.CREDITS={'016-1':'摄影 / 路人','016-2':'摄影 / 路人'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES
 if not sizes.exists():
  found={}
  for f in sorted((b.ROOT/b.PHOTOS).glob('NJ-*.webp')):
   with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
  sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build();b.reader()

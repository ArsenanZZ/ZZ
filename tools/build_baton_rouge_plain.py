"""Build the plain-white (素白版) Baton Rouge, Louisiana (2025) article with the Delaware layout.

Text, photo order and captions: tools/data/baton-rouge-plain.txt
Poster and map: draw_simple_posters.py, build_baton_rouge_poster_map.py
The previous edition stays at louisiana-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/louisiana-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/baton-rouge/full-20270113/' # /assets photos are recompressed on publish
b.VERSION='20270113-plain'
b.ART=b.SHARED='/assets/baton-rouge-plain-20270113/' # runner: the grey sweatshirt comes off for the navy Arsenal shirt and blue arm sleeves
b.TEXT='tools/data/baton-rouge-plain.txt'
b.SIZES='tools/data/baton-rouge-plain-sizes.json'
b.PREFIX='LA-';b.EDITION='baton-rouge-plain';b.DOC='zh29'
b.H1=20
b.TITLE='Run50 #第23州｜路易斯安那：巴吞鲁日马拉松｜沼泽边上减肥喝啤酒'
b.DESCRIPTION='第23个州，路易斯安那。爸妈来住了一阵，我妈天天喂，体重到了最高点，只好去南边的沼泽州跑一场。二十英里，一罐啤酒，奶昔和奶牛都来加油。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-louisiana-cn-flat.jpg'
b.OFFICIAL={'077', '055'}
b.SIQI={'019', '092'}
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('LA-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

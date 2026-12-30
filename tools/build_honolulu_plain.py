"""Build the plain-white (素白版) Honolulu, Hawaii article with the Delaware layout.

Text, photo order and captions: tools/data/honolulu-plain.txt
Poster and map: draw_simple_posters.py, build_honolulu_poster_map.py
The previous edition stays at honolulu-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/honolulu-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/honolulu/full-20261230/' # /assets photos are recompressed on publish
b.VERSION='20261230-plain'
b.ART=b.SHARED='/assets/honolulu-plain-20261230/' # runner wears this race's jersey
b.TEXT='tools/data/honolulu-plain.txt'
b.SIZES='tools/data/honolulu-plain-sizes.json'
b.PREFIX='HI-';b.EDITION='honolulu-plain';b.DOC='zh6'
b.TITLE='Run50 #第6州｜夏威夷：火奴鲁鲁马拉松｜这场比赛不关门'
b.DESCRIPTION='第6个州，夏威夷。第50届火奴鲁鲁马拉松，先放烟花，也不关门。我和Siqi出海没看见鲸鱼，看见了彩虹，她的第一个全马走了不到11个小时。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-honolulu-cn-flat.jpg'
b.OFFICIAL=set('140 141 166 167 202 203'.split())
b.SIQI=set('099 117 123 179 193 223'.split())
b.STRANGER=set()
b.UNCREDITED=set()
b.CREDITS={'048':'同船的人','108':'Facebook'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('HI-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

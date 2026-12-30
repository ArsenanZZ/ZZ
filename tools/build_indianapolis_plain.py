"""Build the plain-white (素白版) Indianapolis, Indiana article with the Delaware layout.

Text, photo order and captions: tools/data/indianapolis-plain.txt
Poster and map: draw_simple_posters.py, build_indianapolis_poster_map.py
The previous edition stays at indianapolis-monumental-marathon-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat/indianapolis-monumental-marathon-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/indianapolis/full-20261230/' # /assets photos are recompressed on publish
b.VERSION='20261230-plain'
b.ART=b.SHARED='/assets/indianapolis-plain-20261230/' # runner wears this race's jersey
b.TEXT='tools/data/indianapolis-plain.txt'
b.SIZES='tools/data/indianapolis-plain-sizes.json'
b.PREFIX='IN-';b.EDITION='indianapolis-plain';b.DOC='zh5'
b.TITLE='Run50 #第5州｜印第安纳：纪念碑马拉松｜在赛车城里跑2走1'
b.DESCRIPTION='第5个州，印第安纳。凌晨三点多一个人开车去跑“牦牛”马，跟丢了430的兔子，跑2走1，4小时55分完赛，当天开回家。前一年和Siqi第一次出去玩也是来这里，跑了七月圣诞节半马，是我俩一起跑的第一个马拉松。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-index-indianapolis-cn-flat.jpg'
b.OFFICIAL=set('044 045 113'.split())
b.SIQI=set('122 123'.split())
b.STRANGER=set()
b.UNCREDITED=set('204'.split()) # photographer not recorded
b.CREDITS={'001':'资料图','200':'摄影 / DC Timing','202':'摄影 / 朋友'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('IN-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

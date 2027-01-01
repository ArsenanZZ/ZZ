"""Build the plain-white (素白版) Louisville, Kentucky (2023) article with the Delaware layout.

Text, photo order and captions: tools/data/derby23-plain.txt
Poster and map: draw_simple_posters.py, build_derby23_poster_map.py
The previous edition stays at kentucky-derby-marathon-2023-modern-rail-classic.html.
"""
import json
from PIL import Image
import build_delaware_plain as b

NAME='run50/wechat-new/kentucky-derby-marathon-2023-'
b.PAGE,b.CLASSIC,b.STORY=NAME+'modern-rail.html',NAME+'modern-rail-classic.html',NAME+'story.html'
b.PHOTOS='run50/wechat-new/media/derby23/full-20270120/' # /assets photos are recompressed on publish
b.VERSION='20270120-plain'
b.ART=b.SHARED='/assets/derby23-plain-20270120/' # runner wears the Arsenal shirt in navy and sky blue with a red zigzag, white visor with a pink brim, clear glasses then orange ones, grey shoes with lime soles
b.TEXT='tools/data/derby23-plain.txt'
b.SIZES='tools/data/derby23-plain-sizes.json'
b.PREFIX='KE-';b.EDITION='derby23-plain';b.DOC='zh8'
b.H1=20
b.TITLE='Run50 #第1州番外｜肯塔基：2023德比马拉松｜赛马城里一路碰熟人'
b.DESCRIPTION='在自己家门口跑德比马拉松。一头扎进一百五十年的赛马场，过河去印第安纳转一圈，十六、十九、二十四英里，怎么又是马尼。'
b.COVER='https://zhennanzhang.com/assets/cover-medal-zh-kentucky-derby-marathon-2023.jpg'
b.OFFICIAL={'097', '088', '041', '093', '052', '030', '051', '089', '006', '032', '031', '090', '098', '102', '091'}
b.SIQI={'022', '099'}
b.STRANGER=set()
b.UNCREDITED={'084'} # he is in it and it is not a selfie; photographer not recorded
b.CREDITS={}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('KE-*.webp')):
  with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build();b.reader()

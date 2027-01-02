"""Build the plain-white (素白版) Changsha (RunCN 9, 2017) article with the Delaware layout.

Text, photo order and captions: tools/data/changsha-plain.txt
Medal and map: draw_runcn_medals.py, build_runcn_medal_maps.py; poster: draw_simple_posters.py, build_changsha_poster_map.py
Split from the combined 第7-9站 page; it has no earlier edition of its own. DOC is set when its journal reader copy is added.
"""
import json,re
from PIL import Image
import build_delaware_plain as b

b.SERIES='RunCN'
b.PAGE='run50/wechat/changsha-marathon-editorial.html'
b.PHOTOS='run50/wechat-new/media/changsha/full-20270106/' # /assets photos are recompressed on publish
b.VERSION='20270220-province'
b.ART=b.SHARED='/assets/changsha-plain-20270130/'
b.TEXT='tools/data/changsha-plain.txt'
b.SIZES='tools/data/changsha-plain-sizes.json'
b.PREFIX='CSH-';b.EDITION='changsha-plain';b.DOC='zh234';b.SPLIT_PHOTO='025'
b.H1=20
b.TITLE='RunCN #第5省｜湖南：长沙马拉松｜橘子洲头断了腰包'
b.DESCRIPTION='第一次去长沙跑马拉松，赶上大风大雨。松哥骑着小电动来接我，橘子洲头断了腰包，手表上还是又破了四。'
b.COVER='https://zhennanzhang.com/assets/changsha-plain-20270130/cover.jpg?v=20270220-province'
b.OFFICIAL={'031','102','104', '059', '058', '060', '057', '074', '030', '056', '040'}
b.SIQI=set()
b.STRANGER=set()
b.CREDITS={'101': '摄影 / 黛吾颜', '103': '摄影 / 黛吾颜', '116': '截图 / Arsenan', '117': '证书 / 赛事官方', '008': '摄影 / Arsenan、松哥', '045': '摄影 / Arsenan、松哥', '081': '摄影 / Arsenan、朋友', '079': '截图 / Arsenan', '072': '证书 / 赛事官方', '070': '摄影 / 米小亚', '071': '摄影 / 风从草原走过', '024': '摄影 / 黛吾颜', '025': '摄影 / 三宅一生', '026': '摄影 / 风从草原走过', '027': '摄影 / 米小亚', '053': '摄影 / 米小亚', '028': '摄影 / 黛吾颜', '029': '摄影 / 雒猛'} # user 2027-01-01: everything else is Arsenan; with friends = Arsenan、朋友; race photos = official; names in watermarks stay
b.UNCREDITED=set()

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES;found={}
 for f in sorted((b.ROOT/b.PHOTOS).glob('CSH-*.webp')):
  with Image.open(f) as im:found[f.stem[4:]]=[*im.size,f.stat().st_size]
 if found:sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.group_credits(found or json.loads(sizes.read_text('utf8')))
 b.build()
 page=b.ROOT/b.PAGE;t=page.read_text('utf8')
 t,n=re.subn(r'<a href="[^"]*"[^>]*>(?:旧版（摄影杂志版）|唠嗑版)</a>','',t);assert n==2
 page.write_text(t,'utf8',newline='\n')
 if b.DOC:b.reader()

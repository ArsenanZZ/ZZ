"""Build the plain-white (素白版) Oklahoma article (state 39, Williams Route 66 Marathon, Tulsa) with the Delaware layout.

Text, photo order and captions: tools/data/tulsa-plain.txt
Poster and map: draw_simple_posters.py, draw_tulsa_medal.py, build_tulsa_poster_map.py
A new article: no earlier edition. DOC is set when its journal reader copy is added.
Photo ids: v video stills, s Sony, l Insta360 Luna, i iPhone, f FinisherPix (official).
"""
import json,re
from PIL import Image
import build_delaware_plain as b

b.PAGE='run50/wechat/tulsa-route-66-marathon-2026-editorial.html'
b.PHOTOS='run50/wechat-new/media/tulsa/full-20261231/' # /assets photos are recompressed on publish
b.ART=b.SHARED='/assets/tulsa-plain-20261231/' # runner wears this race's jacket and jersey
b.TEXT='tools/data/tulsa-plain.txt'
b.SIZES='tools/data/tulsa-plain-sizes.json'
b.PREFIX='OK-';b.EDITION='tulsa-plain';b.DOC=None
b.TITLE='Run50 #第39州｜俄克拉荷马：66号公路马拉松｜赶上一百岁生日'
b.DESCRIPTION='第39个州，俄克拉荷马。66号公路一百岁，我和Siqi开车去塔尔萨，看二十三米高的金色钻井工，在彩纸里起跑，最后和一位光脚的小朋友一起冲过终点。'
b.COVER='https://zhennanzhang.com/assets/tulsa-plain-20261231/cover.jpg'
b.OFFICIAL={'r074','r089','r104','r108','r113'}
b.SIQI={'s396','r027','l087','r094','r118','r024','r040'}
b.STRANGER={'r079'}
b.UNCREDITED=set()
b.CREDITS={'r024_r025':'Arsenan、Siqi','r039_r040':'Arsenan、Siqi'}

if __name__=='__main__':
 sizes=b.ROOT/b.SIZES
 if not sizes.exists():
  found={}
  for f in sorted((b.ROOT/b.PHOTOS).glob('OK-*.webp')):
   with Image.open(f) as im:found[f.stem[3:]]=[*im.size,f.stat().st_size]
  sizes.write_text(json.dumps(found,separators=(',',':')),'utf8',newline='\n')
 b.build()
 page=b.ROOT/b.PAGE;t=page.read_text('utf8')
 t,n=re.subn(r'<a href="[^"]*"[^>]*>(?:旧版（摄影杂志版）|唠嗑版)</a>','',t);assert n==2
 page.write_text(t,'utf8',newline='\n')
 if b.DOC:b.reader()

"""Build static directory entries, language alternates and the URL index from journal data."""
import re,json,html,unicodedata,sys
from pathlib import Path
from urllib.parse import urlsplit
from xml.sax.saxutils import escape
origin='https://zhennanzhang.com'
def compact(d):return json.dumps(d,ensure_ascii=False,separators=(',',':'))
def slug(s):
 s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower().replace("'","")
 return re.sub('[^a-z0-9]+','-',s).strip('-')
def build(root):
 js=root/'journal/js'
 raw=(js/'data.js').read_text('utf8')
 data=json.loads(raw.split('const data=',1)[1].split(',images=',1)[0])
 pics=json.loads(raw.split(',images=',1)[1].split(',contents=',1)[0])
 voice=json.loads((js/'voice-data.js').read_text('utf8').split('const ZZVoices=',1)[1].strip().rstrip(';'))
 arts=data['arts']
 names=[re.sub('-(modern-rail|editorial|d-rail)$','',Path(urlsplit(a['cn']).path).stem) for a in arts]
 names[57]='beijing-phoenix-ridge'
 names[72]='mexico-city-marathon'
 assert len(set(names))==len(names)
 paths={};pages={};alias={}
 def put(key,path,title,desc='',cover=None,index=True):
  assert key not in paths and path not in pages,(key,path)
  assert path=='/' or re.fullmatch('/(?:[a-z0-9][a-z0-9-]*/)+',path),path
  paths[key]=path
  pages[path]={'key':key,'title':title,'desc':desc,'cover':cover,'index':index}
 sections=[
 ('home','','Arsenan ZZ | Running, travel and life','阿森男 · 跑步与生活'),
 ('stories','stories','Running stories','跑记'),
 ('run50','run50','Run50 · U.S. marathons','Run50 美国跑记'),
 ('runcn','runcn','RunCN · Running in China','RunCN 中国跑记'),
 ('runworld','runworld','RunWorld · Races around the world','RunWorld 世界跑记'),
 ('life','life','Life and travel','生活与旅行'),
 ('watch','videos','Videos','视频'),
 ('vertical','videos/vertical','Vertical videos','竖屏视频'),
 ('voice','voiceovers','Voiceovers','口播'),
 ('voice/legacy','voiceovers/archive','Earlier voiceovers','早期口播'),
 ('map','maps','Race maps','跑步地图'),
 ('map/us','maps/us','United States running map','美国跑步地图'),
 ('map/cn','maps/china','China running map','中国跑步地图'),
 ('map/world','maps/world','World running map','世界跑步地图'),
 ('map/pair','maps/compare','United States and China maps','中美跑步地图'),
 ('others','others','Others','其他'),
 ('reading','readership','Readership','阅读统计')]
 oldParents=[39,42,41,40,None,30,30,39,32,63,33,64,31,29,29,28,34,72,26,26,26,26,26,26,26,26,26,73,35,62,37,38,39,40,41,42,43,44,45,15,16,14,13,12,11,10,7,6,5,4,3,2,0,36,35,17,18,19,20,21,23,24,26,65,66,67,68,69,27,29,30,32,33,34,25,1,8,22,31,28,9,62,63,64,47,47,47,46,46,46,46,46,46,48,49,50,52,51,58,53]
 altLabels=['original','original','original','original','yearbook','magazine','colors','editorial','magazine','magazine','magazine','magazine','magazine','magazine','colors','rail','magazine','magazine','badge','stamp','timeline','modern','colors','original','titles','versions','classic','magazine','magazine','magazine','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','magazine','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','classic','split','split','split','split','split','split','split','split','split','classic','classic','classic','classic','classic','split','classic']
 for lang in ['en','zh']:
  cn=lang=='zh'
  base='/zh/' if cn else '/'
  def add(k,s,*args,**kwargs):put(lang+'/'+k,base+(s+'/' if s else ''),*args,**kwargs)
  alias[lang+'/map/world/original']=lang+'/map/world'
  for k,s,en,zh in sections:
   add(k,s,zh if cn else en)
  for r,f in [('watch','videos/'),('vertical','videos/vertical/')]:
   for k,en,zh in [('run','Running','跑步'),('life','Life','生活')]:
    add(r+'/'+k,f+('running' if k=='run' else k),(zh+('竖屏视频' if r=='vertical' else '视频')) if cn else en+(' shorts' if r=='vertical' else ' videos'))
  for i,a in enumerate(arts):
   k=str(i);s=a['series'].lower()+'/'+names[i];title=a['t'][int(cn)]
   add('story/'+k,s,title,a['desc'] if cn else a['deck'],i)
   add('reading/'+k,'readership/'+names[i],('阅读记录 · ' if cn else 'Readership · ')+title,cover=i,index=False)
   if cn:add('story/'+k+'/'+str(i+74),s+'/casual',data['cnEditions'][i+74]['title'],cover=i,index=False)
  if cn:
   for j,i in enumerate(oldParents):
    if i is None:continue
    a=arts[i];split=next((s for s in data.get('splits',[]) if s['doc']==j+148),None)
    if split: # an article of its own, split from a combined story
     add('story/'+str(i)+'/'+str(j+148),a['series'].lower()+'/'+split['slug'],split['title'],split['desc'],split['cover']);continue
    add('story/'+str(i)+'/'+str(j+148),a['series'].lower()+'/'+names[i]+'/editions/'+altLabels[j],data['cnEditions'][148+j]['title'],cover=i,index=False)
  for i,d in enumerate(data['geo']['dots']):
   city=slug(d['city'][0])
   for z in (['world','us'] if d['area']==0 else ['world','cn'] if d['area']==1 else ['world']):
    path='maps/'+('china' if z=='cn' else z)+'/'+city
    add('map/'+z+'/'+str(i),path,d['city'][int(cn)]+(' · 跑步地图' if cn else ' · Race map'),index=z!='world' or d['area']==2)
  for lib in ('current','legacy'):
   for key,(i,tag,name) in voice[lib].items():
    ref=names[i] if i!=None else 'kentucky-derby-marathon-2022'
    if i==17:ref+='-part-'+('1' if '-d-run' in key else '2')
    edition=key.split('--')[-1] if '--' in key else 'et' if key.endswith('-et') else 'original'
    folder='voiceovers/'+('archive/' if lib=='legacy' else '')+ref
    primary=edition=='cr7'
    add('voice/'+('legacy/' if lib=='legacy' else '')+key,folder+('' if primary else '/'+edition),name+' · '+tag,cover=i,index=cn and lib=='current' and primary)
  for j,key in enumerate(voice['home']):alias[lang+'/script/'+str(j)]=lang+'/voice/'+key
  for j,targets in voice['links'].items():alias[lang+'/voice/race-'+j]=lang+'/voice/'+targets[0]
 for old,real in alias.items():paths[old]=paths[real]
 (js/'paths.js').write_text('window.ZZPaths='+compact(paths)+';\nwindow.ZZParents='+compact(oldParents)+';\n','utf8')
 scripts='updates/bilibili updates/latest js/data js/paths js/core js/routing js/pages js/translate js/originals js/maps js/mapview js/voice-data js/voices js/stats js/pacific js/atlas js/progress js/news js/edition js/reader js/channels js/geo-reads js/reading js/nav'.split()
 import hashlib
 def asset(rel):
  f=root/'journal'/rel
  return '/journal/'+rel+'?v='+hashlib.sha256(f.read_bytes()).hexdigest()[:10]
 css=asset('style.css')
 includes=''.join('<script defer src="'+asset(f+'.js')+'"></script>' for f in scripts)
 ico=re.search(r'<link rel="icon" [^>]*>',(root/'tools/journal/icon.txt').read_text('utf8'))[0]
 urls=[]
 for path,rec in pages.items():
  key=rec['key'];lang,route=key.split('/',1);cn=lang=='zh'
  title=rec['title']+('' if route=='home' else ' | Arsenan ZZ')
  image=rec['cover'] if isinstance(rec['cover'],str) else pics[str(rec['cover'] if rec['cover']!=None else 18)]
  image=origin+image if image.startswith('/') else image
  desc=rec['desc'] or ('阿森男的跑步故事、旅行照片、赛事视频和中文口播。' if cn else 'Race reports, travel photos, videos and voiceovers by Zhennan Zhang.')
  url=origin+path
  en=paths.get('en/'+route);zh=paths.get('zh/'+route)
  alternates=''.join(f'<link rel="alternate" hreflang="{code}" href="{origin+p}">' for code,p in [('en',en),('zh-CN',zh),('x-default',en)] if p)
  robot='' if rec['index'] else '<meta name="robots" content="noindex,follow">'
  if rec['index']:urls.append('<url><loc>'+escape(url)+'</loc></url>')
  staticNav=' · '.join('<a href="'+paths[lang+'/'+k]+'">'+html.escape(z if cn else e)+'</a>' for k,s,e,z in sections if k in ('home','stories','map','watch','voice','others'))
  oldlink=''
  if route.startswith('story/'):
   n=int(route.split('/')[1]);a=arts[n]
   target=('/'+data['cnEditions'][int(route.split('/')[-1])]['path'].lstrip('/')) if cn else a['en'] or a['cn']
   oldlink='<p><a href="'+html.escape(target)+'">'+('阅读原文' if cn else 'Original story')+'</a></p>'
  head=f'''<!doctype html><html lang="{'zh-CN' if cn else 'en'}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">{alternates}{robot}
<meta property="og:title" content="{html.escape(title)}"><meta property="og:url" content="{url}">
<meta property="og:type" content="{'article' if route.startswith('story/') else 'website'}"><meta property="og:image" content="{html.escape(image)}"><meta property="og:description" content="{html.escape(desc)}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#15191f">{ico}
<link rel="stylesheet" href="{css}"></head><body>
<header></header><div id="panel" hidden></div><main><noscript><article class="reader"><nav>{staticNav}</nav><h1>{html.escape(rec['title'])}</h1><p>{html.escape(desc)}</p>{oldlink}</article></noscript></main><footer></footer>
<dialog id="player"></dialog>{includes}</body></html>'''
  out=root/path.strip('/')/'index.html'
  out.parent.mkdir(exist_ok=True,parents=True)
  out.write_text(head,'utf8')
 # The retired world-atlas bookmarks open the current map in the same language.
 for lang in ('en','zh'):
  target=paths[lang+'/map/world']
  out=root/target.strip('/')/'original'/'index.html'
  out.parent.mkdir(exist_ok=True,parents=True)
  label='世界跑步地图' if lang=='zh' else 'World running map'
  out.write_text(f'<!doctype html><html lang="{lang}"><meta charset="utf-8"><meta name="robots" content="noindex,follow"><link rel="canonical" href="{origin}{target}"><meta http-equiv="refresh" content="0;url={target}"><title>{label}</title><a href="{target}">{label}</a></html>','utf8')
 # Give newer journal-only stories a real page at their legacy comment-thread path.
 for i,a in enumerate(arts):
  if a['en']:continue
  target=paths['en/story/'+str(i)]
  alias_file=root/'run50/wechat-en'/(names[i]+'.html')
  if not alias_file.exists() or 'data-journal-comment-alias' in alias_file.read_text('utf8'):
   url=html.escape(origin+target,quote=True)
   alias_file.write_text(f'<!doctype html><html lang="en" data-journal-comment-alias><meta charset="utf-8"><link rel="canonical" href="{url}"><meta http-equiv="refresh" content="0;url={url}"><title>{html.escape(a["t"][0])}</title><a href="{url}">Read the story</a></html>','utf8')
 (root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(urls)+'\n</urlset>','utf8')
 (root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+origin+'/sitemap.xml\n','utf8')
 print(len(pages),'static routes',len(urls),'sitemap entries')
 return pages,paths
if __name__=='__main__':build(Path(__file__).resolve().parents[2])


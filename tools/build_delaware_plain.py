"""Build the plain-white (素白版) Delaware article and its journal reader copies.

Text, photo order and captions: tools/data/delaware-plain.txt
  @id caption   photo        # heading      %meta line
  @intro runner, @date, @lead centred opening lines, @hero gif
  [[k|words]]   bold; r/g/b/o add a colour, a trailing _ underlines (r_|...)
The previous edition is delaware-marathon-modern-rail-classic.html.
"""
import gzip,html,io,json,re
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
PAGE='run50/wechat-new/delaware-marathon-modern-rail.html'
CLASSIC='run50/wechat-new/delaware-marathon-modern-rail-classic.html'
STORY='run50/wechat-new/delaware-marathon-story.html'
PHOTOS='run50/wechat-new/media/delaware/full-20260920/'
ART='/assets/delaware-plain-20261225/'
SHARED=ART # runner and chapter pictures
TEXT='tools/data/delaware-plain.txt'
SIZES='tools/data/delaware-plain-sizes.json'
PREFIX='DE-'
SERIES='Run50' # or RunCN
HERO_CREDIT='摄影 / Arsenan、Siqi、官方摄影'
EDITION='delaware-plain'
DOC='zh37' # journal reader copy
VERSION='20261225-plain'
TITLE='Run50 #第30州｜特拉华：威尔明顿马拉松｜美国第一州，跑进芦苇荡'
DESCRIPTION='从肯塔基出发，和 Siqi 去威尔明顿。会晃的铁桥、湿地栈道和赛后的小笼包，迟到两个月的第30州，82张照片记下这趟周末。'
COVER='https://zhennanzhang.com/run50/wechat-new/media/delaware/delaware-cover-20261128.png'
OFFICIAL={'029-1','029-2','034-1','050-1-1','050-1','050-2','050-3-1','050-3','050-4','051-1','051'}
SIQI={'054','055','056-1','056'}
STRANGER=set() # taken by another runner
UNCREDITED=set() # photographer unknown: caption only
H1=22 # title size; long titles go down a little so that a phone shows two lines
CREDITS={} # key to any other credit line
# light, dark
TONES={'k':('#111111','#ffffff'),'r':('#b53635','#ff9992'),'g':('#237953','#85c9a6'),'b':('#306eaa','#91bce8'),'o':('#946300','#f1cf78')}
INK,HEAD,MUTED=('#2b2b2b','#c8c8c8'),('#111112','#e6e6e6'),('#8c8c8c','#8f8f8f')
FONT="-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif"
PART_LIMIT=5_500_000 # image bytes per copy part; base64 keeps this under 8 MB
SMALL=f'font-size:12px;line-height:1.9;color:{MUTED[0]};'

MARK=r'\[\[([krgbo]_?)\|(.+?)\]\]'
def mark(m):
 tone,words=m[1],m[2]
 line='text-decoration:underline;text-underline-offset:5px;' if tone.endswith('_') else ''
 return f'<strong style="font-weight:700;color:{TONES[tone[0]][0]};{line}">{words}</strong>'

def image(src,alt,size,lazy=True):
 load=' loading="lazy" decoding="async"' if lazy else ''
 return f'<img src="{src}" alt="{html.escape(alt)}" width="{size[0]}" height="{size[1]}"{load} style="width:100%;height:auto;display:block;">'

def group_credits(keys):
 """Long pictures such as 010-011-012 take the credit their photos share."""
 for key in keys:
  if '-' not in key:continue
  def who(k):return CREDITS.get(k) or ('OFFICIAL' if k in OFFICIAL else 'SIQI' if k in SIQI else 'STRANGER' if k in STRANGER else 'UNCREDITED' if k in UNCREDITED else '')
  found={who(k) for k in key.split('-')};assert len(found)==1,(key,found) # one theme, one photographer
  name=found.pop()
  if name in('OFFICIAL','SIQI','STRANGER','UNCREDITED'):globals()[name].add(key)
  elif name:CREDITS[key]=name

def dims(path):
 with Image.open(ROOT/path) as im:return im.size,(ROOT/path).stat().st_size

def build():
 # Sizes are recorded so that a sparse checkout can rebuild without all photos.
 sizefile=ROOT/SIZES
 sizes=json.loads(sizefile.read_text('utf8'))
 for key in sizes: # 009_010: photos of older articles joined into one long picture
  if '_' in key:
   ks=key.split('_');who=['Siqi' if k in SIQI else 'Arsenan' for k in ks]
   for group in(OFFICIAL,STRANGER,UNCREDITED,CREDITS):
    if ks[0] in group:
     assert all(k in group for k in ks),key
     CREDITS[key]=CREDITS[ks[0]] if group is CREDITS else None
     if group is not CREDITS:group.add(key);del CREDITS[key]
     break
   else:
    assert not any(k in g for g in(OFFICIAL,STRANGER,UNCREDITED,CREDITS) for k in ks),key
    CREDITS[key]='摄影 / '+(who[0] if len(set(who))==1 else '，'.join(f'{a}：{b}' for a,b in zip('上下' if len(ks)==2 else '上中下',who)))
 blocks=[];parts=[];chapter='开篇';weight=0;chapters=0
 def start(name):
  nonlocal weight
  parts.append(name);weight=0
 def add(tag,style,body,bytes_=0):
  nonlocal weight
  if weight and weight+bytes_>PART_LIMIT:start(chapter)
  weight+=bytes_
  blocks.append(f'<{tag} data-part="{len(parts)-1}" style="{style}">{body}</{tag}>')
 def figure(src,alt,caption,size,bytes_,lazy=True):
  add('p','margin:44px 0;line-height:0;',image(src,alt,size,lazy),bytes_)
  add('p','margin:-34px 0 44px;padding:0 24px;text-align:left;'+SMALL,caption)
 start(chapter)
 for line in (ROOT/TEXT).read_text('utf8').strip().splitlines():
  if line=='@intro':
   # Not class="brand-intro": the publish step swaps those for the older line robot.
   size,n=dims(SHARED[1:]+'runner.gif')
   add('p','margin:28px 0 0;line-height:0;text-align:center;',f'<picture><source media="(prefers-reduced-motion: reduce)" srcset="{SHARED}runner-still.png"><img src="{SHARED}runner.gif" alt="{SERIES}" width="{size[0]}" height="{size[1]}" style="width:104px;height:auto;display:inline-block;"></picture>',n)
  elif line.startswith('@date '):add('p','margin:14px 0 0;padding:0 24px;text-align:center;'+SMALL,line[6:])
  elif line.startswith('@lead '):add('p',f'margin:30px 0 0;padding:0 24px;text-align:center;font-size:16px;line-height:2;color:{INK[0]};',re.sub(MARK,mark,line[6:]))
  elif line.startswith('@hero '):
   size,n=dims(ART[1:]+'hero.gif');caption=line[6:]
   add('p','margin:44px 0;line-height:0;',f'<picture><source media="(prefers-reduced-motion: reduce)" srcset="{ART}hero-still.jpg">'+image(ART+'hero.gif',caption,size,False)+'</picture>',n)
   add('p','margin:-34px 0 44px;padding:0 24px;text-align:left;'+SMALL,caption) # photographers are named under each photo and at the end
  elif line.startswith('@map '):
   size,n=dims(ART[1:]+'poster-map.jpg')
   cap,_,who=line[5:].partition('|') # Travel: a photo instead of the map, with its own credit
   figure(ART+'poster-map.jpg',cap,cap+' · '+(who or '海报与制图 / Arsenan × AI'),size,n,False)
  elif line.startswith('@@'): # a photo of another article: @@/path.webp|caption and credit
   src,cap=line[2:].split('|');size,n=dims(src[1:]);figure(src,cap.split(' · ')[0],cap,size,n)
  elif line[0]=='@':
   key,caption=line[1:].split(' ',1);w,h,n=sizes[key]
   credit=CREDITS[key] if key in CREDITS else '官方摄影' if key in OFFICIAL else '摄影 / Siqi' if key in SIQI else '摄影 / 现场跑友' if key in STRANGER else '摄影 / Arsenan'
   figure(f'/{PHOTOS}{PREFIX}{key}.webp',caption,caption if key in UNCREDITED else f'{caption} · {credit}',(w,h),n)
  elif line[0]=='#':
   chapters+=1;number='一二三四五'[chapters-1];chapter=number+'、'+line[2:];start(chapter)
   size,n=dims(f'{SHARED[1:]}chapter-{chapters}.png')
   add('p','margin:88px 24px 0;line-height:0;',image(f'{SHARED}chapter-{chapters}.png',str(chapters),size),n)
   add('h2',f'margin:18px 0 36px;padding:0 24px;font-size:20px;line-height:1.4;font-weight:600;color:{HEAD[0]};',line[2:])
  elif line[0]=='%':add('p','margin:44px 0 48px;padding:0 24px;text-align:left;'+SMALL,line[1:])
  else:add('p',f'margin:0 0 28px;padding:0 24px;font-size:16px;line-height:2;color:{INK[0]};',re.sub(r'\{\{([^|]+)\|(.+?)\}\}',r'<a href="\1" style="color:inherit;text-underline-offset:5px;">\2</a>',re.sub(MARK,mark,line)))
 assert '[[' not in ''.join(blocks)
 options=''.join(f'<option value="{i}">{name}{f"（{parts[:i+1].count(name)}/{parts.count(name)}）" if parts.count(name)>1 else ""}</option>' for i,name in enumerate(parts))
 dark=''.join(f'html[data-theme="dark"] #a [style*="color:{light}"]{{color:{night}!important}}' for light,night in [INK,HEAD,MUTED,*TONES.values()])
 link='style="color:inherit"'
 nav=f'''<nav class="copy-tools"><a href="/CN/#{SERIES.lower()}-series" {link}>{SERIES} 目录</a><a href="/{CLASSIC}" {link}>旧版（摄影杂志版）</a><a href="/{STORY}" data-story-edition {link}>唠嗑版</a><button aria-pressed="true" class="theme-choice" data-theme-choice="light" type="button">白底</button><button aria-pressed="false" class="theme-choice" data-theme-choice="dark" type="button">黑底</button><select id="copy-scope" aria-label="选择全文或分段复制"><option value="all">全文复制</option>{options}</select><select id="copy-images" aria-label="图片复制方式"><option value="embedded">带图片复制</option><option value="links">图片链接（备用）</option></select><button id="copy-wechat" type="button">一键复制到公众号</button><span aria-live="polite" id="copy-status" role="status"></span></nav>'''
 page=f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{TITLE}</title><meta property="og:title" content="{TITLE}"><meta name="description" content="{DESCRIPTION}"><meta property="og:image" content="{COVER}"><style>
:root{{color-scheme:light}}html[data-theme="dark"]{{color-scheme:dark}}
body{{margin:0;background:#fff;font-family:{FONT}}}html[data-theme="dark"] body{{background:#191919}}
main{{max-width:677px;margin:0 auto;padding-bottom:40px}}h1{{font-size:{H1}px;line-height:1.5;font-weight:600;padding:32px 24px 0;margin:0;color:#111}}html[data-theme="dark"] h1{{color:#e6e6e6}}
{dark}
.copy-tools{{display:flex;flex-wrap:wrap;gap:10px;padding:10px 14px;font-size:12px}}.copy-tools button,.copy-tools select{{padding:9px 12px;border:1px solid #888;border-radius:4px;background:transparent;color:inherit;font:inherit;cursor:pointer}}.copy-tools option{{color:#111;background:#fff}}.copy-tools [aria-pressed="true"]{{box-shadow:inset 0 -2px #4f83d8}}.copy-tools #copy-wechat{{background:#2d6649;color:#fff;border-color:#2d6649}}.copy-tools button:disabled{{opacity:.6}}
</style></head><body>{nav}<main data-edition="{EDITION}"><h1>{TITLE}</h1><div id="a"><section style="font-family:{FONT};padding:1px 0;">
'''+'\n'.join(blocks)+f'''
</section></div></main><script defer src="/assets/delaware-plain-copy.js?v={VERSION}"></script></body></html>'''
 (ROOT/PAGE).write_text(page,'utf8',newline='\n')
 print(page.count('<img '),'images',page.count('<strong'),'highlights',parts)

BRIDGE=r'''<script>
document.addEventListener('click',e=>{
 const a=e.target.closest('a[href]');
 if(!a||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey||e.button>0)return;
 const raw=a.getAttribute('href');
 if(raw.startsWith('#')){e.preventDefault();document.getElementById(raw.slice(1))?.scrollIntoView();return}
 const u=new URL(a.href);
 if(u.origin==='https://zhennanzhang.com' && /^\/(?:$|CN\/?$|run50\/(?:wechat(?:-new)?\/|running-map\.html))/.test(u.pathname)){
  e.preventDefault();parent.postMessage({kind:'zz-cn-link',url:u.href},'*')
 }
},true);
document.addEventListener('keydown',e=>{if(e.key==='Escape')parent.postMessage({kind:'zz-cn-esc'},'*')});
</script>'''
def pack(doc,name):
 out=io.BytesIO()
 with gzip.GzipFile(fileobj=out,mode='wb',mtime=0) as f:f.write(doc.encode('utf8'))
 (ROOT/f'journal/reader/{name}.bin').write_bytes(out.getvalue())
def reader():
 """Journal reader copies run in a sandbox: absolute base, link bridge, inline script."""
 page=(ROOT/PAGE).read_text('utf8')
 script=(ROOT/'assets/delaware-plain-copy.js').read_text('utf8')
 page=re.sub(r'<script defer src="/assets/delaware-plain-copy\.js[^>]*></script>',lambda m:'<script>'+script+'</script>',page)
 pack(page.replace('<head>',f'<head><base href="https://zhennanzhang.com/{PAGE}" target="_blank">'+BRIDGE,1),DOC)
if __name__=='__main__':H1=21;build();reader()

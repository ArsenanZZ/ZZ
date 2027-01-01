"""Go through every Run50 article the site opens first and list what still misses the plain-white standard.

Usage: audit_run50.py     Prints one line per article; counts are for the body only.
"""
import re,glob
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[1]
def pages():
    for d in sorted(glob.glob(str(R/'zh/run50/*/index.html'))):
        m=re.search(r'/run50/wechat(?:-new)?/[a-z0-9-]+\.html',open(d,encoding='utf8').read())
        if m:yield Path(d).parent.name,R/m.group(0)[1:]
    yield 'mississippi-gulf-coast-marathon-2026',R/'run50/wechat/mississippi-gulf-coast-marathon-2026-editorial.html';yield 'tulsa-route-66-marathon-2026',R/'run50/wechat/tulsa-route-66-marathon-2026-editorial.html'
def check(name,f):
    h=open(f,encoding='utf8').read();t=re.search(r'<title>(.*?)</title>',h).group(1);num=int((re.search(r'第(\d+)州',t) or [0,0])[1]);a=re.search(r'/assets/([a-z-]+-plain-\d+)/runner\.gif',h)
    if not a:return num,name,t,'旧版',[]
    d=R/'assets'/a[1];bad=[];i=h.index(a[0]);body=re.sub(r'<(script|style).*?</\1>','',h[i:],flags=re.S);body=body[:body.index('撰文')+200] if '撰文' in body else body
    g=Image.open(d/'runner.gif');p=Image.open(d/'poster-map.jpg').size
    if g.n_frames<60:bad.append(f'小人只有{g.n_frames}帧')
    if p[0]!=1600 or not 1905<p[1]<1920:bad.append(f'海报{p}')
    for w in('撰文','设计','图片'):
        if w not in body:bad.append('缺署名'+w)
    for w in('哈哈','对着镜头','破次元','文青','之州'):
        if w in body:bad.append('有“'+w+'”')
    txt=re.sub(r'<figcaption.*?</figcaption>','',body,flags=re.S);ps=[re.sub(r'<[^>]+>','',x).strip() for x in re.findall(r'<p[^>]*>(.*?)</p>',txt,re.S)];ps=[x for x in ps if x and not re.search(r'摄影 ?/|制图 ?/|地图 ?/|撰文|设计 ?/|图片 ?/',x)]
    n=sum(len(re.findall(r'[\u4e00-\u9fff]',x)) for x in ps);im=len(re.findall(r'<img ',body));run=best=0
    where=''
    for tok in re.findall(r'<img [^>]*>|<(?:p|h2|h3|section|div|span|strong)[^>]*>[^<]+',re.sub(r'<figcaption.*?</figcaption>','',body,flags=re.S)):
        if tok.startswith('<img'):
            run+=not re.search('runner|chapter|hero|poster-map',tok)
            if run>best:best=run;where=(re.search(r'src="[^"]*/([^"/]+)"',tok) or [0,'?'])[1]
        elif re.search(r'[\u4e00-\u9fff]{2}',re.sub(r'^<[^>]+>','',tok)) and not re.search(r'摄影|制图|地图 ?/',tok):run=0
    long=[s for x in ps for s in re.split('[。？！]',x) if len(s)>60]
    return num,name,t,'素白版',bad+[f'{n}字',f'{im}图',f'最多连{best}张'+(f'(到{where})' if best>3 else ''),f'长句{len(long)}']
if __name__=='__main__':
    for r in sorted(check(*p) for p in pages()):print(r[0],r[3],r[1],' / '.join(r[4]),'|',r[2][:60])

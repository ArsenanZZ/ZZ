"""Register a new plain-white (素白版) Run50 article: classic copy, reader copy, catalogue, routes, story links.

Usage: register_plain.py <page slug without -modern-rail> <build module> [editorial|modern-rail] [wechat-new]   e.g. miami-marathon build_miami_plain
Old pages are taken from HEAD. Running it twice changes nothing more. Build the article afterwards.
"""
import importlib,json,re,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
head=lambda p:subprocess.run(['git','show','HEAD:'+p],capture_output=True,cwd=ROOT,check=True).stdout
def main(slug,mod,kind='modern-rail',folder='wechat'):
    m=importlib.import_module(mod).b;title,desc,ver,doc=m.TITLE,m.DESCRIPTION,m.VERSION,m.DOC;idx=int(doc[2:])
    page=f'run50/{folder}/{slug}-{kind}.html';classic=ROOT/page.replace('.html','-classic.html')
    if classic.exists():print('already registered');return
    D=ROOT/'journal/js/data.js';b=D.read_bytes().decode('utf8')
    i=b.index(f'"cn":"https://zhennanzhang.com/{page}');k=b.rindex('{"t":[',0,i);e=b.index('{"t":[',i) if '{"t":[' in b[i:] else len(b);o=b[k:e]
    old=re.search(r'"zhTitle":"([^"]*)"',o)[1];n=o.replace(old,title);n=re.sub(rf'({re.escape(page)})\?v=[\w-]+',rf'\1?v={ver}',n);n=re.sub(r'"desc":"[^"]*"',lambda _:f'"desc":{json.dumps(desc,ensure_ascii=False)}',n,count=1);b=b[:k]+n+b[e:]
    P=ROOT/'journal/js/paths.js';p=P.read_bytes().decode('utf8');last=max((tuple(map(int,x)) for x in re.findall(r'"zh/story/(\d+)/(\d+)"',p)),key=lambda q:q[1]);PA=eval(re.search(r'oldParents=(\[.*?\])',(ROOT/'tools/journal/routes.py').read_text('utf8'))[1]);num=148+len(PA) # split articles took numbers of their own, and only routes.py lists them
    assert not (ROOT/f'journal/reader/zh{num}.bin').exists(),num
    lp=re.search(rf'"zh/story/{last[0]}/{last[1]}":"[^"]*"',p)[0];route=re.search(rf'"zh/story/{idx}":"([^"]*)"',p)[1]
    label=next(l for l in('classic','magazine','magazine-2') if f'"{route}editions/{l}/"' not in p) # a story may already have a "classic" edition
    p=p.replace(lp,lp+f',"zh/story/{idx}/{num}":"{route}editions/{label}/"',1);p=re.sub(r'ZZParents=\[[\d,null]*\]','ZZParents='+json.dumps(PA+[idx],separators=(',',':')),p,count=1)
    R=ROOT/'tools/journal/routes.py';r=R.read_bytes().decode('utf8');r=re.sub(r'(oldParents=\[[^\]]*)\]',rf'\g<1>,{idx}]',r,count=1);r=re.sub(r'(altLabels=\[[^\]]*)\]',rf"\g<1>,'{label}']",r,count=1)
    a=re.search(r'"path":"/run50/wechat(?:-new)?/[\w-]+\.html","title":"[^"]*"\}(?=\],"(?:splits|readership)")',b);assert a,'classic list'
    b=b[:a.end()]+f',{{"path":"/{page.replace(".html","-classic.html")}","title":"{old}"}}'+b[a.end():];assert len(json.loads(b.split('const data=',1)[1].split(',images=',1)[0])['cnEditions'])==num+1
    b=re.sub(rf'("path":"/{re.escape(page)}","title":")[^"]*',lambda m:m[1]+title,b) # the edition list names the browser tab
    O=ROOT/'journal/js/originals.js';t=O.read_bytes().decode('utf8');q=re.search(r'\[([\d,]+)\](?=\.includes\(i\)\?\'素白版\')',t);ids=sorted({*map(int,q[1].split(',')),idx});t=t[:q.start()]+'['+','.join(map(str,ids))+']'+t[q.end():]
    C=ROOT/'CN/index.html';c=C.read_bytes().decode('utf8');i=c.index(page);e=c.index('</a>',i);s=c[i:e].replace(old,title);s=re.sub(r'\?v=[\w-]+',f'?v={ver}',s,count=1);s=re.sub(r'<p class="desc">.*?</p>',lambda _:f'<p class="desc">{desc}</p>',s,flags=re.S);c=c[:i]+s+c[e:]
    story=f'run50/{folder}/{slug}-story.html';h=head(story).decode('utf8');h=re.sub(rf'(<a href="/{re.escape(page)})\?v=[\w-]+"',r'\1"',h);link=f'<a href="/{page}" style="color:inherit">摄影杂志版</a>';assert h.count(link)==1,'story nav'
    h=h.replace(link,f'<a href="/{page}" style="color:inherit">素白版</a><a href="/{page.replace(".html","-classic.html")}" style="color:inherit">旧版（摄影杂志版）</a>')
    classic.write_bytes(head(page));(ROOT/f'journal/reader/zh{num}.bin').write_bytes(head(f'journal/reader/{doc}.bin'))
    for f,v in((D,b),(P,p),(R,r),(O,t),(C,c),(ROOT/story,h)):f.write_bytes(v.encode('utf8'))
    print('old',old);print('zh',num,'parents',len(json.loads(re.search(r'ZZParents=(\[.*?\])',p)[1])),'labels',len(eval(re.search(r'altLabels=(\[.*?\])',r)[1])),'old title left in catalogue',b.count(old))
if __name__=='__main__':main(*sys.argv[1:5])

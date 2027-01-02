"""Split one combined RunCN story into independent Chinese articles: catalogue, routes, home page, map dots, links on the old page.

The combined story keeps its own number, page, English edition and voiceovers. Each new article becomes an extra Chinese edition
(zh232...) with its own clean address, and takes the combined card's place in the Chinese lists. Run once for each article.
--more: other races of the combined story are still to be split, so its card stays next to the new one; run the last one without it.
Usage: register_split.py [--more] <combined story slug> <build module>:<clean slug>:<map dot>:<city>:<station> ...
"""
import gzip,importlib,io,json,re,subprocess,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]
CR=set() # files that use Windows line ends keep them
def rd(p):
    t=(R/p).read_bytes().decode('utf8')
    if '\r\n' in t:CR.add(p)
    return t.replace('\r\n','\n')
wr=lambda p,t:(R/p).write_bytes((t.replace('\n','\r\n') if p in CR else t).encode('utf8'))
def sub(t,a,b,n=1):assert t.count(a)==n,(a,t.count(a));return t.replace(a,b)
def main(old,*items,more=False):
    D='journal/js/data.js';t=rd(D);data=json.loads(t.split('const data=',1)[1].split(',images=',1)[0]);A=data['arts'];E=data['cnEditions']
    parent=next(i for i,a in enumerate(A) if f'/{old}-modern-rail.html' in a['cn']);S=[]
    for k,x in enumerate(items):
        mod,clean,dot,city,num=x.split(':');m=json.loads(subprocess.run([sys.executable,'-B','-X','utf8','-c',f'import sys,json;sys.path.insert(0,"tools");import {mod};b={mod}.b;print(json.dumps([b.PAGE,b.VERSION,b.TITLE,b.DESCRIPTION,b.ART,b.PHOTOS,b.PREFIX,b.SPLIT_PHOTO]))'],capture_output=True,cwd=R,check=True).stdout)
        S.append(dict(**({'more':True} if more else {}),parent=parent,doc=len(E)+k,slug=clean,city=city,number=f'RunCN · 第{num}站',title=m[2],desc=m[3],path='/'+m[0],v=m[1],photo='/'+m[5]+m[6]+m[7]+'.webp',cover=m[4]+'cover.jpg',dot=int(dot)))
    kept=[dict(s) for s in data.get('splits',[])]
    if not more:
        for s in kept:s['parent']==parent and s.pop('more',None) # the last race: the combined card goes
    a=t.index('],"splits":' if 'splits' in data else '],"readership"',t.index('"cnEditions":['));z=t.index(',"readership"',a);t=t[:a]+''.join(','+json.dumps(dict(path=s['path'],title=s['title']),ensure_ascii=False,separators=(',',':')) for s in S)+'],"splits":'+json.dumps(kept+S,ensure_ascii=False,separators=(',',':'))+t[z:];wr(D,t)
    json.loads(t.split('const data=',1)[1].split(',images=',1)[0])
    p='tools/journal/routes.py';r=rd(p);r=re.sub(r'(oldParents=\[[^\]]*)\]',lambda m:m[1]+f',{parent}'*len(S)+']',r,count=1);r=re.sub(r'(altLabels=\[[^\]]*)\]',lambda m:m[1]+",'split'"*len(S)+']',r,count=1)
    if "data.get('splits'" not in r:
        r=sub(r,"    a=arts[i]\n    add('story/'+str(i)+'/'+str(j+148),","    a=arts[i];split=next((s for s in data.get('splits',[]) if s['doc']==j+148),None)\n    if split: # an article of its own, split from a combined story\n     add('story/'+str(i)+'/'+str(j+148),a['series'].lower()+'/'+split['slug'],split['title'],split['desc'],split['cover']);continue\n    add('story/'+str(i)+'/'+str(j+148),")
        r=sub(r,"image=pics[str(rec['cover'] if rec['cover']!=None else 18)]","image=rec['cover'] if isinstance(rec['cover'],str) else pics[str(rec['cover'] if rec['cover']!=None else 18)]")
    wr(p,r)
    p='journal/js/pages.js';j=rd(p)
    if 'splitCard' not in j:
        j=sub(j,'function archive(){',"""// Combined stories that now have one Chinese article per race: the lists show those articles, the combined page stays at its address.
const splitsOf=i=>(data.splits||[]).filter(s=>s.parent===i)
function splitCard(s,small=false){
 const title=esc(s.title).replace(/^(.+?｜)/,'<span class="seriesStart">$1</span>'),to='story/'+s.parent+'/'+s.doc
 if(small)return link(to,title,'textlink')
 return link(to,heroimg(picMode==='medals'?s.cover:s.photo,s.city,picMode==='medals'?'medal':'')+`<div class="meta"><span>${esc(s.number)}</span></div><h3>${title}</h3><p class="zh-deck">${esc(s.desc)}</p>`,'tile')
}
const storyCardsFor=i=>cn&&splitsOf(i).length?splitsOf(i).slice().reverse().map(s=>splitCard(s)):[archiveCard(i)]
function archive(){""")
        j=sub(j," const ids=order.filter(i=>route==='stories'||A[i].series.toLowerCase()===route)"," const cards=order.filter(i=>route==='stories'||A[i].series.toLowerCase()===route).flatMap(storyCardsFor)\n const extra=k=>cn?[...new Set((data.splits||[]).map(s=>s.parent))].filter(i=>k==='stories'||A[i].series.toLowerCase()===k).reduce((n,i)=>n+splitsOf(i).length-1,0):0")
        j=sub(j,"([74,46,24,4][i]+","([74,46,24,4][i]+extra(k)+")
        j=sub(j,"${ids.slice(0,page).map(archiveCard).join('')}</div>${morebtn(ids.length)}","${cards.slice(0,page).join('')}</div>${morebtn(cards.length)}")
        wr(p,j)
        p='journal/js/mapview.js';v=rd(p);v=sub(v,"${d.ids.map((id,j)=>typeof id==='string'?","${d.ids.map((id,j)=>cn&&(data.splits||[]).some(s=>s.parent===id&&s.dot===idx)?splitCard(data.splits.find(s=>s.parent===id&&s.dot===idx)):typeof id==='string'?");wr(p,v)
        p='journal/js/news.js';v=rd(p);v=sub(v,"const known=new Set(A.map(a=>normalizePath(a.cn)))","const known=new Set([...A.map(a=>normalizePath(a.cn)),...(data.splits||[]).map(s=>normalizePath(ROOT+s.path))])");wr(p,v)
        p='journal/js/nav.js';v=rd(p);v=sub(v," for(const i of order){\n   const a=A[i]\n"," for(const i of order){\n   const a=A[i]\n   if(cn&&splitsOf(i).length){for(const s of splitsOf(i))if(match([s.title,s.city,s.desc,a.series],q))results.push(splitCard(s,true));continue}\n");wr(p,v)
        p='journal/js/originals.js';v=rd(p);v=sub(v," const alternate=n!==i\n"," const split=(data.splits||[]).some(s=>s.doc===n),alternate=n!==i\n");v=sub(v,"${link(alternate?'story/'+i:","${link(alternate&&!split?'story/'+i:");v=sub(v,"ico('back',16)+(alternate?(","ico('back',16)+(alternate&&!split?(");wr(p,v)
        p='journal/js/edition.js';v=rd(p);v=sub(v,"roll(order.filter(i=>i>45&&i<69&&!picked.has(i)),3)","roll(order.filter(i=>i>45&&i<69&&!picked.has(i)&&!(cn&&splitsOf(i).length)),3)");wr(p,v)
    # Chinese home page
    p='CN/index.html';c=rd(p);i=c.index(f'<a class="story-card" href="https://zhennanzhang.com/run50/wechat/{old}-modern-rail.html');e=c.index('</a>',i)+4;ind='\n          '
    def card(s):
        q=c[i:e];q=re.sub(r'href="[^"]*"',f'href="https://zhennanzhang.com{s["path"]}?v={s["v"]}"',q,count=1);q=re.sub(r'<img [^>]*>',f'<img src="{s["cover"]}?v={s["v"]}" data-photo="{s["photo"]}" alt="{s["title"]}封面">',q,count=1)
        q=re.sub(r'(<span class="story-number">)[^<]*',lambda m:m[1]+s['number'],q);q=re.sub(r'<h3>.*?</h3>',lambda m:f'<h3>{s["title"]}</h3>',q,flags=re.S);return re.sub(r'<p class="desc">.*?</p>',lambda m:f'<p class="desc">{s["desc"]}</p>',q,flags=re.S)
    c=c[:i]+ind.join([card(s) for s in S]+([c[i:e]] if more else []))+c[e:]
    n=int(re.search(r'<p>(\d+) 篇 · 按站点与年份整理</p>',c)[1]);c=sub(c,f'<p>{n} 篇 · 按站点与年份整理</p>',f'<p>{n+len(S)-(0 if more else 1)} 篇 · 按站点与年份整理</p>')
    c=sub(c,"      function storyHref(slug) {\n","      function storyHref(slug) {\n"+''.join(f"        if (slug === '{s['slug']}') return isEnglishMap() ? storyHref('{old}') : new URL('{s['path']}?v={s['v']}', location.href).href;\n" for s in S))
    for s in S:
        m=re.search(rf"\['{s['city']}', '(cn_\w+)', [\d.]+, [\d.]+, storyHref\('{old}'\)\]",c)
        if not m:print('no dot on the home page map, add it by hand:',s['city']);continue
        c=c.replace(m[0],m[0].replace(f"'{old}'",f"'{s['slug']}'"));c=c.replace(f"        {m[1]}: storyHref('{old}'),",f"        {m[1]}: storyHref('{s['slug']}'),")
        c=re.sub(rf"({m[1]}: \[[^\]]*)'{old}'",rf"\1'{s['slug']}'",c)
    wr(p,c)
    # the combined page points to the new ones, in the page and in its reader copy
    page=f'run50/wechat/{old}-modern-rail.html';h=subprocess.run(['git','show','HEAD:'+page],capture_output=True,cwd=R,check=True).stdout.decode('utf8');z=gzip.decompress((R/f'journal/reader/zh{parent}.bin').read_bytes()).decode('utf8')
    note='<p class="byline">'+('单独成篇的：' if more else '这篇已经拆成'+str(len(S))+'篇：')+'、'.join(f'<a href="{s["path"]}">{s["city"]}</a>' for s in S)+'</p>';k='<p class="byline">文字 / Arsenan</p>'
    add='、'.join(f'<a href="{s["path"]}">{s["city"]}</a>' for s in S)
    def noted(x): # a race split later joins the line that is already there
        a=x.find('<p class="byline">单独成篇的：')
        if a<0:return sub(x,k,k+note)
        b=x.index('</p>',a);return x[:b]+'、'+add+x[b:]
    (R/page).parent.mkdir(exist_ok=True,parents=True);wr(page,noted(h));o=io.BytesIO()
    with gzip.GzipFile(fileobj=o,mode='wb',mtime=0) as g:g.write(noted(z).encode('utf8'))
    (R/f'journal/reader/zh{parent}.bin').write_bytes(o.getvalue());print([(s['doc'],s['slug'],s['title']) for s in S])
if __name__=='__main__':main(*[x for x in sys.argv[1:] if x!='--more'],more='--more' in sys.argv)

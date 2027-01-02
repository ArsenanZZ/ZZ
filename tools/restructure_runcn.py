"""Catalogue side of the RunCN renumbering (user 2027-01-02): data.js, routes, CN home page, interactive China map, old pages not rewritten yet.
Run once from commit 6304042f after renumber_runcn.py. Article addresses stay as they are, Travel races only move to another list."""
import gzip,hashlib,importlib,io,json,re,subprocess,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'tools'))
V='20270219-renumber'
rd=lambda p:(R/p).read_bytes().decode('utf8');wr=lambda p,t:((R/p).parent.mkdir(parents=True,exist_ok=True),(R/p).write_bytes(t.encode('utf8')))
def sub(t,a,b,n=1):
    assert t.count(a)==n,(a[:90],t.count(a));return t.replace(a,b)
def meta(k):
    return json.loads(subprocess.run([sys.executable,'-B','-X','utf8','-c',f'import sys,json;sys.path.insert(0,"tools");import build_{k}_plain as m;b=m.b;print(json.dumps([b.PAGE,b.VERSION,b.TITLE,b.DESCRIPTION,b.ART,b.PHOTOS,b.PREFIX,getattr(b,"SPLIT_PHOTO","")]))'],capture_output=True,cwd=R,check=True).stdout)
# index in data.arts: (builder or new title, number, province-level key)
OLD={53:('RunCN #第10站｜贵州：贵阳马拉松｜夜郎漫行，此心光明',10),55:('RunCN #第8站｜湖北#2：武汉马拉松｜独家记忆',8),56:('RunCN #第11站｜辽宁：大连越野50公里｜越过山丘',11),58:('RunCN #第3站｜黑龙江#3：哈尔滨马拉松｜那年，我在东北老家跑哈马',3),
 61:('RunCN #第12站｜浙江：宁波东钱湖马拉松｜东钱湖边的聚会',12),54:('Travel｜海南：海口马拉松｜诗和远方与星沉大海',None),57:('Travel｜北京：凤凰岭夜跑｜毕业图话，迟到了两年',None),59:('Travel｜浙江：西湖半马｜偶遇跑者施一公',None),60:('Travel｜上海：上海中心垂直马拉松｜3398级台阶',None),
 46:('RunCN 旧文合集｜钢铁战车的故事',0),47:('RunCN 旧文合集｜鲜衣怒马，烈焰红花：三座城的朝圣之旅',0)}
NEW={48:('xiamen',6),49:('wuxi',7),50:('wuhan18',8),51:('xian',None),52:('lanzhou',9),62:('xiangyang',8),63:('guilin',13),64:('hongkong',14),65:('liupanshui',10),66:('chuxiong',15),67:('lhasa',16),68:('xining',17),69:('harbin26',3)}
SPL={'guangan-marathon':('guangan',4),'yichang-marathon':('yichang',None),'changsha-marathon':('changsha',5),'yuanan-marathon':('yuanan',None),'wuhan-half-marathon-2017':('wuhan2017',None),'hefei-half-marathon-2017':('hefei',None),'changzhi-marathon-2017':('changzhi',1),'ordos-marathon-2017':('ordos',2),'harbin-marathon-2017':('harbin17',3)}
HALF_DOTS=('远安','合肥','宜昌','西安','海口','北京','杭州','上海');GONE=('cn_anhui','cn_shaanxi','cn_hainan','cn_beijing','cn_shanghai')
name=lambda u:re.sub(r'-(?:modern-rail|editorial|d-rail)\.html$','',u.split('?')[0].split('/')[-1])
def main():
    b=rd('journal/js/data.js');i=b.index('const data=')+11;e=b.index(',images=');d=json.loads(b[i:e]);A=d['arts'];E=d['cnEditions'];M={k:meta(v[0]) for k,v in {**NEW,**SPL}.items()};cards={}
    station=lambda n:f'RunCN · 第{n}站' if n else 'Travel' if n is None else 'RunCN'
    oldnum={}
    for k,(t,n) in {**OLD,**{k:(M[k][2],v[1]) for k,v in NEW.items()}}.items():
        a=A[k];oldnum[k]=re.search(r'第([\d-]+)站',a['zhTitle'])[1];was=a['zhTitle'];a['zhTitle']=a['t'][1]=t;a['zhNumber']=station(n)
        if n is None:a['travel']=True
        elif n:a['n']=str(n) if isinstance(a['n'],str) else n
        a['zhCover']=re.sub(r'(\?v=.*)?$',f'?v={V}',a['zhCover'],count=1);a['cn']=re.sub(r'\?v=[^&"]*',f'?v={V}',a['cn'])
        for ed in (E[k],E[k+74]):
            if ed['title']==was:ed['title']=t
            else:ed['title']=re.sub(r'^(#?)RunCN ?#?第[\d-]+站｜',(f'RunCN #第{n}站｜' if n else 'Travel｜' if n is None else 'RunCN 旧文合集｜'),ed['title'])
        cards[name(a['cn'])]=(t,station(n),a['cn'],a['zhCover'],None,a['desc'])
    for s in d['splits']:
        k,n=SPL[s['slug']];m=M[s['slug']];s.update(title=m[2],number=station(n),v=V);E[s['doc']]['title']=m[2];s['cover']=s['cover'].split('?')[0]
        if n is None:s['travel']=True
        cards[name(s['path'])]=(m[2],station(n),'https://zhennanzhang.com'+s['path']+'?v='+V,s['cover']+'?v='+V,s['photo'],s['desc'])
    # Harbin 2018: an article of its own, listed right after Guiyang 2018
    m=meta('harbin18');doc=len(E);h=dict(more=True,parent=58,after=53,doc=doc,slug='harbin-marathon-2018',city='哈尔滨',number=station(3),title=m[2],desc=m[3],path='/'+m[0],v=V,photo='/'+m[5]+m[6]+m[7]+'.webp',cover=m[4]+'cover.jpg',dot=50)
    d['splits'].append(h);E.append(dict(path=h['path'],title=h['title']))
    for x in d['geo']['dots']:
        if x['area']==1 and x['city'][1] in HALF_DOTS:x['half']=True
    wr('journal/js/data.js',b[:i]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+b[e:])
    p='tools/build_harbin18_plain.py';t=rd(p);t=re.sub(r"b\.DOC=None",f"b.DOC='zh{doc}'",t);wr(p,t)
    p='tools/journal/routes.py';r=rd(p);r=re.sub(r'(oldParents=\[[^\]]*)\]',r'\1,58]',r,count=1);r=re.sub(r'(altLabels=\[[^\]]*)\]',r"\1,'split']",r,count=1);wr(p,r)
    # voiceover titles
    p='journal/js/voice-data.js';t=rd(p);num={k:v[1] for k,v in {**OLD,**NEW}.items()}
    def vt(q):
        n=num.get(int(q[1]))
        return q[0] if n==0 or int(q[1]) not in num else q[0][:q.start(2)-q.start()]+(f'RunCN #第{n}站' if n else 'Travel')
    t=re.sub(r'\[(\d+),"[^"]*","(?=#?RunCN)((?:RunCN #|#RunCN )(?:第\d+站|\d+(?=｜)))',vt,t);wr(p,t)
    # Chinese home page
    p='CN/index.html';c=rd(p);crlf='\r\n' in c;c=c.replace('\r\n','\n')
    z0=c.index('<section class="story-section run-cn-zone" id="runcn-series">');z1=c.index('<section class="story-section run-world-zone"');z=c[z0:z1]
    C=re.findall(r'          <a class="story-card".*?</a>\n',z,re.S);assert len(C)==31,len(C);run=[];trav=[]
    def fill(q,t,num,href,cover,photo,desc):
        q=re.sub(r'href="[^"]*"',lambda _:f'href="{href}"',q,count=1);q=re.sub(r'(<img [^>]*?src=")[^"]*"',lambda m:m[1]+cover.replace('https://zhennanzhang.com','')+'"',q,count=1);q=re.sub(r' alt="[^"]*"',lambda _:f' alt="{t}封面"',q,count=1)
        if photo:q=re.sub(r' data-photo="[^"]*"',lambda _:f' data-photo="{photo}"',q,count=1)
        q=re.sub(r'(<span class="story-number">)[^<]*',lambda m:m[1]+num,q);q=re.sub(r'<h3>.*?</h3>',lambda _:f'<h3>{t}</h3>',q,flags=re.S)
        return re.sub(r'<p class="desc">.*?</p>',lambda _:f'<p class="desc">{desc}</p>',q,flags=re.S) if photo else q
    for q in C:
        k=name(re.search(r'href="([^"]*)"',q)[1]);t,num_,href,cover,photo,desc=cards[k];q=fill(q,t,num_,href,cover,photo,desc)
        if num_=='Travel':trav.append(q.replace('RunCN · 中国跑马故事','Travel · 半马与路上').replace('RUNCN','TRAVEL'))
        else:run.append(q)
        if k=='lanzhou-marathon':run.append(fill(next(x for x in C if 'data-photo' in x),h['title'],h['number'],'https://zhennanzhang.com'+h['path']+'?v='+V,h['cover']+'?v='+V,h['photo'],h['desc']))
    assert (len(run),len(trav))==(23,9),(len(run),len(trav))
    a=z.index(C[0]);y=z.index(C[-1])+len(C[-1]);head,tail=z[:a],z[y:]
    def sec(hd,cs,n):return re.sub(r'<p>\d+ 篇 · [^<]*</p>',f'<p>{n}</p>',hd)+''.join(cs)+tail
    th=head.replace('id="runcn-series"','id="travel-series"').replace('RunCN · 中国站点','Travel · 半马与路上').replace('中国马拉松系列','Travel').replace('RunCN 中国马拉松微信公众号故事','Travel 半马与路上的故事')
    c=c[:z0]+sec(head,run,'23 篇 · 全马和拉萨半马')+sec(th,trav,'9 篇 · 半马、夜跑和爬楼')+c[z1:]
    c=sub(c,"      function storyHref(slug) {\n",f"      function storyHref(slug) {{\n        if (slug === 'harbin-marathon-2018') return isEnglishMap() ? storyHref('harbin-marathon') : new URL('{h['path']}?v={V}', location.href).href;\n")
    c=chinamap(c);wr(p,c.replace('\n','\r\n') if crlf else c)
    # the interactive map of the journal
    src=gzip.decompress((R/'journal/reader/map-18622e9d7709.bin').read_bytes()).decode('utf8').replace('\r\n','\n');q=chinamap(src,True);g=pack(q);new='map-'+hashlib.sha256(g).hexdigest()[:12]+'.bin';(R/'journal/reader'/new).write_bytes(g)
    p='journal/js/maps.js';t=rd(p);wr(p,sub(t,'map-18622e9d7709.bin',new))
    # pages that are still in the old layout: only the station number changes
    for k,(t,n) in OLD.items():
        st=name(A[k]['cn']);o=oldnum[k]
        def fix(x):
            x=x.replace(E0[k],t)
            if n==0:return x
            num_=f'第{n}站' if n else ''
            x=re.sub(rf'(R[Uu][Nn]C[Nn]) · 第{o}站',lambda m:f'{m[1]} · {num_}' if n else 'TRAVEL' if m[1]=='RUNCN' else 'Travel',x);x=re.sub(rf'RunCN #第{o}站',f'RunCN #{num_}' if n else 'Travel',x)
            return re.sub(rf'RunCN 第{o}站历史地图，累计至',(f'RunCN {num_}历史地图，累计至' if n else '历史地图，到'),x)
        E0={k:was0[k]}
        for f in (f'run50/wechat/{st}-modern-rail.html',f'run50/wechat/{st}-story.html'.replace('story-story','story')):
            x=subprocess.run(['git','show','HEAD:'+f],cwd=R,capture_output=True);assert x.returncode==0,f;x=x.stdout.decode('utf8');y=fix(x);print(f,x!=y);wr(f,y)
        for j in (k,k+74):
            f=R/f'journal/reader/zh{j}.bin';x=gzip.decompress(f.read_bytes() if f.exists() else subprocess.run(['git','show',f'HEAD:journal/reader/zh{j}.bin'],cwd=R,capture_output=True,check=True).stdout).decode('utf8');f.write_bytes(pack(fix(x)))
def pack(x):
    o=io.BytesIO()
    with gzip.GzipFile(fileobj=o,mode='wb',mtime=0) as g:g.write(x.encode('utf8'))
    return o.getvalue()
def chinamap(t,journal=False):
    """Provinces and cities only run as a half leave the RunCN map."""
    a=t.index('CHINA_PROVINCES = {');e=t.index('CHINA_LABEL_OFFSETS',a);z=t[a:e]
    for g in GONE:z=re.sub(rf"[ \t]*{g}: (?:\['[^\]]*\]|'[^']*'|storyHref\('[^']*'\))(,?)",'',z)
    for c in HALF_DOTS:z=re.sub(rf"[ \t]*\['{c}', 'cn_\w+', [\d., ]+storyHref\('[^']*'\)\],?\n",'',z)
    for s in ('yichang-marathon','yuanan-marathon','west-lake-half-marathon'):z=re.sub(rf"[ \t]*'{s}',?(?=[\n ])(?!\))",'',z)
    z=z.replace("cn_zhejiang: storyHref('west-lake-half-marathon')","cn_zhejiang: storyHref('ningbo-dongqian-lake-marathon')")
    z=re.sub(r',(\s*)([\]}])',r'\1\2',z);z=re.sub(r'(\n\s*),',r'\1',z)
    t=t[:a]+z+t[e:]
    if journal:
        t=sub(t,"        CHINA_PROVINCES.cn_anhui = ['安徽','#e89838'];\n        CHINA_NAMES_EN.cn_anhui = 'Anhui';\n",'');i=t.index("        const opening = storyHref('steel-tank-story');");j=t.index('CHINA_LABEL_OFFSETS.cn_anhui = [0,18,10];',i)+len('CHINA_LABEL_OFFSETS.cn_anhui = [0,18,10];\n');t=t[:i]+t[j:]
    return t
was0={i:a['zhTitle'] for i,a in enumerate(json.loads(subprocess.run(['git','show','HEAD:journal/js/data.js'],cwd=R,capture_output=True,check=True).stdout.decode('utf8').split('const data=',1)[1].split(',images=',1)[0])['arts'])}
if __name__=='__main__':main()

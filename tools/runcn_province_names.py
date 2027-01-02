"""RunCN numbers read 第X省, like Run50's 第X州 (user 2027-01-02). Hong Kong is not a province: it keeps 第14站.
Run once after renumber_runcn.py and restructure_runcn.py. Also gives the chatty (唠嗑版) pages, which still had the oldest numbers, the new ones."""
import gzip,json,re,subprocess
from pathlib import Path
import restructure_runcn as r
R=r.R;lab=lambda n:f'第{n}站' if int(n)==14 else f'第{n}省'
CTX=re.compile(r'(R[Uu][Nn]C[Nn] ?[#·]? ?)第(\d+)站')
def prov(x):return CTX.sub(lambda m:m[1]+lab(m[2]),x)
def get(f):
    p=R/f;return p.read_bytes() if p.exists() else subprocess.run(['git','show','HEAD:'+f],cwd=R,capture_output=True,check=True).stdout
def renum(x,o,n):
    if n:return re.sub(rf'(R[Uu][Nn]C[Nn] ?[#·]? ?)第{o}站',lambda m:f'{m[1]}第{n}站',x)
    x=re.sub(rf'RunCN 第{o}站历史地图，累计至','历史地图，到',x);return re.sub(rf'(R[Uu][Nn]C[Nn]) ?[#·]? ?第{o}站',lambda m:'TRAVEL' if m[1]=='RUNCN' else 'Travel',x)
def main():
    for k in range(48,70):
        o=re.search(r'第(\d+)站',r.was0[k])[1];new=k in r.NEW;n=(r.NEW if new else r.OLD)[k][1]

        st=NAMES[k]
        fs=[f'run50/wechat/{st}-story.html',f'journal/reader/zh{k+74}.bin']+([] if new else [f'run50/wechat/{st}-modern-rail.html',f'journal/reader/zh{k}.bin'])
        for f in fs:
            b=get(f);z=f.endswith('.bin');x=(gzip.decompress(b) if z else b).decode('utf8');y=prov(renum(x,o,n) if new else x)
            if y!=x:(R/f).write_bytes(r.pack(y) if z else y.encode('utf8'))
            left=set(re.findall(r'R[Uu][Nn]C[Nn][^<"]{0,4}第\d+[站省]',y));print(k,f.split('/')[-1],left)
    b=r.rd('journal/js/data.js');i=b.index('const data=')+11;e=b.index(',images=');d=json.loads(b[i:e]);back={v:k for k,v in NAMES.items()}
    for j,ed in enumerate(d['cnEditions']): # the hidden older editions
        k=back.get(r.name(ed['path'].replace('-classic','')));
        if j<148 or '-classic' not in ed['path'] or k not in r.NEW:continue
        o=re.search(r'第(\d+)站',r.was0[k])[1];n=r.NEW[k][1];ed['title']=prov(renum(ed['title'],o,n))
        for f in (ed['path'].lstrip('/'),f'journal/reader/zh{j}.bin'):
            raw=get(f);z=f.endswith('.bin');x=(gzip.decompress(raw) if z else raw).decode('utf8');y=prov(renum(x,o,n))
            if y!=x:(R/f).write_bytes(r.pack(y) if z else y.encode('utf8'))
        print(j,ed['title'][:40])
    r.wr('journal/js/data.js',b[:i]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+b[e:])
    for f in ('journal/js/data.js','journal/js/voice-data.js','CN/index.html'):r.wr(f,prov(r.rd(f)))
    for k,v in r.NEW.items():FILES.add(v[0])
    for v in r.SPL.values():FILES.add(v[0])
    FILES.add('harbin18')
    for k in FILES:
        p=f'tools/build_{k}_plain.py';r.wr(p,prov(r.rd(p)).replace('20270219-renumber','20270220-province'))
        p=f'tools/data/{k}-plain.txt';t=prov(r.rd(p));r.wr(p,re.sub(r'^@lead 第(\d+)站，',lambda m:'@lead '+lab(m[1])+'，',t,flags=re.M))
    for f in ('journal/js/data.js','CN/index.html'):r.wr(f,r.rd(f).replace('20270219-renumber','20270220-province'))
FILES=set()
NAMES={i:r.name(a['cn']) for i,a in enumerate(__import__('json').loads(r.rd('journal/js/data.js').split('const data=',1)[1].split(',images=',1)[0])['arts'])}
if __name__=='__main__':main()

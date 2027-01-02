"""RunWorld counts countries, like Run50's states and RunCN's provinces (user 2027-01-02: "Runworld里第几国也加，中国和美国的都选第一次跑的城市").
By first finished full marathon: 1 China (Changzhi 2017-07) 2 Singapore (2018-05) 3 Thailand (2019-11) 4 United States (Louisville 2020-11) 5 Mexico (2025-08) 6 Italy (2025-12).
Always starts from commit BASE for the article files, so those can be run again; data.js, voice-data.js and CN/index.html are changed once."""
import gzip,json,re,subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
R=Path(__file__).resolve().parents[1];BASE='d13610e5';V='20270221-country';NEW={1:2,2:3,3:5,4:6}
TITLE={1:'RunWorld #第2国｜新加坡：日落马拉松｜',2:'RunWorld #第3国｜泰国：曼谷马拉松｜',3:'RunWorld #第5国｜墨西哥：墨西哥城马拉松｜',4:'RunWorld #第6国｜意大利：比萨马拉松｜'}
def fix(x):
    x=re.sub(r'RunWorld #第1站｜新加坡 Sundown (?:Marathon：|马拉松｜)',TITLE[1],x)
    x=re.sub(r'RunWorld #第2站｜曼谷马拉松[：｜]',TITLE[2],x)
    x=re.sub(r'RunWorld #第3站｜(?:墨西哥：)?墨西哥城马拉松｜',TITLE[3],x);x=x.replace('RunWorld #第4站｜意大利：比萨马拉松｜',TITLE[4])
    x=re.sub(r'(R[Uu][Nn]W[Oo][Rr][Ll][Dd] ?[#·] ?)第([1-4])站',lambda m:f'{m[1]}第{NEW[int(m[2])]}国',x)
    x=re.sub(r'(RunWorld · )0([1-4])\b',lambda m:f'{m[1]}第{NEW[int(m[2])]}国',x)
    x=re.sub(r'(RunWorld #)([1-4])(?=\D|$)',lambda m:m[1]+str(NEW[int(m[2])]),x)
    x=re.sub(r'(cover-medal-(?:en-)?(?:singapore-sundown-marathon|bangkok-marathon|mexico|pisa)\.jpg\?v=)[\w-]+',lambda m:m[1]+V,x) # the covers carry the new number
    return x.replace('这是我跑世界的第五站，墨西哥城马拉松。','这是我跑马的第五个国家，墨西哥。')
def old(f):return subprocess.run(['git','show',f'{BASE}:{f}'],cwd=R,capture_output=True,check=True).stdout
def pack(x):return gzip.compress(x.encode('utf8'),9,mtime=0)
def one(f):
    b=old(f);z=f.endswith('.bin');x=(gzip.decompress(b) if z else b).decode('utf8');y=fix(x)
    if y==x:return f,0
    p=R/f;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(pack(y) if z else y.encode('utf8'));return f,1
def main():
    L=subprocess.run(['git','grep','-lE','R(un|UN)W(orld|ORLD) ?(#|·) ?(第|0)?[1-4]',BASE,'--','run50','voiceovers',':!*.svg'],cwd=R,capture_output=True,text=True,encoding='utf8').stdout.split('\n')
    L=[l.split(':',1)[1] for l in L if l]
    raw=(R/'journal/js/data.js').read_bytes().decode('utf8');i=raw.index('const data=')+11;e=raw.index(',images=');d=json.loads(raw[i:e])
    L+=[f'journal/reader/zh{k}.bin' for k,x in enumerate(d['cnEditions']) if re.search('singapore|bangkok|mexico|pisa',x['path'])]+[f'journal/reader/en{k}.bin' for k in range(70,74)]
    with ThreadPoolExecutor(6) as ex:
        for f,n in ex.map(one,L):print('changed' if n else '   same',f)
    if V in raw:print('data already done');return
    d=json.loads(fix(json.dumps(d,ensure_ascii=False)))
    for k in range(70,74):
        a=d['arts'][k];a['cn']=re.sub(r'\?v=.*','?v='+V,a['cn']);a['n']=NEW[a['n']];a['zhCover']=re.sub(r'\?v=.*','?v='+V,a['zhCover']);a['medal']+='?v='+V
    # The first race city of China and of the United States also stands in the RunWorld list; the article keeps its own title.
    d['firsts']=[{'country':4,'art':0,'title':'RunWorld #第4国｜美国：路易斯维尔马拉松｜没驾照，打车去跑马'},{'country':1,'art':46,'doc':237,'title':'RunWorld #第1国｜中国：长治马拉松｜首个全马，越跑越黑'}]
    for k in ('singapore-sundown-marathon.html','bangkok-marathon.html','mexico-marathon.html','pisa-marathon.html'):d['posters'][k]=re.sub(r'(\?v=.*)?$','?v='+V,d['posters'][k],count=1)
    (R/'journal/js/data.js').write_bytes((raw[:i]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+raw[e:]).encode('utf8'))
    for f in ('journal/js/voice-data.js','CN/index.html'):
        x=(R/f).read_bytes().decode('utf8');y=fix(x)
        if f[0]=='C':
            y=re.sub(r'((?:singapore-sundown-marathon|bangkok-marathon|mexico-marathon|pisa-marathon)-modern-rail\.html\?v=|cover-medal-(?:singapore-sundown-marathon|bangkok-marathon|mexico|pisa)\.jpg\?v=)[\w-]+',lambda m:m[1]+V,y)
            y=y.replace('<p>4 篇 · 美国和中国之外的跑旅</p>','<p>6 个国家 · 中国和美国放第一次跑的城市</p>')
            nl='\r\n' if '\r\n' in y else '\n'
            def card(href,src,num,title,desc):return nl.join(['          <a class="story-card" href="%s">'%href,'            <img src="%s" alt="%s封面">'%(src,title),'            <div class="story-body">','              <span class="story-number">RunWorld · 第%d国</span>'%num,'              <div class="eyebrow">RUN50 DISPATCH · RUNWORLD</div>','              <h3>%s</h3>'%title,'              <div class="meta">RunWorld · 世界跑马故事</div>','              <p class="desc">%s</p>'%desc,'              <div class="open">Open Chinese Story →</div>','            </div>','          </a>',''])
            s=next(s for s in d['splits'] if s['doc']==237);a=d['arts'][0];at=y.index('id="runworld-series"');st=y.index('          <a class="story-card"',at)
            y=y[:st]+card('https://zhennanzhang.com'+s['path']+'?v='+s['v'],s['cover'],1,d['firsts'][1]['title'],s['desc'])+y[st:]
            mx=y.index('          <a class="story-card" href="https://zhennanzhang.com/run50/wechat/mexico',at)
            y=y[:mx]+card(a['cn'],a['zhCover'].replace('https://zhennanzhang.com',''),4,d['firsts'][0]['title'],a['desc'])+y[mx:]
        (R/f).write_bytes(y.encode('utf8'))
if __name__=='__main__':main()

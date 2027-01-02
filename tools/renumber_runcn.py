"""RunCN = finished full marathons and the Lhasa half, one number per province, repeats #2 #3 (user 2027-01-02). Halves and the rest go to Travel.
Changes titles, station lines, poster plates. Run once from commit 6304042f; catalogue and pages are done by restructure_runcn.py."""
import re
from pathlib import Path
R=Path(__file__).resolve().parents[1]
V='20270219-renumber'
# builder: (number, province part of the title)   None = Travel
FULL=dict(changzhi=(1,'山西'),ordos=(2,'内蒙古'),harbin17=(3,'黑龙江'),harbin18=(3,'黑龙江#2'),harbin26=(3,'黑龙江#4'),guangan=(4,'四川'),changsha=(5,'湖南'),xiamen=(6,'福建'),wuxi=(7,'江苏'),wuhan18=(8,'湖北'),xiangyang=(8,'湖北#3'),
 lanzhou=(9,'甘肃'),liupanshui=(10,'贵州#2'),guilin=(13,'广西'),hongkong=(14,'香港'),chuxiong=(15,'云南'),lhasa=(16,'西藏'),xining=(17,'青海'))
TRAVEL=('yuanan','wuhan2017','hefei','yichang','xian')
POSTER=dict(changzhi17=1,ordos17=2,harbin17=3,harbin18=3,harbin19=3,harbin26=3,guangan=4,changsha=5,xiamen=6,wuxi=7,wuhan18=8,wuhan19=8,xiangyang=8,lanzhou=9,guiyang=10,liupanshui=10,dalian=11,ningbo=12,guilin=13,hongkong=14,chuxiong=15,lhasa=16,xining=17,
 yuanan='半马|21K',wuhan17='半马|21K',hefei17='半马|21K',yichang='半马|21K',xian='半马|21K',hangzhou='半马|21K',shanghai='3398|级',beijing='夜|跑',haikou='TRAVEL')
PHOTO=dict(yuanan=('110','远安的油菜花，和半马海报'),wuhan2017=('175','跑下长江大桥，和半马海报'),hefei=('0128','合肥半马的起点，和半马海报'),yichang=('237','宜昌边上的清江，和半马海报'),xian=('0721','西安城墙上，和半马海报'))
CRED=dict(yuanan='Arsenan',wuhan2017='官方摄影',hefei='Arsenan',yichang='Arsenan',xian='大唐春天')
def rd(p):return (R/p).read_bytes().decode('utf8')
def wr(p,t):(R/p).write_bytes(t.encode('utf8'))
def main():
    for k in [*FULL,*TRAVEL]:
        p=f'tools/build_{k}_plain.py';t=rd(p);old=re.search(r"^b\.TITLE='(.*)'",t,re.M)[1];m=re.fullmatch(r'RunCN #第\d+站｜([^：]+)：(.+)',old);assert m,old
        new=f'RunCN #第{FULL[k][0]}站｜{FULL[k][1]}：{m[2]}' if k in FULL else f'Travel｜{m[1]}：{m[2]}'
        t=t.replace(f"b.TITLE='{old}'",f"b.TITLE='{new}'");t,n=re.subn(r"^b\.VERSION='[^']*'",f"b.VERSION='{V}'",t,flags=re.M);assert n==1
        t=re.sub(r"^(b\.COVER='[^'?]*)(?:\?v=[^']*)?'",lambda q:q[1]+f"?v={V}'",t,flags=re.M)
        q=f'tools/data/{k}-plain.txt';x=rd(q)
        if k in FULL:
            x,n=re.subn(r'^(@map .*RunCN )第\d+站',lambda a:f'{a[1]}第{FULL[k][0]}站',x,flags=re.M);assert n==1,k
            x=re.sub(r'^@lead 第\d+站，',f'@lead 第{FULL[k][0]}站，',x,flags=re.M)
        else:
            key,cap=PHOTO[k];x,n=re.subn(r'^@map .*$',f'@map {cap}|海报 / Arsenan × AI，'+(f'摄影 / {CRED[k]}' if CRED[k]!='官方摄影' else '官方摄影'),x,flags=re.M);assert n==1
            x,n=re.subn(rf'^@{key} .*\r?\n','',x,flags=re.M);assert n==1,k # the photo moves up under the poster
            x=re.sub(r'^@lead 第\d+站，','@lead ',x,flags=re.M);t=t.replace("b.SERIES='RunCN'","b.SERIES='Travel'") if "b.SERIES='RunCN'" in t else t.replace("SERIES='RunCN'","SERIES='Travel'")
        wr(p,t);wr(q,x);print(new)
    p='tools/draw_simple_posters.py';t=rd(p)
    for s,n in POSTER.items():
        i=re.search(rf"state=='{s}'",t[t.index("TITLE=("):] if False else t);assert i,s
        j=t.index("'RUNCN ",i.start());e=t.index("'",j+1);assert j-i.start()<9000,(s,j-i.start());t=t[:j]+(f"'RUNCN {n}'" if isinstance(n,int) else f"'{n}'")+t[e+1:]
    a="words(NO,EN,(1172,816,1554,956),PANELS[2][1],16)";assert t.count(a)==1
    t=t.replace(a,"""if '|' in NO: # Travel posters say what the race was instead of a station number
    u,v_=NO.split('|');split=1350 if len(u)<4 else 1416
    words(u,CN if ord(u[0])>255 else EN,(1180,820,split-12,952),PANELS[2][1],3 if ord(u[0])>255 else 16);words(v_,CN if ord(v_[0])>255 else EN,(split+12,820,1546,952),PANELS[2][1],3 if ord(v_[0])>255 else 16)
else:words(NO,EN,(1172,816,1554,956) if NO[-2]!=' ' else (1186,816,1540,956),PANELS[2][1],16)""");wr(p,t)
    p='tools/build_runcn_medal_maps.py';t=rd(p);a="done=[s for s in STATIONS if (s['station'] in FULL[key] if key in FULL else s['station']<=n)]";assert t.count(a)==1
    t=t.replace(a,"done=[s for s in STATIONS if s['station'] in (FULL.get(key) or [x for x in RAN if x<=n])]")
    t=t.replace("FULL={'harbin18'","RAN=(4,5,6,7,9,10,11,12,14,15,17,18,20,23,24,25,26,27,28,29,30,31) # old station ids that stay in RunCN\nFULL={'harbin18'");wr(p,t)
    p='tools/build_delaware_plain.py';t=rd(p)
    def s(a,b):
        nonlocal t;assert t.count(a)==1,a;t=t.replace(a,b)
    s("   figure(ART+'poster-map.jpg',line[5:],line[5:]+' · 海报与制图 / Arsenan × AI',size,n,False)","   cap,_,who=line[5:].partition('|') # Travel: a photo instead of the map, with its own credit\n   figure(ART+'poster-map.jpg',cap,cap+' · '+(who or '海报与制图 / Arsenan × AI'),size,n,False)")
    s("  elif line[0]=='@':\n","  elif line.startswith('@@'): # a photo of another article: @@/path.webp|caption and credit\n   src,cap=line[2:].split('|');size,n=dims(src[1:]);figure(src,cap.split(' · ')[0],cap,size,n)\n  elif line[0]=='@':\n")
    i=t.index("  else:add('p',f'margin:0 0 28px;");e=t.index('\n',i);l=t[i:e];assert l.endswith("re.sub(MARK,mark,line))");t=t[:i]+l[:-len("re.sub(MARK,mark,line))")]+"re.sub(r'\\{\\{([^|]+)\\|(.+?)\\}\\}',r'<a href=\"\\1\" style=\"color:inherit;text-underline-offset:5px;\">\\2</a>',re.sub(MARK,mark,line)))"+t[e:]
    wr(p,t)
main()

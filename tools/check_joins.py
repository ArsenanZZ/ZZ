"""Photos of one subject belong together in a long picture (handbook, section 4).
Usage: python tools/check_joins.py [name ...]   lists neighbours that are still single; look at each pair and join it or leave it."""
import re,sys
from pathlib import Path
D=Path(__file__).resolve().parent/'data'
names=sys.argv[1:] or sorted(p.name[:-10] for p in D.glob('*-plain.txt'))
for n in names:
    L=[l for l in (D/f'{n}-plain.txt').read_text('utf8').split('\n') if l]
    K=[re.match(r'@(\d[\w-]*) (.*)',l) for l in L]
    joined=sum(1 for m in K if m and re.search(r'_|\d-\d{3}',m[1]));total=sum(1 for m in K if m)
    pairs=[(a[1],b[1],a[2],b[2]) for a,b in zip(K,K[1:]) if a and b and not re.search(r'_|\d-\d{3}',a[1]+' '+b[1])]
    print(f'{n}: 图 {total}，长图 {joined} 组，还挨着的单张 {len(pairs)} 对'+('  <-- 太少' if joined<8 and total>40 else ''))
    if sys.argv[1:]:
        for p in pairs:print('  ',*p)

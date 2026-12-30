"""Generate class labels using the theorem's clipped flags, in shortlex order."""
from itertools import product
from pathlib import Path
import json

def flag(word,w,k):
    span={0}
    out=[]
    for age,x in enumerate(reversed(word)):
        if age>w-k+len(out): break
        if x in span: continue
        span |= {x^y for y in span}
        out.append([age,sorted(span) if len(out)+1<k else None])
        if len(out)==k: break
    return str(out)

rows=[]
for w,k,z in product(range(1,5),range(1,5),range(2)):
    classes={}
    ids=[]
    for n in range(w+1):
        for h in product(range(1-z,8),repeat=n):
            tag=flag(h,w,k) if k<=min(3,w) else 'constant'
            ids.append(classes.setdefault(tag,len(classes)))
    rows.append([w,k,z,len(classes),ids])
Path('certificate.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
print(len(rows),sum(len(r[4]) for r in rows))

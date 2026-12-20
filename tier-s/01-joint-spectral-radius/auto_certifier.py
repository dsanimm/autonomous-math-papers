"""Build and cross-check exact finite witnesses from the Rust allocation search."""
import csv,json
from math import comb,prod
from fractions import Fraction as F
from pathlib import Path
scores={}
for row in csv.DictReader(open('search.csv')):
    h,s,t,n,z,w=map(int,list(row.values())[:6])
    if h!=2 or s>3:continue
    a=list(map(int,row['gaps'].split()))
    if len(a)!=s or sum(a)+s!=t or prod(comb(k,h) for k in a)!=z:raise ValueError(row)
    scores[s,t]=z
def case(s,b):
    def weight(t):return scores[s,t]*b**(t-3*s)
    m=max(range(3*s,18),key=weight)
    scale=1/weight(m)
    e=F(1)
    t=17
    for j in range(18,97):
        if (weight(j)*scale)**t > e**j:e,t=weight(j)*scale,j
    q=(t-1)//s
    p=t//s
    left=b*F(q,q-2)
    right=b*F(p,p-2)
    if right**t>e or t>17 and left**t<=e:raise ValueError('support fails')
    def split(l):return [(l+i)//s-1 for i in range(s)]
    return dict(r=s,beta=str(b),normalizer=str(scale),short=m,short_gaps=split(m),
                T=t,power=str(e),long_gaps=split(t) if t>17 else None,
                left=str(left),right=str(right))
rows=[case(s,b) for s in range(1,4) for b in map(F,['0','3/5','2/3','4/5','1'])]
data=dict(h=2,N=17,rows=rows)
Path('certificate.json').write_bytes((json.dumps(data,indent=2)+'\n').encode())
print(len(rows),'exact cases generated')

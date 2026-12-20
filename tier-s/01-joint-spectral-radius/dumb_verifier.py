from fractions import Fraction as F
from pathlib import Path
from sys import argv
import json

def case(r,b):
    # Endpoint entry of powers of a three-state unit Jordan chain.
    a,c,d=F(1),F(0),F(0)
    gains=[]
    for k in range(46):
        gains.append(d)
        a,c,d=b*a,b*c+a,b*d+c
    # Exact convolution over all ordered gaps, charging one reset each.
    v=[F(1)]+[F(0)]*46
    for _ in range(r):
        v=[max((gains[k]*v[t-1-k] for k in range(t)),default=F(0)) for t in range(47)]
    m=max(range(3*r,18),key=v.__getitem__)
    scale=1/v[m]
    t,e=17,F(1)
    for j in range(18,47):
        if (scale*v[j])**t>e**j:
            t,e=j,scale*v[j]
    def gaps(l):
        z,u=divmod(l-r,r)
        g=[z]*(r-u)+[z+1]*u
        x=F(1)
        for k in g: x*=gains[k]
        if x!=v[l]: raise ValueError('witness')
        return g
    def ratio(l):
        q=(l-1)//r
        return b*q/(q-2)
    if ratio(t+1)**t>e or (t>17 and ratio(t)**t<=e):
        raise ValueError('support')
    return dict(r=r,beta=str(b),normalizer=str(scale),short=m,short_gaps=gaps(m),
                T=t,power=str(e),long_gaps=gaps(t) if t>17 else None,
                left=str(ratio(t)),right=str(ratio(t+1)))

rows=[case(s,b) for s in (1,2,3) for b in map(F,['0','3/5','2/3','4/5','1'])]
if (rows[-1]['T'],rows[-1]['power'])!=(42,'19773/25') or F(rows[4]['power'])**42>=F(rows[-1]['power'])**rows[4]['T']:
    raise ValueError('separation')
expected=json.dumps(dict(h=2,N=17,rows=rows),indent=2)+'\n'
path=Path(argv[1]) if len(argv)>1 else Path(__file__).with_name('certificate.json')
if path.read_bytes()!=expected.encode(): raise SystemExit('REJECT')
print('PASS 15 exact cases; N=17 h=2 r=3 beta=1: (19773/25)^(1/42)')

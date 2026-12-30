"""Produce extremizers, exact deficit profiles and genera at fixed test points."""
import json
from pathlib import Path

def samples():
    for b in range(1,5):
        for t in range(1,13):
            for L in range(1,t+1):
                k=max(2*t+b+1,2*b+t+(t+L-1)//L)
                q=2+(t+L+b)%4
                d,e=divmod(t,L)
                holes=[b+i*(L+1)+s for i,w in enumerate([L]*d+[e]) for s in range(1,w+1)]
                h=[d*max(0,L-j*b)+max(0,e-j*b) for j in range(L+1)]
                genus=k*q*(q+1)//2-q+sum(h[:q+1])
                yield [k,b,t,L,q,holes,h,genus]
# Rows combine the two reflection slacks and the density and padding slacks.
Path('certificate.json').write_text(json.dumps([[[1,1,1,1],[1,1,1,1]],list(samples())],separators=(',',':'))+'\n')

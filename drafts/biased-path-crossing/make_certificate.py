import json
from fractions import Fraction as F
from pathlib import Path
records=[]
for m in (2,3,4,5,6,8,10,12):
    for d in (1,2,3,5):
        for B,a,e in [(2,1,1),(3,1,1),(4,2,-1),(7,2,-1),(11,3,1)]:
            r=F(B-a,B)
            k=m*d
            b=[B]+[a]*(k-1)+[B]
            z=[int(i%d==0) for i in range(k+1)]
            g=[x+e*y for x,y in zip(b,z)]
            h=(2*B-a)*(sum(b)+2*e*(m+1))+m+1+2*sum((m+1-j)*r**(d*j) for j in range(1,m+1))
            slope=[sum(r**(j*d) for j in range(i)) for i in range(1,m)]
            delta=2*(1-r)*r**(d-1)*(1-r*slope[-1])
            records.append([m,d,B,a,e,g,str(h),list(map(str,slope)),str(delta),'unique' if delta>0 else 'beaten'])
Path('certificate.json').write_text(json.dumps(records,indent=None,separators=(',',':')).replace('], [','],\n['),encoding='ascii')


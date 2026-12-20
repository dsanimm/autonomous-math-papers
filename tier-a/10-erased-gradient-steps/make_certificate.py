"""Decimal root finding proposes steps. Only Fraction arithmetic certifies them."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
import json
from pathlib import Path
getcontext().prec=64
def propose(k,K):
    c=D(k)**k/(k+1)**(k+1)
    l,r=D(1),K
    for _ in range(125):
        t=(l+r)/2
        a,b=1/K,1/t
        for _ in range(135):
            y=(a+b)/2
            if (1-t*y)*(1-y)**k>(K*t*y-1)**k*(K*y-1):a=y
            else:b=y
        if (1-t*y)*(1-y)**k>c*(t-1)**(k+1)/t:l=t
        else:r=t
    return [Q(round(x*10**30),10**30) for x in (t*y,y)]
def record(k,K):
    x,y=propose(k,D(K.numerator)/K.denominator)
    B=((K-1)/(K+1))**(k+1)
    L=(1-x)*(1-y)**k
    R=(K*x-1)**k*(K*y-1)
    I=Q(k**k,(k+1)**(k+1))*(x-y)**(k+1)/(x*y**k)
    return [k,*map(str,(K,x,y,L,R,I,min(B,L,R,I),min(B,max(L,R,I))))]
grid=['1001/1000','11/10','6/5','1233703757/1000000000','616851879/500000000','5/4','3/2','2','3','10','100','1000']
rows=[record(k,Q(v)) for k in range(2,8) for v in grid]
Path('certificate.json').write_text(json.dumps(rows,indent=1)+'\n')

import json, sys
from itertools import product
from pathlib import Path

def check(condition):
    if not condition:
        raise ValueError("invalid certificate")

def bound(q,n,w):
    L = n-1
    s = L-w
    r,h = min(w,s+1),min(s,w+1)
    if not w: return 1
    if q > 2:
        return (L+w*(w-2)+(w-1)*(h-1)-max(0,s-2*h)
                -(q==3)*max(0,w-2*r))
    if not s: return L-1
    e = r-h+1
    return (2+w-r+(w-1)*(r+h-1)+2*(r-e)
            -(2-(e>0))*(w>r)-max(0,2*h-s)-max(0,2*h-s-2+e))

def runs(x):
    return sum(a!=b for a,b in zip(x,x[1:]))

def ball(x):
    return len({x[:i]+x[i+b:j+b]+x[j+3:] for b in (1,2)
                for j in range(len(x)-2) for i in range(j+1)})

def verify(rows):
    keys = [(q,n,w) for q,N in [(2,24),(3,15),(4,12)]
            for n in range(3,N+1) for w in range(n)]
    check(type(rows) is list and len(rows)==len(keys))
    for row,(q,n,w) in zip(rows,keys):
        check(type(row) is list and len(row)==5)
        check(all(type(k) is int for k in row[:4]) and row[:3]==[q,n,w])
        size,x = row[3:]
        check(type(x) is str and len(x)==n and x[0]=='0' and set(x)<=set('0123'[:q]))
        check(runs(x)==w and ball(x)==size==bound(q,n,w))
        if n<=7 and not w:
            for tail in product('0123'[:q],repeat=n-1):
                y = '0'+''.join(tail)
                check(ball(y)<=bound(q,n,runs(y)))

if __name__=='__main__':
    verify(json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'certificate.json').read_bytes()))
    print("PASS")

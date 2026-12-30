import json, sys
from math import prod
from pathlib import Path

def bal(k,s):
    return [(s+i)//k for i in range(k)]
def count(a):
    return prod(a)*(6+sum((x-1)*(x-2) for x in a))//6
def direct(a):
    edges=[]
    v=2
    for x in a:
        p=[0]+list(range(v,v+x-1))+[1]
        edges.extend(zip(p,p[1:]))
        v+=x-1
    return sum(sum(((b>>i)^(b>>j))&1 for i,j in edges)<=len(a)+2
               for b in range(1,1<<v,4))

loss={3:set(range(2,19)),4:set(range(2,13)),5:{2,3,4,5,7,8,9},
      6:{2,3,4,5,8,9},7:{2,3,4,5,9,10},8:{2,3,4,5},9:{2,3,4,5}}
expected=[]
for k in range(1,10):
    cap=75 if k<3 else (15*k if k<9 else 23)
    for s in range(2*k-1,cap+1):
        base=bal(k,s)
        opts=[base]
        for z in range(2,s if k==2 else 16):
            if k<2 or s-z<2*k-3: continue
            a=bal(k-1,s-z)+[z]
            if a[-2]<=z: opts.append(a)
        a=max(opts,key=lambda a:(count(a),-sum(x*x for x in a)))
        c=count(a)
        if k>=3 and (c>count(base))!=(s-2*k in loss[k]): sys.exit(1)
        if s-k<=9 and direct(a)!=c: sys.exit(1)
        expected.append([k,s-2*k,a,c])
raw=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('certificate.json')).read_text()
if json.dumps(json.loads(raw))!=json.dumps(expected): sys.exit(1)
print('ACCEPT',len(expected))

# Exhaust the original seven-vertex shore assignments in the illustration.
if (direct([2,3,3]), direct([2,2,4])) != (30,32):
    raise ArithmeticError("seven-vertex comparison")
print("Direct counts: 30 and 32")

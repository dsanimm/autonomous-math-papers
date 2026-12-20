import json, sys
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
def check(p):
    if not p: raise ValueError("invalid certificate")
w=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('certificate.json')).read_text())
D=10**8
check(set(w)=={'scale','rows','exceptions'} and w['scale']==D)
H=[0,F(4)]
for _ in range(9): H.append(H[-1]-H[-1]**2/16)
check(6*H[6]**2<16 and H[6]<F(8,5))
check(all(4-H[j]>=c for j,c in enumerate([1,F(25,16),F(19,10),F(11,5)],2)))
check(w['exceptions']==[[i,j] for i in range(2,6) for j in range(2,i+1)])
margins=[(H[i+j]-H[i]+(H[i]+4-H[j])**2/16,i,j) for i,j in w['exceptions']]
check(min(margins)==(F(271,4096),2,2))
def advance(t,up):
    z=len(t)-1
    out=[0]*(min(515,2*z)+1)
    for i,x in enumerate(t[1:],1):
        for j in range(min(i,515-i)+1):
            y=t[j]
            if j==0 or x*(y-x)>=2*D*D: v=D*D+x*x
            else: v=(x+y)**2*D**2//(4*D**2+(y-x)**2)
            if v>out[i+j]: out[i+j]=v
    return [0]+[isqrt(v)+up for v in out[1:]]
l=h=[0,0]
rows=[]
for n in range(1,12):
    l,h=advance(l,0),advance(h,1)
    if n>=8:
        k=[64,128,257,514][n-8]
        check(l[k]**2>2*D**2>h[k+1]**2)
        if n in (9,10): check(10000*l[k]>14146*D and 1000*h[k+1]<1413*D)
        rows.append([n,k,l[k],h[k+1]])
check(w['rows']==rows)
print("PASS")

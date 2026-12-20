"""Verify finite primal and dual bounds without trigonometry or floating point."""
import json, sys
from fractions import Fraction as F
from pathlib import Path
def check(ok):
    if not ok:
        raise ValueError("invalid certificate")
def rank(a):
    r=0
    while a:
        p=a[0][0]
        check(p>=0 and (p or not any(a[0])))
        r+=int(p>0)
        a=[[x-F(row[0]*y,p) if p else x for x,y in zip(row[1:],a[0][1:])] for row in a[1:]]
    return r
def circ(g):
    return [[g[(j-i)%12] for j in range(12)] for i in range(12)]
def verify(rows):
    h=circ([2,1,1,0,0,0,0,0,0,0,1,1])
    check(rank(h)==8 and type(rows)==list and len(rows)==33)
    for j,(index,w2,value2,r,g) in enumerate(rows):
        check(type(index)==type(r)==int and index==j and type(g)==list and len(g)==12)
        check(all(type(t)==int for t in g) and g[0]==64 and g[1:]==g[:0:-1])
        x,y=[2-F(t,32) for t in g[1:3]]
        check(x==3-F(j,32) and x+y==6 and w2==str(y/x))
        check(value2==str(6*(1+F(w2))) and rank(circ(g))==r==(2 if j in (0,32) else 4))
        check(all(sum(a*b for a,b in zip(row,g))==0 for row in h))
if __name__=="__main__":
    verify(json.loads(Path(sys.argv[1] if sys.argv[1:] else "certificate.json").read_text()))
    print("PASS 33 primal-dual pairs")

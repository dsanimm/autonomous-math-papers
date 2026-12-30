import sys,json
from pathlib import Path
from math import gcd,lcm
from itertools import product

def check(ok):
    if not ok: raise SystemExit("FAIL")
def certify(data):
    check(len(sys.argv)<=2)
    if len(sys.argv)==2 or Path(__file__).with_name("certificate.json").is_file():
        raw=(Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).with_name("certificate.json")).read_text(encoding="utf8").strip()
        check(raw==json.dumps(data,separators=(",",":")))
    print("PASS",json.dumps(data,separators=(",",":")))

def cross(a,b,p):
    return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
def edges(q):return zip(q,q[1:]+q[:1])
def area(q):return sum(cross((0,0),x,y) for x,y in edges(q))
def chain(pts):
    q=[]
    for p in pts:
        while len(q)>1 and cross(q[-2],q[-1],p)<=0:q.pop()
        q.append(p)
    return q[:-1]
def measure(q):
    check(all(cross(a,b,p)>=0 for a,b in edges(q) for p in q))
    lens=[gcd(x-u,y-v) for (x,y),(u,v) in edges(q)]
    grid=product(range(max(x for x,y in q)+1),range(max(y for x,y in q)+1))
    s=[p for p in grid if all(cross(a,b,p)>0 for a,b in edges(q))]
    return area(q),lens,len(s),chain(s)+chain(s[::-1])
seeds=[[(0,0),(2,1),(4,3),(1,4),(0,1)],[(0,0),(1,0),(4,2),(2,4),(0,1)]]
for q,z in zip(seeds,[4,5]):
    a,e,i,hull=measure(q)
    check(hull==([(1,1),(3,3),(1,3)] if z==4 else [(1,1),(2,1),(3,2),(2,3),(1,2)]))
    h=area(hull)
    check((a,sorted(e),i,h)==(16,[1,1,1,1,2],6,z))
    for r,s in product(range(-24,25),repeat=2):
        v=[x*r+y*s for x,y in q]
        check((r,s)==(0,0) or max(v)-min(v)>=4)
results=[]
for w in range(4,10):
    m=w//2
    for k in (1,2,3):
        b=k*lcm(w-1,m,w-m)
        for j in (1,m):
            tri=[(0,0),(w,0),(j,b+1)]
            a,e,i,hull=measure(tri)
            check(b+1>w and (a,e,i)==(w*(b+1),[w,1,1],b*w//2))
            d=j*(w-j)
            check((area(hull)+2*(w-2))*d==b*w*(d-1))
            q=[(0,0),(w,0),(w,1),(j,b+2),(0,1)]
            check(max(x for x,y in q)==w and (j,b+2) in q and b+2>=w)
            a,e,i,hull=measure(q)
            h=area(hull)
            check((a,e,i)==(w*(b+3),[w,1,1,1,1],w-1+b*w//2))
            d=j*(w-j)
            check(h*d==b*w*(d-1))
            results.append(h)
certify(dict(seeds=seeds,doubled=[4,5],family=results))

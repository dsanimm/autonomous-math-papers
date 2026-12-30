"""Exact replay of unlabeled phase partitions on cycles of order 3 through 8."""
import json, sys
from pathlib import Path
def words(n,p=(),top=0):
    if len(p)==n:
        yield p
    else:
        for v in range(top+2):
            yield from words(n,p+(v,),max(v,top))
def census():
    for n in range(3,9):
        best={}
        for x in words(n):
            m=n-x.count(0)
            if max(x)<2: continue
            h=m-max(x.count(i) for i in range(1,max(x)+1))
            flat=ramp=0
            for d in range(1,(n+1)//2):
                flat+=sum(bool(a and b and a!=b) for a,b in zip(x,x[d:]+x[:d]))
                ramp+=flat
                key=m,h,d
                best[key]=min(best.get(key,9999),ramp)
        for (m,s,r) in sorted(best):
            v=min(best[m,t,r] for t in range(s,m))
            z,c=n-m,m-s
            q=(m+c-1)//c
            l=m-(q-1)*c
            fit=z<=1 or (z-1)*((r+c-1)//c)+(max(r-l,0)+c-1)//c<=q-1
            b=f=0
            for d in range(1,r+1):
                e=lambda a:max(a-d,0)+max(a+d-n,0)
                b+=(r+1-d)*(n-2*z-(q-1)*e(c)-e(l))
                f+=(r+1-d)*sum(min(s,max(0,d-g)) for g in (z//2,(z+1)//2))
            if v<b or (v==b)!=fit or (2*s<=m and f!=v): raise ValueError("formula")
            yield [n,m,s,r,v,b,int(fit)]
if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("certificate.json")
    rows=json.loads(path.read_text(encoding="utf8"))
    if json.dumps(rows)!=json.dumps(list(census())): sys.exit("invalid certificate")
    print("verified",len(rows))

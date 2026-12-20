"""Exact primal and dual construction, checked against Rust search."""
import csv,json,math
from fractions import Fraction as F
H=[F(0)]
for i in range(1,25):H.append(H[-1]+F(1,i))
def solve(B):
    c=F(1)
    k=len(B)
    while True:
        x=slope=F(0);new=c;T=[0]*k;X=[F(0)]*(k+1)
        for i in reversed(range(k)):
            b=B[i];t=T[i]=min(b,1+int(max(0,x)))
            slope=b*(1+slope/t)
            x=X[i]=b*(c-H[b]+H[t]-1+x/t)
            new=max(new,c-x/slope)
        if new==c:break
        c=new
    price=F(1);Y=[F(0)]*k
    for i in range(X.index(0),k):
        Y[i]=B[i]*price
        price=Y[i]/T[i]
    Y=[y/sum(Y) for y in Y]
    # Pass a queue of earlier fractional jobs to the next bucket.
    A=[];queue=[]
    for i,b in enumerate(B):
        free=X[i+1]
        for m in reversed(range(1,b+1)):
            send=max(0,min(1,free-(m-1)))
            row=[F(0)]*(k-i);row[0]=1-send;A.append(row)
            if send:queue.append((i,row,send))
        hold=max(0,free-b);later=[]
        for j,row,a in queue:
            if j==i:later.append((j,row,a));continue
            w=min(hold,a);hold-=w;row[i-j]=a-w
            if w:later.append((j,row,w))
        queue=later
    assert not queue
    loads=[F(0)]*k
    dual=F(0)
    rows=iter(A)
    for i,b in enumerate(B):
        for m in reversed(range(1,b+1)):
            r=next(rows)
            assert sum(r)==1 and min(r)>=0
            den=[m]+B[i+1:]
            for j,u in enumerate(den):loads[i+j]+=F(r[j],u)
            dual+=min(Y[i+j]/d for j,d in enumerate(den))
    assert max(loads)==dual==c and min(Y)>=0 and sum(Y)==1
    return [B,c,Y,A]
def strict(n,k,c):
    D={0:F(0)}
    for l in range(1,k+1):
        E={}
        for s,x in D.items():
            for b in range(1,n-k+l-s+1):
                t=min(b,1+int(x))
                w=b*(c-H[b]+H[t]-1+x/t)
                if w>0:E[s+b]=max(w,E.get(s+b,0))
        D=E
    return n in D
out=[];count=0;seen=set()
for row in csv.DictReader(open("search.csv")):
    n,k,m,q=map(int,[row[i] for i in ('n','k','mask','count')])
    ends=[0]+[i for i in range(1,n) if m>>(i-1)&1]+[n]
    B=[j-i for i,j in zip(ends,ends[1:])]
    assert len(B)==k and q==math.comb(n-1,k-1)
    case=solve(B);c=case[1]
    assert abs(float(c)-float(row['value']))<1e-12 and not strict(n,k,c)
    count+=q;seen.add((n,k))
    if n==24 and k in (3,4,8):
        print(B,c,case[2]);out.append(case)
assert count==2**24-1 and len(seen)==300
print(count,len(seen))
open("certificate.json","w").write(json.dumps(out,default=str,indent=1)+'\n')

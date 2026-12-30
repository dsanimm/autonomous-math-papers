"""Check the finite sharp examples. Usage: python dumb_verifier.py [certificate.json]"""
import json, sys
from pathlib import Path
def check(p):
    if not p: raise ValueError("invalid witness")
data=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else "certificate.json").read_text())
keys=[(n,d,u,l) for n in range(1,10) for d in range(1,n+1)
      for u in range(n-d+1) if d*u<=(d-1)*(n-u) for l in range(1,max(2,d))]
keys.extend((2*d-1,d,d-1,l) for d in (6,9,16) for l in range(1,d))
keys.extend((22,11,10,l) for l in range(1,11))
check(type(data)==list and len(data)==len(keys))
for (n,d,u,L,A,B),key in zip(data,keys):
    check(all(type(x)==int for x in (n,d,u,L)) and (n,d,u,L)==key)
    m=n-u
    for X,Y in ((A,B),(B,A)):
        check(type(X)==list and len(X)==n)
        for x,row in enumerate(X):
            check(type(row)==list and len(row)==len(set(row))==d)
            check(all(type(y)==int and 0<=y<n and x in Y[y] for y in row))
            check((Y[row[0]][0]==x)==(x<m))
            check(x<m or all(y<m for y in row))
    cuts=[0]*d
    count=gap=0
    for x,row in enumerate(A):
        for i,y in enumerate(row):
            j=B[y].index(x)
            check(abs(i-j)<=L)
            gap+=abs(i-j)
            count+=int(i!=j)
            for k in range(min(i,j),max(i,j)):cuts[k]+=1
    check(cuts==[2*max(0,k*u-(k-1)*m) for k in range(1,d+1)])
    check(gap==sum(cuts) and count==sum(cuts[::L]))
    check(gap==max(2*k*k*u-k*(k-1)*n for k in range(d)))
print("PASS",len(keys))

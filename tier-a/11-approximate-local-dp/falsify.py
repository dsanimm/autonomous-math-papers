"""Try to beat the prediction with unrestricted channels. No orbit assumptions in the LP."""
from fractions import Fraction as Q
import itertools,json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from replay import mechanism

def full(r,m,A,d,w):
    n=r*m
    vertices=range(n)
    pairs=list(itertools.permutations(vertices,2))
    N=n*n+1+n*len(pairs)
    rhs=[]; ii=[]; jj=[]; vv=[]
    def add(row,b):
        for j,v in row:
            ii.append(len(rhs)); jj.append(j); vv.append(float(v))
        rhs.append(float(b))
    for x in vertices:
        add([(x*n+y,0 if x==y else 1+w*int(x//m==y//m)) for y in vertices]+[(n*n,-1)],0)
    for i,(x,z) in enumerate(pairs):
        base=n*n+1+i*n
        for y in vertices:
            add([(x*n+y,1),(z*n+y,-A),(base+y,-1)],0)
        add([(base+y,1) for y in vertices],d)
    E=np.zeros((n,N))
    for x in vertices: E[x,n*x:n*x+n]=1
    cost=np.zeros(N); cost[n*n]=1
    sol=linprog(cost,coo_matrix((vv,(ii,jj)),shape=(len(rhs),N)),rhs,E,np.ones(n),method="highs")
    assert sol.success,sol.message
    return sol.fun

def all_events(r,m,A,d,abc):
    n=r*m
    P=[[abc[0 if x==y else (2 if x//m==y//m else 1)] for y in range(n)] for x in range(n)]
    for x,z in itertools.permutations(range(n),2):
        v=[Q(0)]
        for p,q in zip(P[x],P[z]): v += [t+p-A*q for t in v]
        assert max(v)<=d
    return n*(n-1)*2**n

cases=[]; events=0
for r,m in [(2,2),(2,3),(2,4),(2,5),(3,2),(3,3),(3,4),(4,3)]:
    h,k=m-1,(r-1)*m
    for A in sorted({Q(1),Q(3,2),Q(2),Q(h),Q(h+1),Q(9,4)}):
        ds={Q(0),Q(1,100),Q(1,3),Q(1)}
        if 1<A<h:
            B=(h-A)*(h+(k+1)*A)+k*A*(A-1)
            switch=h*A*(A-1)/(B+h*A*(A-1))
            ds.update(switch+x for x in (Q(-1,10000),Q(0),Q(1,10000)))
        for d,w in itertools.product(sorted(ds),(Q(0),Q(1,2),Q(1))):
            a,b,c,R,*_=mechanism(r,m,A,d,w)
            if r*m<=8: events+=all_events(r,m,A,d,[a,b,c])
            opt=full(r,m,A,d,w)
            assert abs(opt-float(R))<1e-8
            cases.append([r,m,str(A),str(d),str(w),str(R),opt,abs(opt-float(R))])
out=dict(count=len(cases),exact_event_checks=events,max_abs_error=max(c[-1] for c in cases),tolerance=1e-8)
print(out)
open("falsification.json","w").write(json.dumps(dict(**out,columns=["r","m","A","delta","w","risk","LP","abs_error"],cases=cases),indent=1))

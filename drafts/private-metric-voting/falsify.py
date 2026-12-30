"""Independent direct LP over labelled profiles; compare with path prediction."""
from fractions import Fraction as Q
from pathlib import Path
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import json, random
rng=random.Random(1701)
def direct(n,b,A,d,labelled):
    size=2**n if labelled else n+1
    ii=[]; jj=[]; vv=[]; rhs=[]
    def row(x,y,a,c,r):
        ii.extend([len(rhs)]*2); jj.extend([x,y]); vv.extend([float(a),float(c)]); rhs.append(float(r))
    for x in range(size):
        i=x.bit_count() if labelled else x
        row(x,size,n-i,-i,0)
        row(x,size,-i,i-n,-i)
        for y in range(size):
            dist=(x^y).bit_count() if labelled else abs(x-y)
            if 0<dist<=b:
                row(x,y,1,-A,d)
                row(x,y,-1,A,d+A-1)
    M=coo_matrix((vv,(ii,jj)),shape=(len(rhs),size+1)).tocsr()
    sol=linprog([0]*size+[1],A_ub=M,b_ub=rhs,bounds=[(0,1)]*size+[(0,None)],method='highs')
    if sol.status==2:return None
    assert sol.success,sol.message
    return sol.fun
def predict(n,b,A,d):
    P=[A**j for j in range(n+1)]
    S=[sum(P[:j]) for j in range(n+1)]
    t=0
    for i in range(n):
        for j in range(max(1,i),n+1):
            m=(j-i+b-1)//b
            for r in range(m+1):
                c=P[r]*Q(i,n-i)+P[m-r]*Q(n-j,j)
                y=1-d*(S[r]+S[m-r])
                if c:t=max(t,y/c)
                elif y>0:return None
    return t
out=dict(labelled=0,counts=0,infeasible=0,max_abs_error=0,central=0,single=0,failures=[])
def test(n,b,A,d,labelled,kind=None):
    t=predict(n,b,A,d)
    x=direct(n,b,A,d,labelled)
    out['labelled' if labelled else 'counts']+=1
    if x is None:out['infeasible']+=1
    err=abs(float(t)-x) if x!=None and t!=None else int((x==None)!=(t==None))
    out['max_abs_error']=max(out['max_abs_error'],err)
    if err>1e-7:out['failures'].append(str((n,b,A,d,t,x)))
    if kind=='single':
        out['single']+=1
        h=Q(1,2); v=h
        for j in reversed(range(1,n//2)):
            h=max(0,(h-d)/A)
            v=max(v,h*Q(n-j,j))
        assert t==v
    if kind=='central':
        out['central']+=1
        k=n//2
        v=Q(k*(n-k),k*k+(n-k)**2)
        assert t==v
for n in range(2,7):
    for b in range(1,n+1):
        for A in [Q(1),Q(3,2),Q(3)]:
            L=(n+b-1)//b
            d0=1/sum((A**(i//2) for i in range(L)),Q(0))
            for d in sorted({Q(0),Q(1),Q(1,n),d0,d0-Q(1,10000),Q(b,n)}):
                test(n,b,A,d,True)
for _ in range(120):
    n=rng.randrange(3,24)
    test(n,rng.randint(1,n),Q(rng.randint(10,25),10),Q(rng.randrange(101),100),False)
for n in range(4,22,2):
    for x in range(9):
        test(n,1,1+Q(x,3*n),Q(1,n),False,'single')
for n in range(2,21):
    k=n//2
    t=Q(k*(n-k),k*k+(n-k)**2)
    def g(i):return t*Q(i,n-i) if i<=k else 1-g(n-i)
    for b in range(1,k+1):
        for d in {g(b),Q(b,n)}:
            A=max([Q(1)]+[(g(i+b)-d)/g(i) for i in range(max(1,k-b),k+1)])
            test(n,b,A,d,False,'central')
            if A>1:
                lower=(1+A)/2
                bad=predict(n,b,lower,d)
                assert bad is None or bad>t
                test(n,b,lower,d,False)
print(out)
Path('falsification.json').write_text(json.dumps(out,indent=2))
assert not out['failures']

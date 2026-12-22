"""Exact rational check (no rounding) of E_A^2<=q, E_2^2<=q*kappa, identity (3), and the lower-bound family. Exit 1 on failure."""
from fractions import Fraction as F
import random, sys, time, os, glob
def solve(M,B):                       # exact Gauss-Jordan, B list of columns-as-rows matrix
    n=len(M); A=[r[:]+b[:] for r,b in zip(M,B)]
    for i in range(n):
        p=next(k for k in range(i,n) if A[k][i]!=0); A[i],A[p]=A[p],A[i]
        d=A[i][i]; A[i]=[v/d for v in A[i]]
        for k in range(n):
            if k!=i and A[k][i]!=0:
                c=A[k][i]; A[k]=[u-c*v for u,v in zip(A[k],A[i])]
    return [r[n:] for r in A]
def ratios(lam,w,ts,m):
    """lam distinct, w=|b_i|^2. Galerkin definition V f(T) V^*b in the monomial basis; returns ratio^2 (A+tau), (2)"""
    n=len(lam); tau=min(ts); c=sum(lam)/n
    V=[[(l-c)**j for j in range(m)] for l in lam]           # vectors p(lam) weighted by w
    ip=lambda rho,a,b: sum(wi*r*x*y for wi,r,x,y in zip(w,rho,a,b))
    one=[F(1)]*n; col=lambda j:[V[i][j] for i in range(n)]
    G=[[ip(one,col(i),col(j)) for j in range(m)] for i in range(m)]
    y=[F(int(i==0)) for i in range(m)]                      # coordinates of b
    for t in ts:                                            # y <- (T+tI)^{-1} y : (G^{-1}H) y' = y  <=> H y' = G y
        H=[[ip([l+t for l in lam],col(i),col(j)) for j in range(m)] for i in range(m)]
        y=[r[0] for r in solve(H,[[sum(G[i][j]*y[j] for j in range(m))] for i in range(m)])]
    ex=[]
    for l in lam:
        v=F(1)
        for t in ts: v/=l+t
        ex.append(v)
    e=[ex[i]-sum(V[i][j]*y[j] for j in range(m)) for i in range(n)]
    out=[]
    for rho in ([l+tau for l in lam],one):
        S=[[ip(rho,col(i),col(j)) for j in range(m)] for i in range(m)]
        z=[r[0] for r in solve(S,[[ip(rho,col(i),ex)] for i in range(m)])]
        d=[ex[i]-sum(V[i][j]*z[j] for j in range(m)) for i in range(n)]
        out.append((ip(rho,e,e),ip(rho,d,d)))
    return out
fail=0; rnd=random.Random(2026); t0=time.time(); cnt=0; mA=0
while time.time()-t0<25:
    n=rnd.randint(2,6); m=rnd.randint(1,n-1); q=rnd.randint(1,5); K=10**rnd.randint(1,5)
    lam=set()
    while len(lam)<n: lam.add(F(rnd.randint(1,rnd.choice([10,100,1000*K])),rnd.choice([1,7,100])))
    lam=sorted(lam); w=[F(rnd.randint(1,99),10**rnd.randint(0,12)) for _ in lam]
    ts=[rnd.choice([F(0),-lam[0]*F(rnd.randint(1,99),100),F(rnd.randint(1,10**4),rnd.randint(1,50))]) for _ in range(q)]
    (NA,DA),(N2,D2)=ratios(lam,w,ts,m); k=(lam[-1]+min(ts))/(lam[0]+min(ts)); cnt+=1
    if NA>q*DA or N2>q*k*D2: fail+=1; print('VIOLATION',lam,w,ts,m)
    if q==1 and NA!=DA: fail+=1; print('q=1 should be optimal')
    if DA: mA=max(mA,float(NA/DA))
print('exact random instances:',cnt,'violations:',fail,'largest A-norm ratio^2 seen %.3f'%mA)
# lower-bound family of proof section 6, exact arithmetic
for q in (1,2,3,5,10):
    ys=[i/2000 for i in range(1,2000)]
    cA=max(((1-y**q)**2/(1-y)+y**(2*q-1),y) for y in ys); c2=max((y*(1-y**q)**2/(1-y),y) for y in ys)
    assert cA[0]>=max(1,(q+1)/4)-1e-3 and c2[0]>=q/4-1e-3
    for m in range(1,7):
        kap=F(10**8); r=[]
        for (_,y) in (cA,c2):
            th=1/F(y).limit_denominator(2000); x=[F(1)]+[kap*(1-F(m-i,10**4)) for i in range(1,m)]+[kap]
            g0=(th-1)/(kap-1); g=[g0]+[(1-g0)/m]*m; w=[]
            for i in range(m+1):
                d=F(1)
                for j in range(m+1):
                    if j!=i: d*=x[i]-x[j]
                w.append(1/(g[i]*d*d))
            r.append(ratios(x,w,[F(0)]*q,m))
        a=float(r[0][0][0]/r[0][0][1]); b=float(r[1][1][0]/r[1][1][1]/kap)
        ok=0.99*cA[0]<=a<=q and 0.99*c2[0]<=b<=q; fail+=not ok
        print('q=%2d m=%d kappa=1e8: E_A^2=%.4f (limit %.4f, bound %d)  E_2^2/kappa=%.4f (limit %.4f, bound %d) %s'%(q,m,a,cA[0],q,b,c2[0],q,'ok' if ok else 'FAIL'))
# scope example, section 7: f=z/(z+1)^2
f=lambda z:z/(z+1)**2
assert f(F(1,2))==f(F(2))==F(2,9)<f(F(1))
print('PASS' if not fail else 'FAIL'); sys.exit(1 if fail else 0)

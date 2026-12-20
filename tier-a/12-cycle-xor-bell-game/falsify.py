"""Reverse classical optimization, exact complex observables and full numerical Bell SDP."""
import os
os.environ['OPENBLAS_NUM_THREADS']=os.environ['MKL_NUM_THREADS']='1'
import itertools, json, math, platform
from pathlib import Path
import cvxpy as cp
import numpy as np
import sympy as sp
def classical():
    best=[0]*5
    for b in itertools.product((-1,1),repeat=16):
        u,v=b[:8],b[8:]
        for j,t in enumerate((1,2,3,4,8)):
            best[j]=max(best[j],sum(abs(4*(u[i]-u[i-1])+t*(v[i]-v[i-2])) for i in range(8)))
    assert best==[64,64,80,96,160]
    return best
def pauli():
    X,Y,Z,I=sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-sp.I],[sp.I,0]]),sp.diag(1,-1),sp.eye(2)
    a,b,c,d=[sp.kronecker_product(*pair) for pair in [(X,I),(Y,I),(Z,X),(Z,Y)]]
    A=[((a,b,-a,-b)[i%4]+(c,(-c+sp.sqrt(3)*d)/2,(-c-sp.sqrt(3)*d)/2)[i%3])/sp.sqrt(2) for i in range(12)]
    W=sp.sqrt(sp.Rational(7,5))
    score=0
    phi=sp.Matrix([int(i%5==0) for i in range(16)])/2
    for M in A:
        assert M.is_hermitian and sp.simplify(M*M)==sp.eye(4)
    for s,w in [(1,1),(2,W)]:
        for i in range(12):
            D=A[i]-A[(i+s)%12]
            B=D.T/sp.sqrt(sp.Rational(3+2*s,2))
            assert B.is_hermitian and sp.simplify(B*B)==sp.eye(4)
            score+=w*(phi.T*sp.kronecker_product(D,B)*phi)[0]
    raw2=sp.simplify((score/12)**2)
    assert raw2==sp.Rational(72,5)
    return str(raw2)
def sdp(n):
    # No Fourier reduction, no cyclic constraints or elimination of either player.
    P=cp.Variable((3*n,3*n),symmetric=True)
    w=cp.Parameter(nonneg=True)
    def part(s):
        return sum(P[i,s*n+i]-P[(i+s)%n,s*n+i] for i in range(n))/n
    problem=cp.Problem(cp.Maximize(part(1)+w*part(2)),[P>>0,cp.diag(P)==1])
    x=[2-2*math.cos(2*math.pi*k/n) for k in range(n//4,n//2+1)]
    y=[t*(4-t) for t in x]
    weights={0.125,0.5,1.,2.,8.}
    seg=[]
    for l,r,u,v in zip(x,x[1:],y,y[1:]):
        a=l+r-4
        lo,hi=math.sqrt(v/r)/a,math.sqrt(u/l)/a
        weights.update([hi,(hi+lo)/2])
        if lo>0: weights.add(lo)
        seg.append((l,r,a,l*r))
    out=[]
    for t in sorted(weights):
        w.value=t
        pred=0
        for l,r,a,b in seg:
            z=min(r,max(l,b/(a+a*a*t*t)))
            pred=max(pred,math.sqrt(z)+t*math.sqrt(max(0,b-a*z)))
        val=problem.solve(solver='SCS',eps=1e-8,max_iters=100000,warm_start=False)
        err=abs(val-pred)/(2*(1+t))
        assert problem.status=='optimal' and err<2e-6,(n,t,val,pred)
        out.append(dict(n=n,w=t,raw=val,prediction=pred,bias_error=err))
    return out
ans=dict(python=platform.python_version(),sympy=sp.__version__,cvxpy=cp.__version__,bob8=classical(),raw_squared12=pauli())
ans['sdp']=sum(map(sdp,[8,12,16,20]),[])
ans['max_error']=max(i['bias_error'] for i in ans['sdp'])
Path('falsification.json').write_text(json.dumps(ans,indent=2))
print(ans['bob8'],ans['raw_squared12'],len(ans['sdp']),ans['max_error'])

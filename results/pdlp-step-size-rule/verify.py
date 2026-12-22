"""Checks: (A) interval certificate of growth, (B) one-step inequality in exact rationals, (C) theorem bound pathwise. Exit 1 on failure."""
import os,sys,json,time
for v in ('OMP','OPENBLAS','MKL','NUMEXPR'): os.environ[v+'_NUM_THREADS']='2'
import numpy as np
from fractions import Fraction as Q
from mpmath import iv
H=os.path.dirname(os.path.abspath(__file__)); fails=[]
def ck(n,ok,info=''):
    print('PASS' if ok else 'FAIL',n,info,flush=True)
    if not ok: fails.append(n)
class Undecided(Exception): pass
def certificate(c,mode,target):
    iv.prec=c['prec_bits']; F=lambda v:iv.mpf(v); A=c['A']; R=range(3)
    def le0(v):          # certified sign test
        if v.b<=0: return True
        if v.a>0: return False
        raise Undecided
    x=[F(v) for v in c['z0'][:3]]; y=[F(v) for v in c['z0'][3:]]; num,den=map(int,c['eta1'].split('/')); eta=F(num)/den; acc=0; rmin=None
    for i in range(1,c['trials']+1):
        x1=[x[j]+eta*sum(A[r][j]*y[r] for r in R if A[r][j]) for j in R]
        for j in R:
            if c['nonneg_x'][j] and le0(x1[j]): x1[j]=F(0)
        w=[2*x1[j]-x[j] for j in R]; y1=[y[r]-eta*sum(A[r][j]*w[j] for j in R if A[r][j]) for r in R]
        dx=[x1[j]-x[j] for j in R]; dy=[y1[j]-y[j] for j in R]
        mv=sum(d*d for d in dx+dy); I=-2*sum(dy[r]*sum(A[r][j]*dx[j] for j in R if A[r][j]) for r in R)
        if mode=='abs': I=abs(I)
        t=iv.exp(-iv.log(F(i+1))/10); up=(1+t**6)*eta      # t^6=(i+1)^-0.6, t^3=(i+1)^-0.3
        if le0(I): ok=True; new=up
        else:
            lim=mv/I; ok=le0(eta-lim); dn=(1-t**3)*lim; new=dn if le0(dn-up) else up
        if ok:
            x,y=x1,y1; acc+=1; r_=max(abs(sum(A[r][j]*x[j] for j in R if A[r][j])).a for r in R); rmin=r_ if rmin is None else min(rmin,r_)
            if max(abs(v).a for v in x+y)>=target: return i,acc,float(rmin)
        eta=new
    return None
def partB():
    rng=np.random.default_rng(1); bad=0
    for _ in range(300):
        m,n=map(int,rng.integers(1,4,2)); q=lambda: Q(int(rng.integers(-9,10)),int(rng.integers(1,6)))
        A=[[q() for _ in range(n)] for _ in range(m)]; c=[q() for _ in range(n)]; b=[q() for _ in range(m)]; eta=Q(int(rng.integers(1,30)),7); om=Q(int(rng.integers(1,9)),3)
        x,u=[[abs(q()) for _ in range(n)] for _ in 'ab']; y,v=[[abs(q()) for _ in range(m)] for _ in 'ab']   # g=c'x on x>=0, h=-b'y on y>=0
        ATy=lambda y:[sum(A[i][j]*y[i] for i in range(m)) for j in range(n)]; Ax=lambda x:[sum(A[i][j]*x[j] for j in range(n)) for i in range(m)]
        x1=[max(Q(0),x[j]-eta/om*(c[j]-ATy(y)[j])) for j in range(n)]; w=Ax([2*x1[j]-x[j] for j in range(n)]); y1=[max(Q(0),y[i]+eta*om*(b[i]-w[i])) for i in range(m)]
        dot=lambda a,b_:sum(s*t for s,t in zip(a,b_)); P=lambda x,y:dot(c,x)-dot(y,Ax(x))+dot(b,y); sub=lambda a,b_:[s-t for s,t in zip(a,b_)]
        W=lambda dx,dy:(om*dot(dx,dx)+dot(dy,dy)/om)/eta+2*dot(dy,Ax(dx))
        if 2*(P(x1,v)-P(u,y1))>W(sub(x,u),sub(y,v))-W(sub(x1,u),sub(y1,v))-W(sub(x,x1),sub(y,y1)): bad+=1
    return bad
def partC(seed,N,Ks=(10,100,1000,3000)):
    rng=np.random.default_rng(seed); worst=0; viol=0
    for t in range(N):
        m,n=rng.integers(1,7,2); A=rng.normal(size=(m,n))*10**rng.uniform(-2,0,(m,n)); c=rng.normal(size=n); b=rng.normal(size=m); om=10**rng.uniform(-1,1)
        lx,ly=-rng.random(n)*3,-rng.random(m)*3; ux,uy=rng.random(n)*3,rng.random(m)*3; R2=om*((ux-lx)**2).sum()+((uy-ly)**2).sum()/om; a=np.linalg.norm(A,2)
        for mode in ('or','abs'):
            x=rng.uniform(lx,ux); y=rng.uniform(ly,uy); eta=1/abs(A).max()*10**rng.uniform(-1,1); S=max(1/eta,a/(1-2**-.3)); sx=0*x; sy=0*y; K=0; i=0
            while K<Ks[-1]:
                i+=1; x1=np.clip(x-eta/om*(c-A.T@y),lx,ux); y1=np.clip(y+eta*om*(b-A@(2*x1-x)),ly,uy); dx,dy=x1-x,y1-y; mv=om*dx@dx+dy@dy/om; I=-2*dy@(A@dx)
                if mode=='abs': I=abs(I)
                lim=mv/I if I>0 else np.inf
                if eta<=lim:
                    x,y=x1,y1; K+=1; sx=sx+x; sy=sy+y
                    if K in Ks:
                        X,Y=sx/K,sy/K; g=b-A@X; f=c-A.T@Y; gap=(c@X+np.maximum(g*ly,g*uy).sum())-(b@Y+np.minimum(f*lx,f*ux).sum())
                        q=gap/(S*R2/K*(2+1.25*K**.4)); worst=max(worst,q); viol+=q>1
                eta=min((1-(i+1)**-.3)*lim,(1+(i+1)**-.6)*eta)
    return viol,worst
if __name__=='__main__':
    c=json.load(open(os.path.join(H,'cert.json'))); mode='abs' if '--abs' in sys.argv else 'or'; target=float(c['target']) if '--full' in sys.argv else 1e20
    t=time.time(); ck('B one-step inequality, 300 rational cases',partB()==0,'%.0fs'%(time.time()-t))
    v,w=partC(77,6); ck('C theorem bound pathwise',v==0,'max ratio %.3g, %.0fs'%(w,time.time()-t))
    try: r=certificate(c,mode,target)
    except Undecided: r=None
    ck('A interval certificate max|z|>=%g mode=%s'%(target,mode),r is not None and r[2]>0.1,'(trial, accepted, min ||Ax||inf)=%s %.0fs'%(r,time.time()-t)); sys.exit(bool(fails))

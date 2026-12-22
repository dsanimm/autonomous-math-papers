"""Checks for Theorems 4-8 of proof.md. Run by verify.py; exits nonzero on failure."""
import os,sys
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
import numpy as np, itertools, math
from fractions import Fraction as F
from scipy.linalg import null_space
from scipy import optimize
from bounds import kap,kapC,Tq,Emin,curve,budget
from large_d import build
def ok(c,msg):
    print(('PASS ' if c else 'FAIL ')+msg,flush=True)
    if not c: sys.exit(1)
r=np.random.default_rng(7); pi=math.pi
def frames(m,d):
    A=r.normal(size=(m,d)); yield 'gauss',A
    yield 'heavy',A*np.exp(2*r.normal(size=(m,1)))
    yield 'aniso',A*np.exp(1.5*r.normal(size=(1,d)))
    B=A.copy(); B[0]=0; yield 'zero',B
    B=A.copy(); B[1]=B[0]; B[2]=-2*B[0]; yield 'repeat',B
    yield 'basis',np.eye(d)[np.arange(m)%d]
    yield 'vander',np.vander(np.cos(pi*(np.arange(m)+.5)/m),d)
def L2(A):
    m=len(A); S=((np.arange(2**(m-1))[:,None]>>np.arange(m))&1).astype(float); H=np.einsum('sm,mi,mj->sij',S,A,A,optimize=True); G=A.T@A
    return max(0,(np.linalg.eigvalsh(H)[:,0]+np.linalg.eigvalsh(G-H)[:,0]).min())
thm4=lambda m,d: pi**2/2*(m-2*d+2)**2*(m-2*d+3)/(m-d+2)**3/d          # times ||A||_F^2
pairb=lambda M,D: 2/(D*(M-D+2))*(1-math.cos(pi/(M-D+2)))                 # times ||A||_F^2
# --- exact: sum over R of sum_j vol^2(R+j) = (d-1) e_{d-1}(A^T A), integer frames
def det(M):
    M=[list(map(F,x)) for x in M]; n=len(M); s=F(1)
    for i in range(n):
        p=next((j for j in range(i,n) if M[j][i]!=0),None)
        if p is None: return F(0)
        if p!=i: M[i],M[p]=M[p],M[i]; s=-s
        s*=M[i][i]
        for j in range(i+1,n):
            f=M[j][i]/M[i][i]; M[j]=[a-f*b for a,b in zip(M[j],M[i])]
    return s
good=True
for d,m in ((3,6),(4,8),(5,9)):
    A=[[int(x) for x in row] for row in r.integers(-4,5,size=(m,d))]; g=[[sum(a*b for a,b in zip(A[i],A[j])) for j in range(m)] for i in range(m)]
    vol=lambda R: det([[g[i][j] for j in R] for i in R]) if R else F(1)
    G=[[sum(A[l][i]*A[l][j] for l in range(m)) for j in range(d)] for i in range(d)]
    e=lambda q: sum((det([[G[i][j] for j in I] for i in I]) for I in itertools.combinations(range(d),q)),F(0))
    lhs=sum((vol(tuple(sorted(R+(j,)))) for R in itertools.combinations(range(m),d-2) for j in range(m) if j not in R),F(0)); den=sum((vol(R) for R in itertools.combinations(range(m),d-2)),F(0))
    good&= lhs==(d-1)*e(d-1) and den==e(d-2) and lhs/den<=F(2,d)*e(1)
ok(good,"exact: weighted plane energy = (d-1)e_{d-1}/e_{d-2} <= 2||A||_F^2/d")
# --- Theorems 4 and 5 against exact L^2, awkward frames included
w={}; n=0
for d in range(2,6):
    for m in range(2*d-1,min(2*d+4,12)):
        for rep in range(3):
            for name,A in frames(m,d):
                f=(A**2).sum(); l=L2(A); n+=1
                if l>thm4(m,d)*f*(1+1e-9): ok(False,f"Theorem 4 {name} {m} {d}")
                w[d]=max(w.get(d,0),l/f/thm4(m,d))
                if m==2*d-1:
                    s=min(np.linalg.svd(A[list(T)],compute_uv=0)[-1]**2 for T in itertools.combinations(range(m),d))
                    if abs(s-l)>1e-9*f or s>pairb(m,d)*f*(1+1e-9): ok(False,f"Theorem 5 {name} {m} {d}")
ok(True,f"Theorem 4 and pair bound hold on {n} frames; largest ratio by d "+str({k:round(float(v),3) for k,v in w.items()}))
# --- the window construction itself: explicit u,v
bad=0
for _ in range(300):
    d=int(r.integers(2,8)); m=int(r.integers(2*d-1,3*d+2)); name,A=list(frames(m,d))[int(r.integers(0,7))]; R=r.permutation(m)[:d-2]
    N=(null_space(A[R]) if d>2 else np.eye(d))[:,:2]; J=np.setdiff1d(np.arange(m),R); y=A[J]@N; E=(y**2).sum(); th=np.arctan2(y[:,1],y[:,0])%pi; o=np.argsort(th); q=len(J); e=m-2*d+1; best=9e9
    for i in range(q):
        W=[o[(i+s)%q] for s in range(e+2)]; a=th[W[0]]; wd=(th[W[-1]]-a)%pi; mid=a+wd/2; u=N@np.array([-math.sin(mid),math.cos(mid)]); rest=np.setdiff1d(np.arange(q),W); v=null_space(A[J[rest]])[:,0]
        best=min(best,np.minimum((A@u)**2,(A@v)**2).sum())
    bad+= best>E*pi**2*(e+1)**2*(e+2)/4/q**3*(1+1e-9)
ok(bad==0,"window construction gives u,v within the stated bound (300 frames)")
ok(abs(pairb(5,2)*2-(3-5**.5)/10)<1e-15,"Theorem 5 on the complement is attained at d=3, m=5: t=(3-sqrt5)/10")
for (d,m) in ((4,7),(5,9),(6,11)):
    Q=np.load(f'data/best_{d}_{m}.npy'); t=L2(Q)/np.linalg.norm(Q,2)**2; ub=pairb(m,m-d)*(m-d); ok(t<=ub,f"best frame found d={d}, m={m}: beta {t**-.5:.2f} >= bound {ub**-.5:.2f}")
# --- constants
ok(abs(kap(2)-(1-4/pi**2))<1e-9 and abs(kap(3)-.5)<1e-9 and abs(kap(4000)-(1-2/pi))<2e-4 and abs(kapC(300)-(1-pi/4))<1e-3,"kappa: 1-4/pi^2, 1/2, limits 1-2/pi and 1-pi/4")
z=r.normal(size=(2,300000,3))+1j*r.normal(size=(2,300000,3)); p=z[...,0]/np.linalg.norm(z,axis=-1); ok(abs(1-1.5*abs(p[0]**2-p[1]**2).mean()-kapC(3))<4e-3,"complex kappa_3 by simulation")
h=np.abs(r.normal(size=2000000)); h2=np.sort(h*h); ok(all(abs(h2[:int(q*2e6)].sum()/2e6-Tq(q))<3e-3 and abs(np.minimum(h2,Tq(q)).mean()-Emin(Tq(q)))<3e-3 for q in (.5,2/3,.8)),"T(q) and E min(T,h^2) by simulation")
# --- Theorems 6 and 8: mean of the actual construction
def unit(k,cx): z=r.normal(size=k)+(1j*r.normal(size=k) if cx else 0); return z/np.linalg.norm(z)
for cx in (0,1):
    for d,m,k in ((6,15,2),(10,30,3)):
        for name,A in frames(m,d):
            if cx: A=A+1j*A[r.permutation(m)]*(name!='zero')
            A=A/np.linalg.norm(A,2); v=[];D=[]
            for _ in range(400):
                p=r.permutation(m); N1=null_space(A[p[:d-k]])[:,:k]; N2=null_space(A[p[d-k:2*(d-k)]])[:,:k]; u=N1@unit(k,cx); q=N2@unit(k,cx); x,y=(u+q)/2,(u-q)/2
                v.append(((abs(A@x)-abs(A@y))**2).sum()); D.append((x.conj()@x+y.conj()@y).real-2*abs(np.vdot(x,y)))
            b=(kapC if cx else kap)(k)*(m-2*d+2*k)/(m-d+k)
            if np.mean(v)>b+4*np.std(v)/20 or np.mean(D)<1-(1/math.sqrt(2*k) if cx else 0)-.03: ok(False,f"Theorem {8 if cx else 6} {name} {d} {m}")
    ok(True,("Theorem 8 (complex)" if cx else "Theorem 6 (real)")+": mean of construction within bound on all frame types")
# --- Theorem 7 at d=300
for c in (3,4):
    A=r.normal(size=(300*c,300)); W,V=np.linalg.eigh(A.T@A); T,val=build(A@V@np.diag(W**-.5),30,r); q=(300*c-540)/(300*c-270); ok(T<=Tq(q)*1.05 and val<=Emin(Tq(q))*1.05,f"Theorem 7 construction, whitened Gaussian d=300, m={c}d: value {val:.4f} (limit {curve(c):.4f}, with k=30 {Emin(Tq(q)):.4f})")
ok([round(curve(c)**-.5,2) for c in (2.5,3,4,6)]==[7.33,4.04,2.65,2.03] and abs(budget(2)-6.178)<1e-2,"curve: beta >= 7.33, 4.04, 2.65, 2.03 at m/d = 2.5, 3, 4, 6; beta<=2 needs m/d >= 6.18")
g=optimize.brentq(lambda c:(c-1)/(c-2)-1.01**2,3,500); ok(abs(g-51.75)<.02,f"within 1% of the floor 1.659 needs m/d >= {g:.1f}")
ok(abs((4/(4-pi)*1.5)**.5-2.644)<1e-3,"complex, m=4d: beta >= 2.64")
f50=min(min(kap(k)*(50+2*k)/(100+k) for k in range(1,51)),1-2/pi)**-.5; ok(abs(f50-2.009)<2e-3,f"explicit finite bound at d=50, m=150: beta >= {f50:.3f}")
print("ALL PASS (general)")

"""Checks the numerical part of proof.md (sections 4-6) and tries to falsify the theorem on random instances.
Run: python -B verify.py   (needs phi_majorant.json and cert.py; about a minute). Exit code 1 on any failure."""
import json,sys,time
import numpy as np
from cert import tables
t0=time.time();ok=True
def check(name,c,info=""):
    global ok;ok&=bool(c);print("PASS" if c else "FAIL",name,info,flush=True)
TARGET=1/0.57
# ---- convex majorant
J=json.load(open("phi_majorant.json"));V=J["values"];st=J["step"]
d=[b-a for a,b in zip(V,V[1:])]
check("majorant is nonincreasing and convex (integer arithmetic)",all(x<=0 for x in d) and all(a<=b for a,b in zip(d,d[1:])))
val=np.array(V)*J["units"];Tn=np.arange(len(V))*st;Tmax=Tn[-1]
phit=lambda T:np.interp(T,Tn,val)
# ---- section 4: two-kill problem, jumps in (0,1)
dm=.01;ms=np.arange(801)*dm;ms[0]=1e-12
psi=np.minimum.accumulate(tables(ms,400,False)[1])     # certified upper bounds; monotone in m
dT=.01;da=.0025;A=np.arange(1602)*da;worst=9
for i in range(int(round(Tmax/dT))):
    T0=i*dT;a=A[A<=T0/2+dT]                              # box T in [T0,T0+dT], closer rate in [a,a+da]
    m=np.maximum(T0-2*(a+da),0)/(1+a+da)
    worst=min(worst,phit(T0+dT)-(psi[np.floor(m/dm+1e-9).astype(int)]/(1+a)**2).max())
check("majorant dominates sup{Psi(a,m): 2a+m=T} on [0,Tmax]",worst>=0 and val[0]>=1,f"min margin {worst:.1e}")
# ---- section 4: one-kill problem, jumps in (0,1/2]
dp=.0005;NP=3200;mp=np.arange(NP+1)*dp;mp[0]=1e-12
ptab=np.minimum.accumulate(np.concatenate([tables(q,400,True)[0] for q in np.array_split(mp,8)]))
def pbar(m): return ptab[np.minimum(np.floor(np.maximum(m,0)/dp+1e-9).astype(int),NP)]
# ---- section 5
cum=np.r_[0,np.cumsum((val[1:]+val[:-1])/2*st)]
def Phi(T):
    T=np.asarray(T,float);i=np.minimum((T/st).astype(int),len(val)-2);x=np.minimum(T,Tmax)-Tn[i]
    return cum[i]+val[i]*x+(val[i+1]-val[i])*x*x/(2*st)+np.maximum(T-Tmax,0)*val[-1]
def kbar(C,yy): return .5*(Phi(C/2+2*yy)-Phi(C/2)+Phi(C+2)-Phi(C+2*yy))
def boxbound(b0,b1,w0,w1):
    A=1.5+np.minimum(w1,b1)/2
    B=(np.minimum(pbar((1-(b1+np.minimum(w1,b1))/2)/b1),1)+kbar(4*(1-b1)/b1,np.minimum(1,(b1-w0)/b1)))/b0
    return np.minimum(A,B)
n=60;b=np.linspace(.4,1,n+1);w=np.linspace(0,1,n+1)
B=np.array([(b[i],b[i+1],w[j],w[j+1]) for i in range(n) for j in range(n) if w[j]<=b[i+1]]).T
done=1.7;tot=0;depth=0
check("branch A alone for beta<=0.4",1.5+.4/2<TARGET)
while B.shape[1] and depth<14 and tot<4e6:
    u=boxbound(*B);tot+=len(u);g=u<=TARGET-1e-4;done=max(done,u[g].max() if g.any() else 0);B=B[:,~g];depth+=1
    if not B.shape[1]: break
    b0,b1,w0,w1=B;bm=(b0+b1)/2;wm=(w0+w1)/2
    B=np.concatenate([np.array(x) for x in ((b0,bm,w0,wm),(b0,bm,wm,w1),(bm,b1,w0,wm),(bm,b1,wm,w1))],1);B=B[:,B[2]<=B[1]]
check("Theta < 1/0.57 for all (beta,w)",B.shape[1]==0,f"boxes {tot}, depth {depth}, largest accepted {done:.5f} vs {TARGET:.5f}")
print("point values at beta=.6,w=.51:",boxbound(.6,.6,.51,.51)," pure grid sup",
      max(boxbound(x,x,np.linspace(0,x,400),np.linspace(0,x,400)).max() for x in np.linspace(.4,1,601)))
# ---- held-out exact falsification test (independent of the bounds above)
def exact(M,N):
    """M[j]=expected number of items of size j/N per perfect bin. Returns theta,p,kappa,beta,w by exact recursion."""
    T=M.sum();u=np.zeros(N);u[0]=1/T
    for x in range(1,N): u[x]=(u[:x][::-1]@M[1:x+1])/T
    h=N//2;S=M[:h+1].copy();L=M.copy();L[:h+1]=0;be=L.sum();s=S.sum();j=np.arange(N+1)
    a1=np.zeros(N);a2=np.zeros(N)                         # time spent by small sum at x with 0 / 1 kills
    for x in range(N):
        k=min(x,h);inc=lambda a:(a[x-k:x][::-1]@S[1:k+1]) if k else 0.
        a1[x]=((x==0)+inc(a1))/(s+be);a2[x]=(be*a1[x]+inc(a2))/(s+be)
    p=be*a1.sum();c=np.r_[0,np.cumsum(a2)]
    kap=be*sum(L[l]/be*c[N-l] for l in range(h+1,N+1)) if be else 0.
    return u.sum(),p,kap,be,(L*(2*j/N-1)).sum()
def rnd(r,N):
    M=np.zeros(N+1);k=r.integers(1,9);al=r.dirichlet(np.ones(k)*r.choice([.3,1,3]))
    for q in al:
        x=N;mode=r.integers(4)
        while x:
            if mode==0: j=int(r.integers(1,x+1))
            elif mode==1: j=min(x,int(np.ceil(N**r.random())))
            elif mode==2: j=x-min(x-1,int(N**r.random()*.5)) if x==N else int(r.integers(1,x+1))
            else: j=min(x,int(r.integers(1,max(2,N//10))))
            M[j]+=q;x-=j
    return M
bad=0;mx=0;idv=0;tight=0
for sd in range(50000,53000):
    r=np.random.default_rng(sd);N=2*int(r.integers(4,60));M=rnd(r,N);th,p,k,be,ww=exact(M,N)
    mx=max(mx,th)
    if be>1e-9:
        idv=max(idv,abs(be*th-p-k))
        C=4*(1-be)/be;pb=pbar(np.array((1-(be+ww)/2)/be-1e-9));kb=kbar(max(C-1e-9,0),min(1,(be-ww)/be+1e-9))
        bad+=(p>pb+1e-9)+(k>kb+1e-9);tight=max(tight,k/kb)
        bad+=th>min(1.5+ww/2,(pb+kb)/be)+1e-9
    else: bad+=th>1.5+1e-9
check("held-out: 3000 random perfect systems, exact theta, p, kappa within bounds",bad==0,f"max theta {mx:.4f}, max kappa/bound {tight:.3f}")
check("identity beta*theta = p + kappa",idv<1e-9,f"max error {idv:.1e}")
# ---- finite random-order simulation as a second method (pairs, geometric gaps)
r=np.random.default_rng(1);y=.5*.55**r.integers(1,25,20000);it=np.r_[y,1-y];cnt=0
for _ in range(3):
    q=0.
    for x in r.permutation(it):
        q+=x
        if q>=1-1e-12: cnt+=1;q=0.
rat=cnt/3/20000;check("simulation: finite list ratio lies in [0.57,1]",.57<=rat<=1,f"{rat:.4f}")
b1=1+float(kbar(0.,0.));check("all bins contain an item > 1/2: Theta <= 5/3",b1<=5/3,f"{b1:.4f}")
print("time",round(time.time()-t0));sys.exit(0 if ok else 1)

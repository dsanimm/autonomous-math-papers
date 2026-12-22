"""Exact checks of the families and a randomised stress test of the 3x3 inequalities. ~1 min, exit 1 on failure."""
import os,sys
for v in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):os.environ[v]="1"
from fractions import Fraction as Q
import numpy as np
bad=0
def ck(name,ok,info=""):
    global bad;bad+=not ok;print("ok  " if ok else "FAIL",name,info)
def mul(A,B):return [[sum(A[i][k]*B[k][j] for k in range(len(B)))for j in range(len(B[0]))]for i in range(len(A))]
def cp(G): # Faddeev-LeVerrier, exact
    n=len(G);M=[[Q(0)]*n for _ in G];c=[Q(1)]
    for k in range(1,n+1):
        M=mul(G,M);M=[[M[i][j]+(c[-1] if i==j else 0)for j in range(n)]for i in range(n)]
        T=mul(G,M);c.append(-sum(T[i][i]for i in range(n))/k)
    return c
gram=lambda A:cp(mul([list(r)for r in zip(*A)],A))
F=lambda A,s=1:[[Q(x)*s for x in r]for r in A]
def P(M,tol=1e-3):
    M=np.array(M,dtype=complex);rho=max(abs(np.linalg.eigvals(M)).max(),0);X=np.eye(len(M));b=1.;arr=[1.]
    for k in range(1,60000):
        X=X@M;s=np.linalg.norm(X,2);b=max(b,s)
        if s<tol:break
    return b
q=Q(3,4)
X=F([[1,2,-3,0],[0,1,1,-2],[0,0,1,2],[0,0,0,1]]);Y=F([[1,2,-1,-2],[0,1,3,0],[0,0,1,2],[0,0,0,1]])
ck("supplied pair Gram polynomial",gram(X)==gram(Y)==[1,-26,182,-250,1])
ck("supplied pair M: charpoly and singular values",cp(F(X,q))==cp(F(Y,q)) and gram(F(X,q))==gram(F(Y,q)))
fl=lambda M,s=1:np.array([[float(x)for x in r]for r in M])*s
px,py=P(fl(X,.75)),P(fl(Y,.75));ck("supplied pair peaks differ",abs(px-14.8375)<1e-3 and abs(py-80.6122)<1e-3,f"{px:.4f} {py:.4f}")
A3=F([[1,0,Q(3,2)],[0,1,0],[0,0,1]]);B3=F([[1,1,Q(1,2)],[0,1,1],[0,0,1]])
ck("3x3 pair Gram polynomial (4,1,1/4)",gram(A3)==gram(B3)==[1,Q(-21,4),Q(21,4),-1])
for r in(.5,.75,.9,.99,.998):
    t=P(fl(B3,r))/P(fl(A3,r));ck(f"3x3 pair r={r} ratio*(1-r)",1/42<=t*(1-r),f"{t*(1-r):.4f}")
def fam(a):
    a=Q(a);b=q
    return F([[1,0,5*a/4,q],[0,1,0,a],[0,0,1,0],[0,0,0,1]]),F([[1,a,a*b,0],[0,1,b,0],[0,0,1,a],[0,0,0,1]])
ck("4x4 family share data at 12 rational a (degree<=4 in a, so identity)",all(gram(fam(a)[0])==gram(fam(a)[1]) for a in [Q(1,7),1,2,3,4,5,6,7,8,9,10,Q(33,2)]))
ck("4x4 (1,4) entry of V^2 = 3a^2/4",all(mul(fam(a)[1],fam(a)[1])[0][3]==q*a*a for a in(1,2,5,9)))
for r in(.1,.5,.9):
    R=[P(fl(fam(a)[1],r))/P(fl(fam(a)[0],r)) for a in(40,400,4000)];ck(f"4x4 ratio grows r={r}",R[0]<R[1]<R[2] and R[2]>100,str([round(x,1)for x in R]))
# Proposition 4
for al in(4.,40.,400.):
    s=2*al**2+al**4/4;p=2**.5*al**2;a=(np.sqrt(s+2*p)+np.sqrt(s-2*p))/2;b=p/a
    A=np.array([[1,al,-al*al/2],[0,1,al],[0,0,1]]);B=np.array([[1,a,0],[0,1,b],[0,0,1]])
    sa,sb=np.linalg.svd(A)[1],np.linalg.svd(B)[1]
    ck(f"Prop 4 alpha={al}",np.allclose(sa[:2],sb[:2],rtol=1e-7) and np.linalg.norm(B@B,2)>=.4*al*np.linalg.norm(A@A,2),f"{np.linalg.norm(B@B,2)/np.linalg.norm(A@A,2):.1f}")
# random 3x3 pairs: A random, B a different matrix with the same |upper|_F and compound norm; Steps 1-5 checked
g=np.random.default_rng(1);n=0;w1=w2=wm=0;okall=True;svw=0
tri=lambda l,a,b,c:np.array([[l[0],a,c],[0,l[1],b],[0,0,l[2]]],dtype=complex)
while n<1500:
    rho=g.choice([0,.3,.6,.9,.97]);l=rho*np.sqrt(g.random(3))*np.exp(2j*np.pi*g.random(3))
    if g.random()<.6: l=rho*np.exp(2j*np.pi*g.random())*(1-g.random(3)*10**g.uniform(-4,0))*np.exp(1j*g.normal(size=3)*10**g.uniform(-4,0))
    l[g.integers(3)]*=1
    if rho>0:l=l/abs(l).max()*rho
    d=[(abs(l[i]-l[j]),i,j)for i,j in((0,1),(0,2),(1,2))];_,i,j=max(d);l=np.array([l[i],l[3-i-j],l[j]])
    a,b,c=10**g.uniform(-3,3,3);c=c*np.exp(2j*np.pi*g.random())
    s=a*a+b*b+abs(c)**2;m2=lambda a,b,c:abs(a*b-l[1]*c)**2+abs(l[0]*b)**2+abs(l[2]*a)**2
    t=m2(a,b,c);c2=np.sqrt(s*g.random()**g.choice([.05,1,5]))*np.exp(2j*np.pi*g.random());R=s-abs(c2)**2
    f=lambda v:m2(np.sqrt(R*v),np.sqrt(R*(1-v)),c2)-t
    vs=np.r_[0,np.geomspace(1e-9,.5,25),1-np.geomspace(.5,1e-9,25)[1:],1];fv=[f(v)for v in vs];hit=[i for i in range(len(vs)-1)if fv[i]*fv[i+1]<0]
    if not hit:continue
    i=g.choice(hit);lo,hi=vs[i],vs[i+1]
    for _ in range(80):
        m=(lo+hi)/2
        if f(m)*fv[i]>0:lo=m
        else:hi=m
    a2,b2=np.sqrt(R*lo),np.sqrt(R*(1-lo));A=tri(l,a,b,c);B=tri(l,a2,b2,c2)
    sa,sb=np.linalg.svd(A)[1],np.linalg.svd(B)[1];svw=max(svw,abs(sa-sb).max()/sa[0])
    pa,pb=P(A,.5),P(B,.5);H=1/(1-rho);S=np.sqrt(s)
    dl=1-rho;eta=max(dl,abs(l[0]-l[2]))
    okall&=a2*b2<=(a*b+3*S)*(1+1e-6) and a*b<=min(3,108*eta**2)*pa*(1+1e-9) and S<=min(3**.5,38*eta)*pa*(1+1e-9)
    okall&=pb<=(1+H*S+min(H*H,2*H/eta)*a2*b2)*(1+1e-9)
    w1=max(w1,pb/pa/H);w2=max(w2,pb/pa/H**2);n+=1
ck("random pairs share singular values",svw<1e-6,f"max rel diff {svw:.1e}")
ck("steps (1)-(4) on 1500 random pairs",bool(okall));ck("Theorem 1 on 1500 random pairs",w1<267 and w2<11,f"max ratio*(1-rho)={w1:.3f}, ratio*(1-rho)^2={w2:.3f}")
print("FAILURES",bad);sys.exit(bad>0)

"""Checks for claim.md. Shares no code with search/. Exits nonzero on failure."""
import itertools, math, sys, os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
from fractions import Fraction as F
import numpy as np, sympy as sp, subprocess
_g=subprocess.Popen([sys.executable,"-B",os.path.join(os.path.dirname(os.path.abspath(__file__)),"verify_general.py")],cwd=os.path.dirname(os.path.abspath(__file__)))  # Theorems 4-8, second process
import atexit; atexit.register(lambda: _g.poll() is None and _g.kill())
def ok(c,msg):
    print(('PASS ' if c else 'FAIL ')+msg,flush=True)
    if not c: sys.exit(1)

# ---------- exact field Q(sqrt5): (a,b) = a+b*sqrt5 ----------
class Q:
    def __init__(s,a,b=0): s.a,s.b=F(a),F(b)
    def c(o): return o if isinstance(o,Q) else Q(o)
    def __add__(s,o): o=Q.c(o); return Q(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return Q(-s.a,-s.b)
    def __sub__(s,o): return s+(-Q.c(o))
    def __rsub__(s,o): return Q.c(o)-s
    def __mul__(s,o): o=Q.c(o); return Q(s.a*o.a+5*s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def sign(s):
        a,b=s.a,s.b
        if a>=0 and b>=0: return int(a>0 or b>0)
        if a<=0 and b<=0: return -1
        d=a*a-5*b*b; return (1 if d>0 else -1)*(1 if a>0 else -1)   # d!=0: sqrt5 irrational
    def __eq__(s,o): return (s-o).sign()==0
    def f(s): return float(s.a)+float(s.b)*5**.5
def det(M):
    n=len(M)
    if n==0: return Q(1)
    r=Q(0)
    for j in range(n): r=r+(M[0][j]*det([row[:j]+row[j+1:] for row in M[1:]]))*(1 if j%2==0 else -1)
    return r
def psd(M): return all(det([[M[i][j] for j in I] for i in I]).sign()>=0 for k in range(1,len(M)+1) for I in itertools.combinations(range(len(M)),k))
def mul(A,B): return [[sum((A[i][k]*B[k][j] for k in range(len(B))),Q(0)) for j in range(len(B))] for i in range(len(A))]
def eqm(A,B): return all(A[i][j]==B[i][j] for i in range(len(A)) for j in range(len(A)))
def tr(A): return sum((A[i][i] for i in range(len(A))),Q(0))

# (3,5): P = I - (2/5)cos(36deg (i-j))
cos36k=[Q(1),Q(F(1,4),F(1,4)),Q(F(-1,4),F(1,4)),Q(F(1,4),F(-1,4)),Q(F(-1,4),F(-1,4))]
P5=[[Q(int(i==j))-F(2,5)*cos36k[abs(i-j)] for j in range(5)] for i in range(5)]
t5=Q(F(3,10),F(-1,10))
# (3,6): P = I/2 + C/(2 sqrt5), C the order-6 Paley conference matrix
def chi(x): x%=5; return 0 if x==0 else (1 if x in(1,4) else -1)
C=[[0 if i==j else (1 if 0 in(i,j) else chi(i-j)) for j in range(6)] for i in range(6)]
P6=[[Q(F(int(i==j),2),F(C[i][j],10)) for j in range(6)] for i in range(6)]
t6=Q(F(1,2),F(-1,10))
for name,P,t in(("(3,5)",P5,t5),("(3,6)",P6,t6)):
    m=len(P)
    ok(eqm(mul(P,P),P) and tr(P)==3 and all(P[i][j]==P[j][i] for i in range(m) for j in range(m)),name+" exact rank-3 projection")
    act=0
    for k in range(m//2+1):
        for S in itertools.combinations(range(m),k):
            R=[[P[i][j] for j in S] for i in S]
            if k<=2:   # lmin(G_S)=0, lmin(G_Sc)=1-lmax(R)
                good=psd([[(1-t)*int(i==j)-R[i][j] for j in range(k)] for i in range(k)])
                if k==2 and det([[(1-t)*int(i==j)-R[i][j] for j in range(2)] for i in range(2)])==0: act+=1
            else:      # value 1-(lmax-lmin); R-I/2 = T/(2 sqrt5), T^2 = 2I + s T => eigenvalues 2s,-s,-s
                T=[[C[i][j] for j in S] for i in S]; s=T[0][1]*T[1][2]*T[0][2]
                T2=[[sum(T[i][l]*T[l][j] for l in range(3)) for j in range(3)] for i in range(3)]
                good=all(T2[i][j]==2*(i==j)+s*T[i][j] for i in range(3) for j in range(3)) and (Q(1)-Q(0,F(3,10))-t).sign()>0
            if not good: ok(False,f"{name} partition {S}")
    ok(True,f"{name} every partition has value >= t={t.f():.12f}, beta={t.f()**-.5:.12f}")
    ok(act==(5 if m==5 else 15),f"{name} active pairs: {act}")
b2=Q(F(5,2),F(1,2)); ok(t6*b2==1 and t5*(b2*b2)==1,"beta(3,6)^2=(5+sqrt5)/2 and beta(3,5)=(5+sqrt5)/2 exactly")

# active eigenvectors span R^3: coefficient vectors u_S with P u_S ~ B z_S ; rank of {P u_S} must be 3
for name,P,m in(("(3,5)",P5,5),("(3,6)",P6,6)):
    rows=[]
    pairs=[(i,(i+1)%5) for i in range(5)] if m==5 else list(itertools.combinations(range(6),2))
    for i,j in pairs:
        s=P[i][j].sign(); rows.append([P[i][l]+P[j][l]*s for l in range(m)])
    r3=any(det([[rows[a][c] for c in cc] for a in rr]).sign()!=0 for rr in itertools.combinations(range(len(rows)),3) for cc in itertools.combinations(range(m),3))
    ok(r3,name+" active eigenvectors with nonzero eigenvalue span R^3")

# ---------- upper-bound algebra ----------
u,m,d=sp.symbols('mu m d',positive=True); s2=sp.symbols('s2')
lhs=(m*u-d)**2-(m*u**2-2*u*d+s2); rhs=d-s2
root=d/m+sp.sqrt(d*(m-d)/(m**2*(m-1)))
ok(sp.simplify(sp.expand((lhs-rhs).subs(u,root)))==0,"pair bound root")
ok(sp.simplify(1-root.subs({m:6,d:3})-(sp.Rational(1,2)-sp.sqrt(5)/10))==0,"pair bound at (3,6) equals t")
x=sp.symbols('x',negative=True); g2=sp.diff(sp.acos(sp.exp(x)),x,2)
ok(sp.simplify(g2+sp.exp(x)/(1-sp.exp(2*x))**sp.Rational(3,2))==0,"arccos(e^u) concave")
r,t=sp.symbols('r t',positive=True); h1=sp.diff(sp.acos(1-t/r),r)
ok(all(abs(float((h1+t/(r*sp.sqrt(2*t*r-t**2))).subs({r:a,t:b})))<1e-12 for a,b in((.4,.07),(1.3,.2),(.09,.08))),"arccos(1-t/r) derivative is -t/(r sqrt(2tr-t^2)), increasing: convex")
a,b,c=sp.symbols('a b c')  # a,b = squared norms, c = cos(theta)
ok(sp.expand((a+b-2*t)**2-(a**2+b**2+2*a*b*c)-(4*(a-t)*(b-t)-2*a*b*(1+c)))==0,"pair value >= t iff cos^2(theta/2) <= (1-t/a)(1-t/b)")

# ---------- numerical attacks from the definition ----------
rng=np.random.default_rng(20261222)
def L2(A):
    m=len(A); v=9.
    for k in range(m//2+1):
        for S in itertools.combinations(range(m),k):
            w=np.zeros(m,bool); w[list(S)]=1
            v=min(v,np.linalg.eigvalsh(A[w].T@A[w])[0]+np.linalg.eigvalsh(A[~w].T@A[~w])[0])
    return v
def ratio(A): return L2(A)/np.linalg.norm(A,2)**2
def factor(P): w,v=np.linalg.eigh(np.array([[e.f() for e in r] for r in P])); return v[:,-3:]
for name,P,t in(("(3,5)",P5,t5.f()),("(3,6)",P6,t6.f())):
    A=factor(P); X,Y=rng.normal(size=(2,200000,3)); num=((abs(X@A.T)-abs(Y@A.T))**2).sum(1); den=np.minimum(((X-Y)**2).sum(1),((X+Y)**2).sum(1))
    ok(abs(ratio(A)-t)<1e-12 and (num/den).min()>=t-1e-12,f"{name} definition-based sampling: min {(num/den).min():.6f} >= {t:.6f}")
    best=0
    for rep in range(6):          # hill climbing over arbitrary (non-tight allowed) frames
        Z=rng.normal(size=A.shape) if rep<3 else A+.05*rng.normal(size=A.shape); f=ratio(Z); s=.3
        for it in range(350):
            W=Z+s*rng.normal(size=A.shape); q=ratio(W)
            if q>f: Z,f=W,q
            else: s=max(s*.98,1e-4)
        best=max(best,f)
    ok(best<=t+1e-12,f"{name} hill climb best {best:.6f} never exceeds {t:.6f}")
bad=0
for _ in range(400):
    dd=int(rng.integers(2,4)); A=rng.normal(size=(int(rng.integers(2*dd-1,8)),dd)); w,v=np.linalg.eigh(A.T@A); bad+=ratio(A@v@np.diag(w**-.5))<ratio(A)-1e-12
ok(bad==0,"whitening never lowers L^2/U^2 (400 random frames)")
# planar step: unique active partition {rows parallel to e1}; shrink those rows, re-whiten, value must rise
n=0
for _ in range(400):
    k=int(rng.integers(2,7)); T=rng.uniform(.05,.3); q,_r=np.linalg.qr(rng.normal(size=(k,2))) if k>1 else (None,None)
    B=np.vstack([[math.sqrt(1-T),0],q@np.diag([math.sqrt(T),1])])
    if abs(ratio(B)-T)>1e-12: continue
    vals=sorted(np.linalg.eigvalsh(B[list(S)].T@B[list(S)])[0]+np.linalg.eigvalsh(np.delete(B,S,0).T@np.delete(B,S,0))[0] for j in range(k+2) for S in itertools.combinations(range(k+1),j))
    if vals[2]<T+1e-3: continue     # each partition is listed twice
    B2=B.copy(); B2[0]*=1-1e-4; w,v=np.linalg.eigh(B2.T@B2); n+=1
    if not ratio(B2@v@np.diag(w**-.5))>T: ok(False,"planar improvement")
ok(n>=20,f"planar improvement step raised the value in all {n} constructed cases")
# ---------- added in the second pass: other routes ----------
# (a) L^2 from the published tight-frame formula 1-max_{x perp y} sum|x.a a.y| = 1-max_sign (lmax-lmin)(sum eps_j a_j a_j^T)/2
for name,P,t in (("(3,5)",P5,t5.f()),("(3,6)",P6,t6.f())):
    A=factor(P); m=len(A); v=min(1-np.ptp(np.linalg.eigvalsh(A.T@(np.array(e)[:,None]*A)))/2 for e in itertools.product((1,-1),repeat=m))
    ok(abs(v-t)<1e-12,name+" sign-pattern formula gives the same value")
# (b) uniqueness at (3,6): normalised C with C^2=5I are exactly the 12 labelled 5-cycles
n=0; E=list(itertools.combinations(range(5),2)); cyc=True
for e in itertools.product((1,-1),repeat=10):
    M=np.zeros((6,6),int); M[0,1:]=M[1:,0]=1
    for (i,j),s in zip(E,e): M[i+1,j+1]=M[j+1,i+1]=s
    if (M@M==5*np.eye(6,dtype=int)).all(): n+=1; G=(M[1:,1:]==1).astype(int); cyc&=(G.sum(0)==2).all() and (np.linalg.matrix_power(G+np.eye(5,dtype=int),4)>0).all()
ok(n==12 and cyc,"order-6 conference matrix unique up to order and signs")
q,Qs,mu=sp.symbols('q Q mu'); ok(sp.expand((mu-q)-(mu-q)**2-q*(Qs-q)-(mu*(1-mu)-q*(Qs-2*mu+1)))==0,"equality case forces equal norms")
# (c) planar pair lemma: random vectors with fixed total never exceed it; the regular configuration attains it
def pm(w): r=np.hypot(*w.T); i,j=np.triu_indices(len(w),1); return ((r[i]+r[j]-np.hypot(*(w[i]+w[j]).T))/2).min()/r.sum()
for m in range(3,9):
    b=(1-math.cos(math.pi/m))/m; th=2*np.pi*np.arange(m)/m; reg=np.c_[np.cos(th),np.sin(th)]
    ok(abs(pm(reg)-b)<1e-13 and max(pm(reg*rng.uniform(.8,1.2,(m,1))+rng.normal(size=(m,2))*rng.choice([.01,.1,1])) for _ in range(3000))<b,f"planar pair lemma m={m}")
# (d) realistic sizes: real Gaussian frames at m=3d, d=3, same seeds as realism.py
r3=np.random.default_rng([1222,3]); S=((np.arange(256)[:,None]>>np.arange(9))&1).astype(float)
def bt(A):
    H=np.einsum('sm,mi,mj->sij',S,A,A); G=A.T@A
    return np.linalg.norm(A,2)/math.sqrt((np.linalg.eigvalsh(H)[:,0]+np.linalg.eigvalsh(G-H)[:,0]).min())
b=[]
for _ in range(300):
    A=r3.normal(size=(9,3)); w,V=np.linalg.eigh(A.T@A); b.append((bt(A),bt(A@V@np.diag(w**-.5)@V.T)))
b=np.array(b); ok(np.allclose([np.median(b[:,0]),np.median(b[:,1]),np.median(b[:,1]/b[:,0])],[7.261106,4.546682,.631802],atol=1e-5),"(3,9) Gaussian medians: beta 7.26, tightened 4.55, ratio 0.632")
# (e) the published d=2 inequality already forces lmin/lmax at m=4 (exact minimum from arXiv:2510.04099)
tm=1/(1+2**.5/2+6**.5/2); ok(abs(2*tm/(1-1/(4*math.sin(math.pi/8)))-1-.967483)<1e-6,"m=4: published bound already forces lmin/lmax >= 0.9674")
ok(_g.wait()==0,"Theorems 4-8 (verify_general.py)")
print("ALL PASS")

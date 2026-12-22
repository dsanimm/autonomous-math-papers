"""Interval-arithmetic check of two families of step-ratio limits of the variable-step BDFk formulas, k=3,4,5.

  classical  S_k: ordinary zero-stability, u_n=v^n-v^{n-1}                      certificates dcert_k.json
  weighted   R_k: Li-Liao Definition 1 / DOC kernels, w_n=(v^n-v^{n-1})/tau_n    certificates cert_k.json

  python -B verify.py                                 k=3,4 completely, k=5 corner completely and boxes by random descent (about 1 minute)
  python -B verify.py --five classical --part 0/2     half of the complete k=5 box cover (run 0/2 and 1/2, in parallel if wanted); same for weighted

Homogeneous recursion for w_n=(v^n-v^{n-1})/tau_n (for u_n replace d_j by d_j r_n r_{n-1}..r_{n-j+1}) :  sum_j d_j w_{n-j}=0,  W_n=(w_n..w_{n-k+2}),  W_n=A(r_n,..,r_{n-k+2})W_{n-1}.
Certificate: V_n=W_n^T P(r_n,..,r_{n-k+3}) W_n.  Checked: P>0 and
   G(x)=P(tail)-A(x)^T P(head) A(x) > 0 for all x in [0,1]^{k-1} except x=(1,..,1),   ratios r=R_k*x.
Nothing is imported from the search code; formulas are rebuilt from Lagrange differentiation.
"""
import sys, json, time, itertools, os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import numpy as np
from flint import arb, arb_mat, ctx, fmpz_mpoly_ctx, fmpq, Ordering
ctx.prec=200; HERE=os.path.dirname(os.path.abspath(__file__))
def need(c,msg):
    if not c: print("FAILED:",msg); sys.exit(1)
# ---------- 1. exact BDFk coefficients ---------------------------------------------------------------------------------
def coefficients(k):
    """polynomials C[0..k-1] in r_n,r_{n-1},.. with d_j/d_0 = (-1)^j C[j]/C[0]; checks positivity and monotonicity exactly"""
    X=fmpz_mpoly_ctx.get(tuple("x%d"%i for i in range(k-1)),Ordering.lex); r=X.gens(); one=X.constant(1)
    red=lambda n,d:(n//n.gcd(d),d//n.gcd(d)) if n!=0 else (n,one)
    add=lambda a,b:red(a[0]*b[1]+b[0]*a[1],a[1]*b[1]); mul=lambda a,b:red(a[0]*b[0],a[1]*b[1])
    tau=[None]*k; tau[k-1]=one
    for j in range(k-2,-1,-1): tau[j]=tau[j+1]*r[j]
    # node distances t_n - t_{n-j}; ell_j'(t_n) of the Lagrange basis; D v^n=sum_j ell_j' v^{n-j}=sum_i w_{n-i} tau_{n-i} (ell_0'+..+ell_i')
    T=[X.constant(0)]
    for j in range(k): T.append(T[-1]+tau[j])
    ell=[]
    for j in range(k+1):
        if j==0:
            s=(X.constant(0),one)
            for m in range(1,k+1): s=add(s,(one,T[m]))
        else:
            s=(-one,T[j])                       # 1/(t_{n-j}-t_n)
            for m in range(1,k+1):
                if m!=j: s=mul(s,red(T[m],T[m]-T[j]))
        ell.append(s)
    tot=(X.constant(0),one); d=[]
    for i in range(k+1):
        tot=add(tot,ell[i])
        if i<k: d.append(mul(tot,(tau[i],one)))
    need(tot[0]==0,"derivative of a constant")
    L=one
    for a in d: L=L*(a[1]//L.gcd(a[1]))
    P=[a[0]*(L//a[1]) for a in d]
    g=P[0]
    for p in P[1:]: g=g.gcd(p)
    P=[p//g for p in P]; s0=1 if int(P[0].leading_coefficient())>0 else -1
    P=[p*(s0*(-1)**j) for j,p in enumerate(P)]
    pos=lambda p:all(int(c)>0 for c in p.coeffs())
    need(all(map(pos,P)),"sign pattern of d_j"); need(int(P[0].to_dict().get((0,)*(k-1),0))>0,"d_0 regular at 0")
    for j in range(1,k):
        for i in range(k-1):
            q=P[j].derivative(i)*P[0]-P[j]*P[0].derivative(i); need(all(int(c)>=0 for c in q.coeffs()),"monotone coefficients")
    return [{tuple(map(int,m)):int(c) for m,c in p.to_dict().items()} for p in P]
def unscaled(C):
    """recursion for u_n = tau_n w_n: coefficient j gains the factor tau_n/tau_{n-j}=r_n..r_{n-j+1} (keeps signs and monotonicity)"""
    return [{tuple(x+(1 if i<j else 0) for i,x in enumerate(e)):c for e,c in D.items()} for j,D in enumerate(C)]
# ---------- 2. critical ratio: characteristic polynomial divisible by z^2-cz+1, everything else inside the unit disc -----
def ap(D,x):
    s=arb(0)
    for e,c in D.items(): s+=c*x**sum(e)
    return s
def dap(D,x):
    s=arb(0)
    for e,c in D.items(): s+=c*sum(e)*x**(sum(e)-1) if sum(e) else 0
    return s
def remainder(C,R,c):
    """char poly z^m + sum (-1)^j C_j/C_0 z^{m-j} divided by z^2-cz+1: quotient q, remainder (u,v), and d/dR,d/dc of remainder"""
    k=len(C); p=[arb(1)]+[(-1)**j*ap(C[j],R)/ap(C[0],R) for j in range(1,k)]
    q=[]; w=list(p)
    for i in range(k-2): t=w[i]; q.append(t); w[i+1]+=c*t; w[i+2]-=t
    return p,q,w[-2],w[-1]
def critical(C,guess):
    R,c=map(arb,guess)
    def F(R,c): return remainder(C,R,c)[2:]
    def J(R,c):
        k=len(C); dp=[arb(0)]+[(-1)**j*(dap(C[j],R)*ap(C[0],R)-ap(C[j],R)*dap(C[0],R))/ap(C[0],R)**2 for j in range(1,k)]
        w=list(dp); dr=None
        for i in range(k-2): t=w[i]; w[i+1]+=c*t; w[i+2]-=t
        p=remainder(C,R,c)[0]; v=list(p); dv=[arb(0)]*k
        for i in range(k-2): t,dt=v[i],dv[i]; dv[i+1]+=t+c*dt; dv[i+2]-=dt; v[i+1]+=c*t; v[i+2]-=t
        return w[-2],dv[-2],w[-1],dv[-1]
    mid=lambda x:arb(x.mid())
    for _ in range(9):
        f,g=F(R,c); a,b,e,d=J(R,c); D=a*d-b*e; R,c=mid(R-(d*f-b*g)/D),mid(c-(a*g-e*f)/D)
    rad=arb(0,2.0**-120); X,Y=R+rad,c+rad; f,g=F(R,c); a,b,e,d=J(X,Y); D=a*d-b*e           # interval Newton
    NX,NY=R-(d*f-b*g)/D,c-(a*g-e*f)/D; need(X.contains_interior(NX) and Y.contains_interior(NY),"interval Newton for R_k"); return NX,NY
def corner_matrices(cert,C,R,c):
    k=cert["k"]; m=k-1; q=remainder(C,R,c)[1]
    Y=arb_mat([[q[i] if i<m-1 else 0 for i in range(m)],[0]+[q[i] for i in range(m-1)]]); J=arb_mat([[1,-c/2],[-c/2,1]])
    P=Y.transpose()*J*Y*arb(cert["kappa"]); C2=None
    if m>2:
        Z=arb_mat([[{0:1,1:-c,2:1}.get(j-i,0) for j in range(m)] for i in range(m-2)]); B=arb_mat([[arb(x) for x in y] for y in cert["B"]]); P=P+Z.transpose()*B*Z
        Cq=arb_mat([[-q[1+j] for j in range(m-2)]]+[[1 if j==i else 0 for j in range(m-2)] for i in range(m-3)])
        need(pd(B) and pd(B-Cq.transpose()*B*Cq),"remaining roots strictly inside the disc")      # Lyapunov
    need(bool(abs(c)<2),"critical pair on the unit circle"); return P
def pd(M):
    n=M.nrows(); A=[[M[i,j] for j in range(n)] for i in range(n)]
    for i in range(n):
        if not bool(A[i][i]>0): return False
        for a in range(i+1,n):
            f=A[a][i]/A[i][i]
            for b in range(i+1,n): A[a][b]-=f*A[i][b]
    return True
# ---------- 3. corner cube [1-eta,1]^{k-1} ------------------------------------------------------------------------------
def up(x): return arb(x.abs_upper())
def fro(M):
    s=arb(0)
    for i in range(M.nrows()):
        for j in range(M.ncols()): s+=M[i,j]**2
    return up(s.sqrt())
def eigmin(M):
    """rigorous lower bound of lambda_min of a symmetric arb matrix, by bisection on pd(M-t)"""
    n=M.nrows(); I=lambda t:arb_mat([[t if i==j else 0 for j in range(n)] for i in range(n)]); hi=fro(M)+1; lo=-hi
    for _ in range(60):
        t=arb(((lo+hi)/2).mid()); 
        if pd(M-I(t)): lo=t
        else: hi=t
    return lo
def corner(cert,C,R,c,eta):
    k=cert["k"]; m=k-1; q=k-2; nn=len(cert["nodes"]); h=1-arb(cert["nodes"][-2]); T=lambda X:X.transpose()
    Ps=corner_matrices(cert,C,R,c); Pn=[arb_mat([[arb(x) for x in y] for y in p]) for p in cert["P"]]+[Ps]; N=len(Pn)
    at=lambda b:Pn[N-1-sum(bi*nn**(q-1-i) for i,bi in enumerate(b))]
    # A(x)=M-E, E=e1 eps^T; eps_i=sum_j s_j*slope, slope enclosed on the cube through monotonicity-free arb evaluation
    xs=R*(1-arb(eta)/2+arb(0,eta/2)); hull=[xs]*m
    def pv(D,x,i=None):
        s=arb(0)
        for e,co in D.items():
            t=arb(co)
            for a in range(m):
                p=e[a]-(1 if a==i else 0)
                if p<0: t=arb(0); break
                t*=x[a]**p
            s+=t*(e[i] if i is not None else 1)
        return s
    def grad(x):
        d0=pv(C[0],x); return [[-(-1)**(i)*(pv(C[i],x,j)*d0-pv(C[i],x)*pv(C[0],x,j))/d0**2*R for j in range(m)] for i in range(1,k)]
    g0=grad([R]*m); gh=grad(hull); a=[-(-1)**i*ap(C[i],R)/ap(C[0],R) for i in range(1,k)]
    nv=lambda v:up(sum((x*x for x in v),arb(0)).sqrt()); mx=lambda L:max(L,key=lambda x:float(x.mid()+x.rad()))
    W=mx([nv([up(gh[i][j]-g0[i][j]) for i in range(m)]) for j in range(m)]); g=mx([nv([up(gh[i][j]) for i in range(m)]) for j in range(m)])
    M=arb_mat([a]+[[1 if j==i else 0 for j in range(m)] for i in range(m-1)]); e=lambda i:[1 if a==i else 0 for a in range(q)]
    D=[(Ps-at(e(i)))*(1/h) for i in range(q)]; G0=Ps-T(M)*Ps*M
    U=arb_mat([[1,0]]+[[0,1]]+[[0,0]]*(m-2)) if m==2 else None
    if m>2:   # right invariant plane of the critical pair: sequences w_j with w_{j}=c w_{j+1}-w_{j+2} (time runs backwards)
        cols=[[arb(1),arb(0)],[arb(0),arb(1)]]
        for _ in range(m-2): cols.append([c*cols[-1][0]-cols[-2][0],c*cols[-1][1]-cols[-2][1]])
        full=arb_mat([[cols[i][0],cols[i][1]]+[1 if i==j+2 else 0 for j in range(m-2)] for i in range(m)])
        O=[]                                         # Gram-Schmidt
        for j in range(m):
            v=[full[i,j] for i in range(m)]
            for u in O:
                s=sum((x*y for x,y in zip(u,v)),arb(0)); v=[x-s*y for x,y in zip(v,u)]
            n=sum((x*x for x in v),arb(0)).sqrt(); O.append([x/n for x in v])
        U=arb_mat([[O[j][i] for j in range(2)] for i in range(m)]); V=arb_mat([[O[j][i] for j in range(2,m)] for i in range(m)])
        need(all((G0*U)[i,j].contains(0) and float((G0*U)[i,j].rad())<1e-25 for i in range(m) for j in range(2)),"G=0 on the plane")
    else: need(all(G0[i,j].contains(0) for i in range(2) for j in range(2)),"G=0 at corner")
    Gam=[]
    for j in range(m):
        E=arb_mat([[g0[i][j] for i in range(m)]]+[[0]*m]*(m-1)); X=T(E)*Ps*M; X=X+T(X)
        if j>=1: X=X-D[j-1]
        if j<q: X=X+T(M)*D[j]*M
        Gam.append(X)
    lo=lambda L:min(L,key=lambda x:float(x.mid())); tc=lo([eigmin(T(U)*X*U) for X in Gam]); S=m*arb(eta)
    b=mx([fro(T(U)*X*V) for X in Gam]) if m>2 else arb(0); cc=mx([fro(T(V)*X*V) for X in Gam]) if m>2 else arb(0); d0=eigmin(T(V)*G0*V) if m>2 else arb(1)
    dm=mx([fro(x) for x in D]); nM,nP=fro(M),fro(Ps); rP=arb(0)
    for bb in itertools.product((0,1),repeat=q):
        if sum(bb)>=2:
            X=None
            for z in itertools.product(*[(0,1) if x else (0,) for x in bb]): t=at(z)*((-1)**sum(z)); X=t if X is None else X+t
            rP+=fro(X)/h**sum(bb)*S**(sum(bb)-2)
    # G(x)=G0+sum s_j Gam_j+Rem, |Rem|<=r*S(x), S(x)=sum s_j<=S
    r=2*nM*nP*W+S*(rP+rP*nM**2+2*nM*g*(dm+rP*S)+g**2*(nP+dm*S+rP*S**2))
    need(bool(tc-r>0) and bool(d0-(cc+r)*S>0) and bool((tc-r)*(d0-(cc+r)*S)-S*(b+r)**2>0),"corner cube")
    for i in range(N): need(pd(Pn[i]),"P positive definite at the nodes (hence everywhere)")
    return Ps,float(tc.mid()),float(r.mid())
# ---------- 4. vectorised outward-rounded intervals ------------------------------------------------------------------------
dn=lambda x:np.nextafter(x,-np.inf); upw=lambda x:np.nextafter(x,np.inf)
class IV:
    __slots__=("l","h"); __array_priority__=1000
    def __init__(s,l,h=None): s.l=np.asarray(l,float); s.h=s.l if h is None else np.asarray(h,float)
    def __add__(a,b): b=iv(b); return IV(dn(a.l+b.l),upw(a.h+b.h))
    __radd__=__add__
    def __neg__(a): return IV(-a.h,-a.l)
    def __sub__(a,b): b=iv(b); return IV(dn(a.l-b.h),upw(a.h-b.l))
    def __rsub__(a,b): return iv(b)-a
    def __mul__(a,b):
        b=iv(b); p=(a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h); return IV(dn(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3]))),upw(np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3]))))
    __rmul__=__mul__
    def inv(a): assert (a.l>0).all(); return IV(dn(1/a.h),upw(1/a.l))
    def __truediv__(a,b): return a*iv(b).inv()
    def __getitem__(a,i): return IV(a.l[i],a.h[i])
    def mag(a): return np.maximum(abs(a.l),abs(a.h))
    def hull(a,b): return IV(np.minimum(a.l,b.l),np.maximum(a.h,b.h))
iv=lambda x:x if isinstance(x,IV) else IV(x)
def isum(L):
    s=iv(L[0])
    for x in L[1:]: s=s+x
    return s
class Poly:
    """nonnegative-coefficient polynomial and derivatives; nested evaluation; argument IV with 0<=l"""
    def __init__(s,D,m): s.m=m; s.D=D
    def d(s,i,o):
        E={}
        for e,c in s.D.items():
            if e[i]>=o:
                f=c*(e[i] if o==1 else e[i]*(e[i]-1)); t=list(e); t[i]-=o
                if f: E[tuple(t)]=f
        return Poly(E,s.m)
class PolySet:
    """many nonnegative-coefficient polynomials evaluated together (monomials split into two halves)"""
    def __init__(s,L,m):
        s.h=h=(m+1)//2; mon={e for D in L for e in D}; s.A=sorted({e[:h] for e in mon}); s.B=sorted({e[h:] for e in mon}); s.N=len(L)
        ia={e:i for i,e in enumerate(s.A)}; ib={e:i for i,e in enumerate(s.B)}; M=np.zeros((len(s.A),s.N,len(s.B)))
        for z,D in enumerate(L):
            for e,c in D.items(): assert 0<c<2**53; M[ia[e[:h]],z,ib[e[h:]]]=c
        s.M=M.reshape(len(s.A),-1); s.gam=(M.size+20*m)*2.3e-16          # (1+u)^N bound: every term is >=0, so all errors are relative
    def __call__(s,pw,n):
        """IV array (n,N): exact range at the interval point pw (lower end of every power -> lower bound, upper -> upper)"""
        def one(side):
            X=np.ones((n,len(s.A))); Y=np.ones((n,len(s.B)))
            for a in range(s.h): X*=getattr(pw[a],side)[:,[e[a] for e in s.A]]
            for a in range(len(s.B[0])): Y*=getattr(pw[s.h+a],side)[:,[e[a] for e in s.B]]
            return np.einsum("nzb,nb->nz",(X@s.M).reshape(n,s.N,-1),Y)
        return IV(one("l")*(1-s.gam),one("h")*(1+s.gam))
def powers(x,deg):
    """x: IV (n,m) nonneg -> list over variables of IV (n,deg+1)"""
    out=[]
    for a in range(x.l.shape[1]):
        l=[np.ones(len(x.l))]; h=[np.ones(len(x.l))]
        for _ in range(deg): l.append(dn(l[-1]*x.l[:,a])); h.append(upw(h[-1]*x.h[:,a]))
        out.append(IV(np.maximum(0,np.array(l).T),np.array(h).T))
    return out
class Family:
    def __init__(s,cert,C,R,Ps):
        s.k=cert["k"]; s.m=s.k-1; s.q=s.k-2; s.nd=np.array(cert["nodes"]); f=lambda x:(dn(float(x.mid()-x.rad())),upw(float(x.mid()+x.rad())))
        s.R=IV(*f(R)); P=np.array(cert["P"]); c=np.array([[f(Ps[i,j]) for j in range(s.m)] for i in range(s.m)])
        s.P=IV(np.concatenate([P,c[None,:,:,0]]),np.concatenate([P,c[None,:,:,1]])); s.deg=max(max(e) for D in C for e in D)
        s.V=PolySet(C,s.m); s.J=PolySet(C+[Poly(D,s.m).d(i,o).D for o in (1,2) for i in range(s.m) for D in C],s.m)   # index: j | k*(1+i+m*(o-1))+j
        s.sg=[1.,-1.,1.,-1.,1.]
    def a_at(s,x):
        """first row of A at points x (n,m) (float, exact) -> list of IV"""
        pw=powers(IV(x)*s.R,s.deg); n=len(x); V=s.V(pw,n); return [V[:,j]/V[:,0]*s.sg[j-1] for j in range(1,s.k)]
    def ranges(s,x0,x1):
        """enclosures of a_i, da_i/dx_j, d2a_i/dx_j^2 over the box, using monotonicity of |a_i| and nonneg derivative numerators"""
        n=len(x0); lo=powers(IV(x0)*s.R,s.deg); hi=powers(IV(x1)*s.R,s.deg); Jl,Jh=s.J(lo,n),s.J(hi,n); ix=lambda o,i,j:s.k*(1+i+s.m*(o-1))+j; H=lambda z:Jl[:,z].hull(Jh[:,z])
        L0=[Jl[:,j] for j in range(s.k)]; L1=[Jh[:,j] for j in range(s.k)]; D=L0[0].hull(L1[0]); Dl,Dh=L0[0],L1[0]
        a=[(L0[i]/Dl).hull(L1[i]/Dh) for i in range(1,s.k)]; g=[[None]*s.m for _ in a]; h=[[None]*s.m for _ in a]
        for j in range(s.m):
            d1l,d1h=Jl[:,ix(1,j,0)],Jh[:,ix(1,j,0)]; q1=(d1l/Dh).hull(d1h/Dl); q2=H(ix(2,j,0))/D
            for i in range(1,s.k):
                nl,nh=Jl[:,ix(1,j,i)],Jh[:,ix(1,j,i)]
                gl=(nl*Dl-L0[i]*d1l)/(Dh*Dh); gh=(nh*Dh-L1[i]*d1h)/(Dl*Dl); G=IV(np.maximum(0,gl.l),gh.h)
                h[i-1][j]=(H(ix(2,j,i))/D-q2*a[i-1]-2*q1*G)*s.R*s.R*s.sg[i-1]; g[i-1][j]=G*s.R*s.sg[i-1]
        return [a[i]*s.sg[i] for i in range(s.m)],g,h
    def Pat(s,y,mid):
        """P at points y (n,q) inside the cell containing mid -> IV (n,m,m): multilinear combination of the 2^q cell nodes"""
        n=len(y); nn=len(s.nd); wl=[]; ij=[]
        for a in range(s.q):
            j=np.clip(np.searchsorted(s.nd,mid[:,a],side="right")-1,0,nn-2); w=(IV(y[:,a])-s.nd[j])/(s.nd[j+1]-s.nd[j]); w=IV(np.maximum(0,w.l),w.h)
            w1=1-w; wl.append((IV(np.maximum(0,w1.l),w1.h),w)); ij.append(j)
        lo=np.zeros((n,s.m,s.m)); hi=np.zeros((n,s.m,s.m))
        for z in itertools.product((0,1),repeat=s.q):
            wa=np.ones(n); wb=np.ones(n); idx=np.zeros(n,int)
            for a in range(s.q): w=wl[a][z[a]]; wa=np.maximum(0,dn(wa*w.l)); wb=upw(wb*w.h); idx=idx*nn+ij[a]+z[a]
            pl,ph=s.P.l[idx],s.P.h[idx]; wa,wb=wa[:,None,None],wb[:,None,None]
            lo=dn(lo+dn(np.minimum(wa*pl,wb*pl))); hi=upw(hi+upw(np.maximum(wa*ph,wb*ph)))        # weights >= 0
        return IV(lo,hi)
    def check(s,x0,x1):
        """True where G>0 is proved on the box. G(x) >= multilinear interpolant of vertex values - sum_j h_j^2/2 sup(d_jj G)^+"""
        m,q,n=s.m,s.q,len(x0); mid=(x0+x1)/2; a,g,h=s.ranges(x0,x1); corners=list(itertools.product((0,1),repeat=q))
        Ph={b:s.Pat(np.where(np.array(b)==1,x1[:,:q],x0[:,:q]),mid[:,:q]) for b in corners}; Pt={b:s.Pat(np.where(np.array(b)==1,x1[:,1:],x0[:,1:]),mid[:,1:]) for b in corners}
        row=lambda P:[P[:,0,j] for j in range(m)]; H=[None]*m
        for j in range(m):
            X=None
            for b in corners: X=Ph[b][:,0,j] if X is None else X.hull(Ph[b][:,0,j])
            H[j]=X
        p=[H[0]*a[j]+(H[j+1] if j+1<m else 0) for j in range(m)]                  # row 1 of P_head A over the box
        Loss=[[IV(np.zeros(n)) for _ in range(m)] for _ in range(m)]; con=np.zeros((n,m))
        for j in range(m):
            gj=[g[i][j] for i in range(m)]; hj=[h[i][j] for i in range(m)]; hw=(IV(x1[:,j])-x0[:,j])/2; f=hw*hw*0.5
            y=[H[0]*gj[i]*0.5 for i in range(m)]
            if j<q:
                D=None
                for b in corners:
                    if b[j]==0:
                        b1=b[:j]+(1,)+b[j+1:]; t=[(Ph[b1][:,0,i]-Ph[b][:,0,i])/(IV(x1[:,j])-x0[:,j]) for i in range(m)]; D=t if D is None else [u.hull(v) for u,v in zip(D,t)]
                y=[y[i]+D[0]*a[i]+(D[i+1] if i+1<m else 0) for i in range(m)]
            # -d_jj G = h p^T+p h^T + 2(g y^T+y g^T);  -(u v^T+v u^T) <= 1/2 (bu-v/b)(bu-v/b)^T + radius terms
            tr=np.zeros(n)
            for u,v,fac in ((hj,p,1.),(gj,y,2.)):
                uc=np.array([(x.l+x.h)/2 for x in u]).T; vc=np.array([(x.l+x.h)/2 for x in v]).T
                ur=np.array([upw(np.maximum(x.h-uc[:,i],uc[:,i]-x.l)) for i,x in enumerate(u)]).T; vr=np.array([upw(np.maximum(x.h-vc[:,i],vc[:,i]-x.l)) for i,x in enumerate(v)]).T
                nn2=lambda z:np.sqrt((z*z).sum(1))*(1+1e-14)+1e-300
                b=np.sqrt((nn2(vc)+1e-12)/(nn2(uc)+1e-12)); z=[IV(uc[:,i])*b-IV(vc[:,i])/b for i in range(m)]
                rad=2*(nn2(uc)*nn2(vr)+nn2(ur)*nn2(vc)+nn2(ur)*nn2(vr))*(1+1e-13)
                for i in range(m):
                    for l in range(i,m): Loss[i][l]=Loss[i][l]+z[i]*z[l]*f*(fac/2)
                    Loss[i][i]=Loss[i][i]+IV(rad)*f*fac
                tr+=fac*(rad+sum(x.mag()**2 for x in z)/2)
            con[:,j]=tr*f.h
        ok=np.ones(n,bool)
        for v in itertools.product((0,1),repeat=m):
            idx=np.nonzero(ok)[0]
            if not len(idx): break
            A=s.a_at(np.where(np.array(v)==1,x1[idx],x0[idx])); P=Ph[v[:q]][idx]; Q=Pt[v[1:]][idx]
            PA0=[P[:,0,0]*A[j]+(P[:,0,j+1] if j+1<m else 0) for j in range(m)]              # (P A)_{1j}
            S=[[None]*m for _ in range(m)]
            for i in range(m):
                for j in range(i,m):
                    t=A[i]*PA0[j]
                    if i+1<m: t=t+P[:,i+1,0]*A[j]+(P[:,i+1,j+1] if j+1<m else 0)
                    S[i][j]=Q[:,i,j]-t-Loss[i][j][idx]
            good=np.ones(len(idx),bool)
            for i in range(m):                                                                 # interval LDL^T
                good&=S[i][i].l>0; piv=IV(np.where(S[i][i].l>0,S[i][i].l,1.),np.where(S[i][i].l>0,S[i][i].h,1.))
                for a_ in range(i+1,m):
                    f_=S[i][a_]/piv
                    for b_ in range(a_,m): S[a_][b_]=S[a_][b_]-f_*S[i][b_]
            ok[idx]=good
        return ok,con
def cover(F,eta,limit,cap=3000,log=False,part=(0,1)):
    m=F.m; nd=list(F.nd); e=[(nd[i],nd[i+1]) for i in range(len(nd)-1)]; e[-1:]=[(e[-1][0],1-eta),(1-eta,1.0)]
    B=[b for b in itertools.product(e,repeat=m) if not all(z[0]==1-eta for z in b)]; B=np.array(B)[part[0]::part[1]]; x0,x1=B[...,0],B[...,1]; t0=time.time(); leaves=tests=0; nxt=60; done=0.
    while len(x0):
        z=min(cap,len(x0)); a,b=x0[-z:],x1[-z:]; x0,x1=x0[:-z],x1[:-z]; ok,con=F.check(a,b); tests+=z; leaves+=int(ok.sum()); done+=np.prod(b[ok]-a[ok],1).sum()
        a,b,con=a[~ok],b[~ok],con[~ok]; j=con.argmax(1); i=np.arange(len(j)); mid=(a[i,j]+b[i,j])/2; need(bool(((mid>a[i,j])&(mid<b[i,j])).all()),"box became too small")
        b1=b.copy(); b1[i,j]=mid; a1=a.copy(); a1[i,j]=mid; x0=np.vstack([x0,a,a1]); x1=np.vstack([x1,b1,b])
        if log and time.time()-t0>nxt: print("   ",leaves,"leaves, open",len(x0),"volume done",round(done,5),round(time.time()-t0),"s",flush=True); nxt+=60
        need(time.time()-t0<limit,"time limit in box cover (not a disproof)")
    return leaves,tests,round(time.time()-t0,1)
# ---------- 5. main --------------------------------------------------------------------------------------------------------
FAM={"weighted":dict(file="cert_%d.json",name="R",guess={3:(3.44,1.6),4:(1.544,.94),5:(1.2,.55)},eta={3:2.0**-15,4:2.0**-17,5:2.0**-21}),
     "classical":dict(file="dcert_%d.json",name="S",guess={3:(1.618,1.),4:(1.28,.6),5:(1.127,.3)},eta={3:2.0**-12,4:2.0**-17,5:2.0**-21})}
GUESS=FAM["weighted"]["guess"]; ETA=FAM["weighted"]["eta"]
POLY={("weighted",3):[1,-2,-4,-3,-1],("weighted",4):[1,1,-1,-4,0,17,23,16,-22,-63,-93,-94,-72,-43,-19,-6,-1],
      ("classical",3):[1,-1,-1],("classical",4):[1,0,-2,-1,1,-1,0,5,4,3,-3,-6,-6,-4,-1],
      ("classical",5):[1,0,-2,-2,-1,5,3,-3,-1,1,7,1,-13,-7,-6,1,8,5,8,11,20,11,-7,-32,-43,-40,-17,12,31,36,28,16,6,1]}
def minimal_polynomial(kind,k,R):
    """the enclosed limit is consistent with being a root of the integer polynomial (derived by a resultant)"""
    if (kind,k) not in POLY: return
    s=arb(0)
    for c in POLY[kind,k]: s=s*R+c
    need(s.contains(0) and float(s.rad())<1e-20,"polynomial of the limit")
def crossing(C,R,c):
    """|critical root| increases strictly through 1 as the constant ratio passes R_k: product of critical pair = root modulus^2"""
    k=len(C); h=arb(2)**-60
    # quadratic factor z^2-cz+e: differentiate remainder of division w.r.t. (R,c,e); solve de/dR
    def rem(Rx,cx,e):
        w=[arb(1)]+[(-1)**j*ap(C[j],Rx)/ap(C[0],Rx) for j in range(1,k)]
        for i in range(k-2): t=w[i]; w[i+1]+=cx*t; w[i+2]-=e*t
        return w[-2],w[-1]
    one=arb(1); f=rem(R,c,one); ds=[]
    for v in ((R+h,c,one),(R,c+h,one),(R,c,one+h)): g=rem(*v); ds.append(((g[0]-f[0])/h,(g[1]-f[1])/h))
    (fr,gr),(fc,gc),(fe,ge)=ds; return -(fr*gc-gr*fc)/(fe*gc-ge*fc)      # finite differences: O(2^-60) error, sign only
def prepare(kind,k):
    f=FAM[kind]; cert=json.load(open(os.path.join(HERE,f["file"]%k))); need(cert["k"]==k,"certificate order"); C=coefficients(k); C=unscaled(C) if kind=="classical" else C
    R,c=critical(C,f["guess"][k]); Ps,tc,r=corner(cert,C,R,c,f["eta"][k]); s=float(crossing(C,R,c).mid()); need(s>1e-3,"instability just above the limit")
    print("%-9s k=%d  %s_%d=%s  corner proved (%.4f > %.4f), d|z|^2/dr=%.3f"%(kind,k,f["name"],k,R.str(18,radius=False),tc,r,s),flush=True)
    minimal_polynomial(kind,k,R); return Family(cert,C,R,Ps),f["eta"][k]
def main():
    a=sys.argv
    if "--five" in a:
        kind=a[a.index("--five")+1]; p=tuple(map(int,a[a.index("--part")+1].split("/"))) if "--part" in a else (0,1)
        F,eta=prepare(kind,5); print("PART %d/%d PROVED: leaves %d, tests %d, %.1f s"%(p+cover(F,eta,7200,log=True,part=p)),flush=True); return
    for kind in ("classical","weighted"):
        for k in (3,4,5):
            F,eta=prepare(kind,k)
            if k<5: print("     box cover proved: leaves %d, tests %d, %.1f s"%cover(F,eta,600),flush=True); continue
            # random descents only: every visited leaf must be provable
            rng=np.random.default_rng(1); m=k-1; n=1500; e=np.array([(0,.5),(.5,1-eta),(1-eta,1.)]); i=rng.integers(3,size=(n,m)); i[(i==2).all(1),0]=0
            x,y=e[i][...,0].copy(),e[i][...,1].copy(); act=np.arange(n); it=0
            while len(act):
                ok,con=F.check(x[act],y[act]); act=act[~ok]; con=con[~ok]; j=con.argmax(1); mid=(x[act,j]+y[act,j])/2; s_=rng.random(len(act))<.5; y[act[s_],j[s_]]=mid[s_]; x[act[~s_],j[~s_]]=mid[~s_]; it+=1; need(it<200,"random descent")
            print("     box cover sampled: %d random descents all ended in proved boxes (complete cover: --five)"%n,flush=True)
    print("ALL CHECKS PASSED")
if __name__=="__main__": main()

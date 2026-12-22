"""Exact (rational) check of the certificates cert_*.json; no code shared with the search (spl.py).
phi is a C^1 piecewise biquadratic function given by uniform B-spline coefficients on a grid of step h, equal to
c*xi+rho(zeta) outside the box. On each cell the derivatives are expanded in Bernstein form; bounds on the control points
bound the whole cell.  Then the hand-made construction and the 1-D bound are tested in ball/interval or random form."""
import json,glob,sys,math,random
from fractions import Fraction as F
ok=True
def need(c,msg):
    global ok
    if not c: ok=False;print('FAIL',msg)
def isqrt_up(x,k=10**12):           # rational upper bound for sqrt
    n=x*k*k;m=math.isqrt(n.numerator//n.denominator)+1;return F(m,k)
def cert(fn):
    J=json.load(open(fn));g=F(J['gamma']);h=F(J['h']);xl,xr,zl,zr=map(F,J['box']);c=F(J['c']);q=J['den']
    nx=int((xr-xl)/h);nz=int((zr-zl)/h);N,M=nx+2,nz+2;r=[F(v,q) for v in J['rho']];th=J['theta']
    need(len(r)==M and len(th)==nx*nz,'shape')
    need(r[1]-r[0]==r[2]-r[1]<0 and r[M-1]-r[M-2]==r[M-2]-r[M-3]>0,'rho affine at both ends, slopes -,+')
    C=[[F(J['inner'][i-2][j-2],q) if 2<=i<N-2 and 2<=j<M-2 else c*(xl+(F(2*i-1,2))*h)+r[j] for j in range(M)] for i in range(N)]
    lam2=None;H=F(0)
    for j in range(M-2): H=max(H,abs(r[j]-2*r[j+1]+r[j+2])/h**2)      # exterior curvature
    B=((F(1,2),F(1,2),0),(0,1,0),(0,F(1,2),F(1,2)))
    for i in range(nx):
        for j in range(nz):
            b=[[sum(B[a][s]*B[e][t]*C[i+s][j+t] for s in range(3) for t in range(3) if B[a][s] and B[e][t]) for e in range(3)] for a in range(3)]
            el=lambda u,v:(u,(u+v)/2,v)
            gx=[[None]*3 for _ in range(3)];gz=[[None]*3 for _ in range(3)];xx=[0]*3;zz=[0]*3
            for e in range(3):
                k=el(2*(b[1][e]-b[0][e])/h,2*(b[2][e]-b[1][e])/h)
                for a in range(3):gx[a][e]=k[a]
                xx[e]=2*(b[0][e]-2*b[1][e]+b[2][e])/h**2
            for a in range(3):
                k=el(2*(b[a][1]-b[a][0])/h,2*(b[a][2]-b[a][1])/h)
                for e in range(3):gz[a][e]=k[e]
                zz[a]=2*(b[a][0]-2*b[a][1]+b[a][2])/h**2
            m=[[4*(b[a+1][e+1]-b[a][e+1]-b[a+1][e]+b[a][e])/h**2 for e in range(2)] for a in range(2)]
            up=[el(m[a][0],m[a][1]) for a in range(2)];xz=[[el(up[0][e],up[1][e])[a] for e in range(3)] for a in range(3)]
            t=th[i*nz+j];d=(F(round(math.cos(t)*10**6),10**6),F(round(math.sin(t)*10**6),10**6))
            lo=min(d[0]*gx[a][e]+d[1]*gz[a][e] for a in range(3) for e in range(3));need(lo>0,'direction')
            l2=lo*lo/(d[0]**2+d[1]**2);lam2=l2 if lam2 is None else min(lam2,l2)
            for a in range(3):
                for e in range(3):
                    s=abs(xx[e]+zz[a])/2;w=((xx[e]-zz[a])/2)**2+xz[a][e]**2
                    if s+F(math.sqrt(w))+F(1,10**9)>H:H=s+isqrt_up(w)
    lam2=min(lam2,c*c)
    def ev(x,z):
        i=min((x-xl)//h,nx-1);j=min((z-zl)//h,nz-1);u=(x-xl)/h-i;v=(z-zl)/h-j
        W=lambda u:((1-u)**2/2,F(1,2)+u-u*u,u*u/2);D=lambda u:((u-1)/h,(1-2*u)/h,u/h)
        S=lambda p,o:sum(p[s]*o[t]*C[i+s][j+t] for s in range(3) for t in range(3));return S(W(u),W(v)),S(D(u),W(v)),S(W(u),D(v))
    f0,a,b=ev(F(0),F(0));y=(-g*a,-g*b);need(xl<y[0]<xr and zl<y[1]<zr,'y in box');fy=ev(*y)[0]-f0
    need(H<1,'Hessian norm <1 (%s)'%float(H));need(fy<0,'sign')
    V=g+fy/lam2                    # after phi -> phi(lam z)/lam^2 : gradient >=1
    print('%s gamma=%s  max|Hess|<=%.6f  min|grad|>=%.6f  certified V(gamma)>=%.5f  (rate coefficient 2(gamma-V)=%.4f, strongly convex %.2f, paper upper bound %.4f)'%(fn,g,H,math.sqrt(lam2),V,2*(g-V),2*g,g*(3-g)))
    need(V>0,'gain positive');return g,V
if __name__=="__main__":
    L=sorted(cert(f) for f in sorted(glob.glob('cert_*.json')));need(len(L)>0,'no certificates')
    # V(s g)>=s V(g): coefficient 2(gamma-V) on [g_k,g_{k+1})
    G=[g for g,_ in L]+[F(2)];k=max([2*L[0][0]]+[2*G[i+1]*(1-L[i][1]/L[i][0]) for i in range(len(L))])
    print('coefficient bound over all gamma in (0,2): %.4f  (<4)'%k);need(k<4,'uniform coefficient')
    # hand construction: gain beta^2[(gamma-R^2/m)/2-3 beta R/m] >0 for a grid of gamma>1 with beta=(gamma-1)/8, m=1-(gamma-1)/50
    for i in range(1,1000):
        g=1+F(i,1000);be=(g-1)/8;m=1-(g-1)/50;R2=1+be*be;need((g-R2/m)/2-3*be*isqrt_up(R2)/m>0,'hand gain %s'%g)
    # 1-D statement: random smooth PL functions sqrt(2f/mu)-type cannot beat max{(1-g mu)^2,(g-1)^2}: check the scalar inequality used
    for _ in range(20000):
        g=random.uniform(1,2);x=random.uniform(0,math.sqrt(2));need((g+1)*x-2*math.sqrt(1+x*x/2)<=(g-1)*math.sqrt(2)+1e-12,'1-D')
    print('OK' if ok else 'FAILED');sys.exit(0 if ok else 1)

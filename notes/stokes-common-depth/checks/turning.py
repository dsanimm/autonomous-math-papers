"""Complex turning points s0 (zeros of alpha, s=-tau) and exponents Lambda(s0), by integrating the ODE for (z,q,b) along rays.
Large-p law tested: beta_p ~ sum over turning points exp(-p Lambda)."""
import sys, cmath
import mpmath as mp
from local import wave, inv
class Depth:
    def __init__(s,h,n=30):
        mp.mp.dps=30
        s.c2=float(mp.tanh(h)); s.r=float(mp.exp(-2*mp.mpf(h)))
        A,q=wave(mp.mpf(h),n); s.B=[float(x) for x in inv(A,n)]; s.q=[float(x) for x in q]
    def bt(s,z):
        w=s.r**2*z; v=d=0j
        for k in range(len(s.B)-1,-1,-1): v=v*w+s.B[k]; d=d*w+k*s.B[k]
        return v,d                                   # B(rho^2 z), theta B
    def f(s,y,ls):
        z,q,qt,I=y; bt,dbt=s.bt(z); b=qt/bt
        Qqt=(q/qt)*(qt/bt-bt)/s.c2
        al=(1-s.c2*(Qqt/bt-qt*q*dbt/bt**2))/b
        return (q*z,(q/b-b)/s.c2,Qqt),al
    def path(s,s0,n=400):
        """integrate from s0*e^-L to s0 along the ray; returns alpha(s0), Lambda-type integral"""
        L=7.0; st=s0*cmath.exp(-L)
        z=-st; q=1+0j; qt=1+0j
        for k in range(1,4): q+=s.q[k]*z**k; qt+=s.q[k]*(s.r*z)**k
        # z(tau) to second order: tau=z(1-q1 z)
        z=-st+s.q[1]*st*st; q=1+s.q[1]*z+s.q[2]*z*z; qt=1+s.q[1]*s.r*z+s.q[2]*(s.r*z)**2
        y=[z,q,qt]; h=L/n; roots=1+0j; tot=0j; 
        def F(y): return s.f((*y,0),0)
        for i in range(n):
            k1,a0=F(y); k2,_=F([a+h/2*b for a,b in zip(y,k1)]); k3,am=F([a+h/2*b for a,b in zip(y,k2)]); k4,_=F([a+h*b for a,b in zip(y,k3)])
            y=[a+h/6*(p+2*q_+2*r+t) for a,p,q_,r,t in zip(y,k1,k2,k3,k4)]
            _,a1=F(y)
            vals=[]
            for a in (a0,am,a1):
                r=cmath.sqrt(a); 
                if (r/roots).real<0 and abs(r)>1e-6: r=-r
                roots=r if abs(r)>1e-6 else roots; vals.append(r)
            tot+=h/6*(vals[0]+4*vals[1]+vals[2])
        return a1,tot+cmath.log(s0)-L
    def turn(s,g):
        x0,x1=g,g*1.001; f0,f1=s.path(x0,150)[0],s.path(x1,150)[0]
        for _ in range(40):
            if abs(f1-f0)<1e-15: break
            x0,x1,f0=x1,x1-f1*(x1-x0)/(f1-f0),f1
            f1=s.path(x1,150)[0]
            if abs(x1-x0)<1e-11: break
        return x1
if __name__=='__main__':
    for h in map(float,sys.argv[1:]):
        D=Depth(h); out=set()
        for g in (2,3,1.2+1j,1.5+2j,2+3j,2+1j,1+4j,3+4j):
            try:
                t=D.turn(g+0j)
                if t.imag>-1e-8 and abs(D.path(t,150)[0])<1e-7: out.add((round(t.real,5),round(abs(t.imag),5)))
            except (ZeroDivisionError,OverflowError,ValueError): pass
        print(h,[(t,tuple(round(v,5) for v in (lambda L:(L.real,L.imag))(D.path(complex(*t),600)[1]))) for t in sorted(out)],flush=True)

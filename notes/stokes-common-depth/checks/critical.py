"""critical depth: smallest h for which alpha(s) reaches 0 on s>0; and Im Lambda versus zeros of beta_p"""
import sys, cmath, math
from turning import Depth
def minalpha(h,n=500):
    D=Depth(h,24); L=7.0; smax=5.5; st=smax*math.exp(-L)
    z=-st+D.q[1]*st*st; y=[z+0j,1+D.q[1]*z+D.q[2]*z*z,1+D.q[1]*D.r*z+0j]; dt=L/n; best=(9,0); 
    F=lambda y:D.f((*y,0),0)
    for i in range(n):
        k1,a0=F(y)
        s=st*math.exp(i*dt)
        if s>1: best=min(best,(a0.real,s))
        if a0.real<0: return best
        k2,_=F([a+dt/2*b for a,b in zip(y,k1)]); k3,_=F([a+dt/2*b for a,b in zip(y,k2)]); k4,_=F([a+dt*b for a,b in zip(y,k3)])
        y=[a+dt/6*(p+2*q+2*r+t) for a,p,q,r,t in zip(y,k1,k2,k3,k4)]
    return best
if __name__=='__main__':
    if sys.argv[1]=='c':
        lo,hi=1.9,2.0
        for _ in range(16):
            m=(lo+hi)/2
            if minalpha(m)[0]>0: lo=m
            else: hi=m
        print('critical depth',lo,hi,minalpha(lo))
    else:
        g=2.2+1.7j
        for h in (1.8,1.7223,1.6,1.5,1.36541,1.2,1.10843,1.0,0.903796,0.8):
            D=Depth(h,24)
            try: g=D.turn(g if h<1.8 else 3.376+1.198j); L=D.path(g,500)[1]
            except Exception as e: print(h,'fail',e); break
            print(h,complex(round(g.real,4),round(g.imag,4)),'Lambda',round(L.real,5),round(abs(L.imag),5),'11*Im/pi',round(11*abs(L.imag)/math.pi,4),flush=True)

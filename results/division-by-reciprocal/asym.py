"""Second-order coefficient c_p of the theorem (phases from exact integer square roots)."""
import math
W=1<<64
def H(k,p):
    """Re H_k for N=2^(p-1)."""
    t=0.0
    for v in range((k+1)//2,2*k+1):
        a=(0.5+k/(2*v))*(2*k/v)**0.25/math.sqrt(2*v)*(0.5 if v==2*k else 1)
        t+=a*math.cos(2*math.pi*((math.isqrt(2*k*v<<(2*p+128))%W)/W+0.125))
    return t
def c(p,Kmax=601):
    return -(2*math.sqrt(2)/math.pi**2)*sum(H(k,p)/k**2 for k in range(1,Kmax+1,2))

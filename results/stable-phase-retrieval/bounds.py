import math, numpy as np
from scipy import integrate, stats, optimize
from scipy.special import betainc
def kap(k):
    """k E min(X,Y), X,Y independent squared coordinates of a uniform unit vector in R^k."""
    return 1. if k==1 else k*integrate.quad(lambda x:(1-betainc(.5,(k-1)/2,x))**2,0,1,limit=400,points=[1/k,min(.9,5/k)])[0]
def kapC(k):
    """1-(k/2)E|p^2-q^2|, p,q independent coordinates of a uniform unit vector in C^k."""
    if k==1: return 1-2/math.pi
    from numpy.polynomial.legendre import leggauss
    X,W=leggauss(160); s=(X+1)/2; w=W/2; th=np.pi*(np.arange(400)+.5)/400
    # quantile substitution: |p|^2=1-(1-v)^(1/(k-1))
    q=1-(1-s)**(1/(k-1)); a,b=np.meshgrid(q,q); E=np.mean(np.sqrt(np.maximum(0,a[...,None]**2+b[...,None]**2-2*a[...,None]*b[...,None]*np.cos(th))),-1)
    return 1-k/2*float(w@E@w)
def Tq(q): z=stats.norm.ppf((1+q)/2); return q-2*z*stats.norm.pdf(z)
def Emin(T): z=math.sqrt(T); p=2*stats.norm.cdf(z)-1; return p-2*z*stats.norm.pdf(z)+T*(1-p)
def curve(c): return min(Emin(Tq((c-2)/(c-1))),(1-2/math.pi)*(c-2)/(c-1))
def budget(beta): return optimize.brentq(lambda c:curve(c)-1/beta**2,2.0001,1e4)

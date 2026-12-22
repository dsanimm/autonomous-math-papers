"""Re-checks the claim (about a minute, one thread). Exits nonzero on failure."""
import sys, math, time
import numpy as np
from counts import brute, fast
from asym import c
t0=time.time()
def say(*a): print("[%5.1fs]"%(time.time()-t0),*a,flush=True)
def need(ok,msg):
    if not ok: print("FAIL",msg); sys.exit(1)

# 1. two independent exact counters, smallest precisions included
B={p:brute(p) for p in range(2,12)}
need(all(B[p]==fast(p) for p in B),"brute vs fast"); say("exact counts p=2..11 agree",B)

# 2. hardware binary16, all 2^20 significand pairs (binary32 intermediates are innocuous for 11 bits)
X=np.arange(1024,2048,dtype=np.float32); r=lambda a:a.astype(np.float16).astype(np.float32); bad=0
for y in X: bad+=int((r(X*r(np.array([1],np.float32)/y))!=r(X/y)).sum())
need(bad==B[11],"binary16"); say("binary16 exhaustive",bad)

# 3. table printed in the 2002 report (its counts match round-half-up)
def half_up(p):
    N=1<<(p-1); X=np.arange(N,2*N); s=0
    for Y in range(N,2*N):
        K=(4*N*N+Y)//(2*Y); lo=X<Y; q=np.where(lo,(4*N*X+Y)//(2*Y),2*((2*N*X+Y)//(2*Y))); P=X*K
        s+=int((np.where(P<2*N*N,(2*P+N)//(2*N),2*((P+N)//(2*N)))!=q).sum())
    return s/N**2
tab=dict(zip(range(5,12),(.2578,.2773,.2434,.2562,.2644,.2708,.2737)))
need(all(0<=half_up(p)-v<1.01e-4 for p,v in tab.items()),"2002 table"); say("2002 report table n=5..11 reproduced")

# 4. inequality (5) and the theorem's remainder
for p in range(2,21):
    N=1<<(p-1); M=B.get(p) or fast(p); Y=np.arange(N,2*N,dtype=np.int64); T=2*N*N
    K=(2*T+Y)//(2*Y); M0=(np.abs(K*Y-T)/Y*((N*N+Y*(Y-1)//2)/(2*N))).sum(); L=1+p*math.log(2)
    b=N*(1.5*p+1.5+2/math.pi*((6*p+1)*L+6*L*L)); need(abs(M-M0)<=b,"inequality (5)")
    P=M/N**2; cp=c(p,201); res=(P-13/48-cp*2**(-p/2))*2**p
    need(abs(res)<4 and abs(cp)<=.53,"remainder p=%d"%p)
    if p>=12: say("p=%d P=%.8f c_p=%+.4f observed=%+.4f remainder*2^p=%+.2f |M-M0|/N=%.2f"%(p,P,cp,(P-13/48)*2**(p/2),res,abs(M-M0)/N))

# 5. Step 5 lemma in exact arithmetic
from fractions import Fraction as F
saw=lambda u:F(0) if u.denominator==1 else u-math.floor(u)-F(1,2)
rng=np.random.default_rng(0)
for _ in range(150):
    p=int(rng.integers(2,9)); N=1<<(p-1); Y=int(rng.integers(N,2*N)); A=N*int(rng.integers(1,3)); n=int(rng.integers(0,2*N))
    J=math.floor(F(n*A,Y)+F(1,2)); h=F(n*A,Y)-J
    need(sum(saw(F(x*A,Y)+F(1,2)) for x in range(1,n+1))==h/2+h*h*F(Y,2*A)-sum(saw(F((2*j-1)*Y,2*A)) for j in range(1,J+1)),"lemma")
say("reciprocity lemma: 150 exact random instances")

# 6. Step 7: G_k - sqrt(N) H_k stays bounded
worst=0
for p in (4,8,12,16,18):
    N=1<<(p-1); Y=np.arange(N,2*N+1,dtype=np.int64); w=.5+(Y/N)**2/4; w[0]/=2; w[-1]/=2
    for k in (1,3,5,9,21,51,101):
        G=(w*np.exp(2j*np.pi*((2*k*N*N)%Y/Y))).sum(); H=0
        for v in range((k+1)//2,2*k+1):
            f=(math.isqrt((2*k*v)<<(2*p+128))%(1<<64))/2**64
            H+=(.5+k/(2*v))*(2*k/v)**.25/math.sqrt(2*v)*(.5 if v==2*k else 1)*np.exp(2j*np.pi*(f+.125))
        worst=max(worst,abs(G-math.sqrt(N)*H)/(1+k/N))
need(worst<.5,"exponential sum"); say("max |G_k-sqrt(N)H_k|/(1+k/N) = %.3f"%worst)

# 7. stored binary32 count (recompute: python -B counts.py 24 0 2 and 24 1 2, about a minute each)
M=9425174429871+9636093388435; r24=(M/2**46-13/48-c(24,201)*2**-12)*2**24
need(M==19061267818306 and abs(r24)<4,"p=24"); say("p=24 stored count",M,M/2**46,"remainder*2^p=%.2f"%r24)
print("PASS")

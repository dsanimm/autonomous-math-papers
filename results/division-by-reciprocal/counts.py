"""Exact number of p-bit significand pairs with RN(x*RN(1/y)) != RN(x/y), ties to even.
brute(p): direct enumeration.  fast(p): O(2^p * p) with Euclidean floor sums."""
import numpy as np, sys, time

def brute(p):
    N=1<<(p-1); X=np.arange(N,2*N,dtype=np.int64); tot=0
    for Y in range(N,2*N):
        K=(2*(1<<(2*p-1))+Y)//(2*Y)                    # RN(1/y)=K/2^p, never a tie
        # correctly rounded quotient as an integer multiple of 2^-p (values<=1) or 2^(1-p)
        lo=X<Y
        num=np.where(lo,X<<p,X<<(p-1)); q=(2*num+Y)//(2*Y)
        q=np.where(lo,q,2*q)                           # in units 2^-p
        P=X*K                                          # product in units 2^-(2p-1)
        def rn(P,s):
            f=P>>s; r=P-(f<<s); h=1<<(s-1)
            return f+((r>h)|((r==h)&((f&1)==1)))
        small=P<(1<<(2*p-1))                           # product <1: unit 2^-p
        z=np.where(small,rn(P,p-1),2*rn(P,p))
        tot+=int((z!=q).sum())
    return tot

def floor_sum(n,m,a,b):
    """sum_{i=0}^{n-1} floor((a i+b)/m), vectorised, arithmetic mod 2^64 (result fits)."""
    n,m,a,b=[np.array(v,dtype=np.int64) for v in np.broadcast_arrays(n,m,a,b)]
    res=np.zeros(n.shape,dtype=np.int64); idx=np.arange(n.size); out=np.zeros(n.size,dtype=np.int64)
    sgn=1
    with np.errstate(over='ignore'):
        while idx.size:
            q=a//m; out[idx]+=(n*(n-1)//2)*q; a=a-q*m
            q=b//m; out[idx]+=n*q; b=b-q*m
            y=a*n+b; k=y>=m
            idx=idx[k]; y=y[k]; a=a[k]; mm=m[k]
            n=y//mm; b=y-n*mm; m=a; a=mm
    return out

def fast(p,chunk=1<<18,part=0,parts=1):
    N=1<<(p-1); T=1<<(2*p-1); tot=0; diag=0
    def rs(lo,hi,A,B):   # sum_{X=lo}^{hi-1} floor(X A/B+1/2)
        return floor_sum(hi-lo,2*B,2*A,2*A*lo+B)
    def prog(lo,hi,r,m): # number of X in [lo,hi) with X=r mod m
        return (hi-1-r)//m-(lo-1-r)//m
    for s in range(N+part*chunk,2*N,chunk*parts):
        Y=np.arange(s,min(s+chunk,2*N),dtype=np.int64)
        K=(2*T+Y)//(2*Y); d=np.sign(K*Y-T)
        z=np.zeros_like(Y)
        # X>=Y
        lo,hi=Y,z+2*N
        a=rs(lo,hi,K,z+(1<<p))-rs(lo,hi,z+N,Y)
        low=K&-K; odd=K//low
        def ties(lo,hi,e):  # X K = 2^(e-1) mod 2^(e+1): half-up overshoots ties-to-even
            ok=low<=(1<<(e-1)); st=np.where(ok,(1<<(e-1))//low,1)
            return np.where(ok,prog(lo,hi,(odd%4)*st,4*st),0)
        a-=ties(lo,hi,p)
        lo,hi=z+N,Y
        b=rs(lo,hi,K,z+N)-rs(lo,hi,z+2*N,Y); b[Y==N]=0
        t=ties(lo,hi,p-1); t[Y==N]=0; b-=t
        tot+=int((d*(a+b)).sum()); diag+=int((T-K*Y>(1<<(p-2))).sum())
    return tot+diag

if __name__=="__main__":
    if len(sys.argv)==4:
        p,a,b=map(int,sys.argv[1:]); print(p,a,b,fast(p,part=a,parts=b)); sys.exit()
    for p in range(2,12):
        b=brute(p); f=fast(p); print(p,b,f,b/4**(p-1)); assert b==f

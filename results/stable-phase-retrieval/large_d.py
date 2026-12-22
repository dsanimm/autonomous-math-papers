"""The two-step construction of Theorem 6 at large d: leftover energy and final value against the limits T(q), E min(T,h^2)."""
import os,sys
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
import numpy as np
from bounds import Tq,Emin
def kernel(M,k,r):              # k random orthonormal directions inside ker M
    Z=r.normal(size=(M.shape[1],k)); Q,s,_=np.linalg.svd(M.T,full_matrices=False); Q=Q[:,s>1e-9*s[0]]
    for _ in range(2): Z-=Q@(Q.T@Z)
    return np.linalg.qr(Z)[0]
def build(B,k,r,n=40):          # B has operator norm 1
    m,d=B.shape; R1=r.permutation(m)[:d-k]; N1=kernel(B[R1],k,r); best=(9,)
    for _ in range(n):
        z=r.normal(size=k); u=(B@(N1@z)/np.linalg.norm(z))**2; u[R1]=-1; o=np.argsort(-u); R2=o[:d-k]; u[R1]=0; u[R2]=0
        if u.sum()<best[0]: best=(u.sum(),u,R2)
    T,u,R2=best; N2=kernel(B[R2],k,r); V=r.normal(size=(k,200)); V/=np.linalg.norm(V,axis=0); v=(B@(N2@V))**2; return T,np.minimum(u[:,None],v).sum(0).mean()
if __name__=="__main__":
    r=np.random.default_rng(3)
    for d,k in ((100,14),(400,35)):
        for c in (3,4):
            m=c*d; out=[]
            for name in ('gauss','unequal','basis'):
                A=r.normal(size=(m,d)); 
                if name=='unequal': A*=np.exp(r.normal(size=(m,1)))
                if name=='basis': A=np.linalg.qr(r.normal(size=(d,d)))[0][np.arange(m)%d]+.02*A/d**.5
                w,V=np.linalg.eigh(A.T@A); out.append((name,)+tuple(np.round(build(A@V@np.diag(w**-.5),k,r),4)))
            q=(c-2)/(c-1); q1=(m-2*d+2*k)/(m-d+k); print(d,c,out,'limit T %.4f value %.4f | with this k %.4f %.4f'%(Tq(q),Emin(Tq(q)),Tq(q1),Emin(Tq(q1))),flush=True)

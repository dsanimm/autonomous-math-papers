"""Rigorous (one-sided) tables for the passage problem. All values are upper bounds up to 1e-10 float slack."""
import numpy as np
EPS=1e-9
def tables(ms,n,half):
    """For each mass rate m: upper bounds on P(one kill before passage), P(two kills before passage).
    Gap 1, unit kill rate, jumps in (0,1) (half=False) or (0,1/2] (half=True).
    Step 1: candidate from a grid recursion. Step 2: add a constant so that the continuous
    supersolution inequalities of proof.md section 4 hold on every cell."""
    ms=np.asarray(ms,float);h=1/n;J=n//2 if half else n;xm=.5 if half else 1.
    u2=np.zeros((n+1,len(ms)));u1=np.zeros_like(u2)
    u2[0]=1/(1+ms/xm);u1[0]=u2[0]**2
    for g in range(1,n+1):
        k=min(g,J);r=ms[None,:]/(np.arange(1,k+1)[:,None]*h)
        prev2=u2[g-k:g][::-1];prev1=u1[g-k:g][::-1]
        u2[g]=((1+r*prev2)/(1+r)).max(0)
        u1[g]=((u2[g][None]+r*prev1)/(1+r)).max(0)
    def lift(u,target):          # target[i] = upper bound of rhs on cell i
        c=np.maximum(target.max(0)*0,(np.max(target,0)*0));c=np.zeros(u.shape[1])
        for i in range(n):       # cell [g_i,g_{i+1}]
            z0=max(0,i-J);z=np.arange(z0,i+1)
            ch=((u[i+1][None]-u[z])/((i+1-z)[:,None]*h)).min(0)
            if i>z0: ch=np.minimum(ch,((u[i][None]-u[z[:-1]])/((i-z[:-1])[:,None]*h)).min(0))
            assert (ch>=-1e-12).all()
            c=np.maximum(c,target[i]-u[i]-ms*np.maximum(ch,0))
            # jumps larger than the gap close: need u(g)(1+m/xm)>=target
            c=np.maximum(c,target[i]/(1+ms/xm)-u[i])
        return u+c+EPS
    U2=lift(u2,np.ones((n,len(ms))))
    U1=lift(u1,U2[1:])
    return np.minimum(U2[n],1),np.minimum(U1[n],1)
if __name__=="__main__":
    import time
    for n in (100,200,400):
        t=time.time();a=tables([.25,1,2,4],n,False);b=tables([.25,.8,1.5],n,True)
        print(n,a[1],b[0],round(time.time()-t,2))

"""Held-out tests from prereg.md. L=1 throughout, so eta=h."""
import numpy as np, json, sys
hs=lambda t: 2*np.sin(np.pi/(4*t+2))
def run(grad,x0,t,h,n):
    x=x0.copy(); G=[grad(x)]; S=(G[0]**2).sum(0)*(t+1)      # x_0=...=x_t
    buf=[G[0]]*(t+1)                                         # g_{k-t..k}, k=t
    for k in range(n):
        x=x-h*buf[0]; g=grad(x); buf=buf[1:]+[g]; S=S+(g**2).sum(0)
        if not np.isfinite(S).all(): break
    return S,x,(g**2).sum(0)
# piecewise-linear gradient: gl + sl*x + sum c_i relu(x-k_i); arrays (P,m)
def pw(p):
    K=np.sort(p['k'],1); s=p['s']                             # s: (P,m+1) slopes in [-1,1]
    c=np.diff(s,axis=1)
    gr=lambda x: (p['g']+s[:,0]*x[0]+(c*np.maximum(x[0][:,None]-K,0)).sum(1))[None]
    f=lambda x: p['g']*x+s[:,0]*x*x/2+(c*np.maximum(x[:,None]-K,0)**2).sum(1)/2
    edges=np.concatenate([np.full((len(K),1),-1e6),K,np.full((len(K),1),1e6)],1)
    inf=np.full(len(K),np.inf)
    for i in range(s.shape[1]):
        a,b=edges[:,i],edges[:,i+1]; ga=gr(a[None])[0]
        with np.errstate(all='ignore'): z=np.where(s[:,i]>0,a-ga/s[:,i],a)
        z=np.where((z>=a)&(z<=b),z,a); inf=np.minimum(inf,f(z))
    return gr,f,inf
def randpw(rng,P,m=6,ext=False):
    s=rng.choice([-1.,1.],(P,m+1)) if ext else rng.uniform(-1,1,(P,m+1)); s[:,0]=1; s[:,-1]=1
    return dict(k=rng.uniform(-3,3,(P,m)),s=s,g=rng.uniform(-3,3,P),x=rng.uniform(-5,5,P))
def fams(rng,P):
    x=rng.uniform(-6,6,(1,P)); out={}
    out['cosine']=(np.sin,x,1-np.cos(x[0]))
    a=rng.uniform(.02,.6,P); w=rng.uniform(1,4,P); b=(1-a)/w**2
    f=lambda y:a*y*y/2+b*(1-np.cos(w*y))                      # min 0 at 0
    out['quad+cos']=(lambda y:a*y+b*w*np.sin(w*y),x,f(x[0]))
    out['doublewell']=(lambda y:np.where(abs(y)<1,-y,y-2*np.sign(y)),x,np.where(abs(x[0])<1,-x[0]**2/2,(abs(x[0])-2)**2/2-1)+1)
    A=rng.uniform(.1,1,(5,P)); W=rng.uniform(.3,3,(5,P)); A/=(A*W*W).sum(0); Ph=rng.uniform(0,6.3,(5,P))
    out['fourier']=(lambda y:-(A*W*np.sin(W*y+Ph)).sum(0)[None],x,(A*np.cos(W*x+Ph)).sum(0)+A.sum(0))
    al=rng.uniform(.02,.18,P); be=1-5*al; X=rng.uniform(-4,4,(2,P))
    out['coupled2d']=(lambda y:np.stack([al*np.sin(y[0]+2*y[1]),2*al*np.sin(y[0]+2*y[1])+be*y[1]]),X,al*(1-np.cos(X[0]+2*X[1]))+be*X[1]**2/2)
    p=randpw(rng,P,ext=True); gr,f6,inf=pw(p); out['piecewise']=(gr,p['x'][None],f6(p['x'])-inf)
    return out
bound=lambda D,t,h: 2*D/(h*(hs(t)-h))
if __name__=="__main__":
    rng=np.random.default_rng(20261222); res={'families':[],'climb':[]}; ok=True
    if sys.argv[1]=='1':
        for t in (1,2,3,5,10):
            for r in (.5,.9,.99):
                h=r*hs(t); n=int(min(20000,40*(t+1)/(1-r)))
                for name,(g,x0,D) in fams(rng,200).items():
                    S,_,last=run(g,x0,t,h,n); q=S/bound(np.maximum(D,1e-300),t,h); q=q[D>1e-9]
                    res['families'].append([name,t,r,len(q),float(q.max()),float(last.max())]); ok&=bool(q.max()<=1+1e-9)
        x=np.ones((1,1)); S,xe,_=run(lambda y:y,x,3,1.01*hs(3),20000); res['control_1.01_final_abs_x']=float(abs(xe[0,0]))
        json.dump(res,open('heldout1.json','w'),indent=0)
        for nme in sorted({z[0] for z in res['families']}): print(nme,'max ratio',max(z[4] for z in res['families'] if z[0]==nme),'max |g_last|^2',max(z[5] for z in res['families'] if z[0]==nme))
        print('n traj',sum(z[3] for z in res['families']),'control',res['control_1.01_final_abs_x'],'PASS' if ok else 'FAIL')
    else:
        for t in (1,2,3):
            for r in (.5,.9):
                h=r*hs(t); n=int(15*(t+1)/(1-r)); P=128; p=randpw(rng,P); 
                def score(p):
                    gr,f,inf=pw(p); D=f(p['x'])-inf; S,_,_=run(gr,p['x'][None],t,h,n); return np.where(D>1e-9,S/bound(np.maximum(D,1e-9),t,h),0)
                q=score(p); st=1.
                for it in range(120):
                    m=rng.random(P)<.5; c={}
                    for k,v in p.items():
                        c[k]=v+st*rng.standard_normal(v.shape)*(rng.random(v.shape)<.3)
                    c['s']=np.clip(c['s'],-1,1); c['s'][:,0]=np.clip(c['s'][:,0],.05,1); c['s'][:,-1]=np.clip(c['s'][:,-1],.05,1)
                    qc=score(c); b=qc>q
                    for k in p: p[k]=np.where(b.reshape((-1,)+(1,)*(p[k].ndim-1)),c[k],p[k])
                    q=np.maximum(q,qc); st*=.97
                S,_,_=run(lambda y:y,np.ones((1,1)),t,h,n); quad=float(S[0]/bound(.5,t,h))
                res['climb'].append([t,r,float(q.max()),quad]); print(res['climb'][-1],flush=True); ok&=bool(q.max()<=1+1e-9)
        json.dump(res['climb'],open('heldout2.json','w')); print('PASS' if ok else 'FAIL')

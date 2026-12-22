"""Second route to the headline numbers; shares no code with verify.py or search/. python -B independent.py const|attack|corner|size
Works from v-values: the BDFk formula is the derivative at t_n of the interpolant through t_n..t_{n-k} (fresh Lagrange weights each time)."""
import os,sys
for x in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[x]="1"
import numpy as np, itertools
from mpmath import mp,mpf,polyroots,findroot
S={3:1.6180339887498949,4:1.2807368582176436,5:1.1270911050313261}; R={3:3.4405784416330,4:1.5439268107600,5:1.2001444835680}
def weights(t,one=1.0):
    """l_j'(t_0) for nodes t_0,t_1,.."""
    k=len(t)-1; out=[sum(one/(t[0]-t[m]) for m in range(1,k+1))]
    for j in range(1,k+1):
        p=one/(t[j]-t[0])
        for m in range(1,k+1):
            if m!=j: p=p*(t[0]-t[m])/(t[j]-t[m])
        out.append(p)
    return out
def rowu(k,r,one=1.0):
    """u_n=sum b_i u_{n-i}, u=backward difference of v; r=(r_n,r_{n-1},..), tau_{n-j-1}=tau_{n-j}/r_{n-j}"""
    tau=[one]
    for x in r: tau.append(tau[-1]/x)
    t=[0*one]
    for x in tau: t.append(t[-1]-x)
    l=weights(t,one); s=0*one; c=[]
    for j in range(k): s+=l[j]; c.append(s)
    return [-c[i]/c[0] for i in range(1,k)],tau
def radius(k,r,one=1.0,poly=polyroots):
    b,_=rowu(k,[r]*(k-1),one); return max(abs(z) for z in poly([one]+[-x for x in b],maxsteps=500,extraprec=200))
def mats(k,r,weighted):
    """vectorised one-step matrices for rows r (n,k-1), r>0"""
    n=len(r); tau=np.ones((n,k)); 
    for j in range(1,k): tau[:,j]=tau[:,j-1]/r[:,j-1]
    t=np.zeros((n,k+1)); t[:,1:]=-np.cumsum(tau,1); l=weights([t[:,j] for j in range(k+1)],np.ones(n)); c=np.cumsum(np.array(l[:k]),0)
    M=np.zeros((n,k-1,k-1)); 
    for i in range(1,k): M[:,0,i-1]=-c[i]/c[0]*(tau[:,i] if weighted else 1.)
    for i in range(1,k-1): M[:,i,i-1]=1
    return M
part=sys.argv[1]
if part=="const":
    mp.dps=40
    for k in (3,4,5,6):
        a=findroot(lambda x:radius(k,x,mpf(1))-1,(mpf(S.get(k,1.044))-mpf('.005'),mpf(S.get(k,1.044))+mpf('.005')),solver='anderson',tol=1e-50)
        g=R.get(k,1.0632); b=findroot(lambda x:radius(k,x,mpf(1))-x,(mpf(g)-mpf('.005'),mpf(g)+mpf('.005')),solver='anderson',tol=1e-50)
        print("k=%d  S_k (roots of u-recursion reach modulus 1) = %s   R_k (same roots reach modulus r) = %s"%(k,mp.nstr(a,16),mp.nstr(b,16)))
        if k in S: assert abs(a-S[k])<1e-12 and abs(b-R[k])<1e-12
if part=="attack":
    # adversary: beam search over ratio sequences in (0,limit]; keeps the products with largest growth; a sharp limit means nothing beats the constant ratio
    rng=np.random.default_rng(0)
    for weighted,T in ((False,S),(True,R)):
        for k in (3,4,5):
            for f in (0.99,1.01):
                L=T[k]*f; m=k-1; lev=L*np.array([1e-3,.2,.4,.6,.7,.8,.85,.9,.95,.98,1.]); n=300; W=rng.normal(size=(n,m)); W/=np.linalg.norm(W,axis=1)[:,None]; H=np.full((n,m),L); H[n//2:]=rng.choice(lev,(n-n//2,m)); best=[]
                for s in range(400):
                    q=len(lev); H2=np.concatenate([np.repeat(H,q,0),],0); r=np.tile(lev,len(H)); H2=np.column_stack([r,H2[:,:-1]]); W2=np.einsum('nij,nj->ni',mats(k,H2,weighted),np.repeat(W,q,0))
                    g=np.linalg.norm(W2,axis=1); i=np.argsort(-g*np.exp(.3*rng.random(len(g))))[:n]; W,H=W2[i],H2[i]; best.append(g.max())
                c=max(abs(np.linalg.eigvals(mats(k,np.full((1,m),L),weighted)[0]))); print("%-9s k=%d limit x%.2f: best adversarial growth per step (steps 200-400) %.5f, constant ratio gives %.5f"%("weighted" if weighted else "classical",k,f,(best[399]/best[199])**(1/200),c),flush=True)
if part=="size":
    # y'=0 on a geometric grid with total step growth G; unit error in one stored value v^p; largest later |v|
    for G in (1e2,1e6):
        for k in (3,4,5):
            for name,r in (("0.98 R_k",.98*R[k]),("0.98 S_k",.98*S[k])):
                N=int(np.ceil(np.log(G)/np.log(r))); b,_=rowu(k,[r]*(k-1)); worst=0
                for p in range(0,N+k):                              # error in v^p, everything before is exact (0)
                    v=[0.]*(N+k+400); v[p]=1.
                    for n in range(max(p+1,k),N+k): v[n]=v[n-1]+sum(b[i-1]*(v[n-i]-v[n-i-1]) for i in range(1,k))
                    worst=max(worst,max(map(abs,v[:N+k])))
                print("G=%.0e k=%d ratio %s=%.4f steps %3d: unit error in a stored value grows to %.3g"%(G,k,name,r,N,worst),flush=True)
if part=="corner":
    # re-evaluate the certificates with the independent one-step matrices: smallest eigenvalue of G divided by distance to the all-limit corner
    import json
    rng=np.random.default_rng(5)
    for weighted,T,f in ((False,S,"dcert_%d.json"),(True,R,"cert_%d.json")):
        for k in (3,4,5):
            ce=json.load(open(f%k)); m=k-1; q=k-2; L=T[k]; A0=mats(k,np.full((1,m),L),weighted)[0]; z=np.linalg.eigvals(A0); z=z[np.argsort(-abs(z))]; c=2*z[0].real; w=np.real(np.poly(z[2:])) if m>2 else np.ones(1)
            Y=np.zeros((2,m)); Y[0,:m-1]=w; Y[1,1:]=w; Pc=ce["kappa"]*Y.T@np.array([[1,-c/2],[-c/2,1]])@Y
            if m>2:
                Z=np.zeros((m-2,m)); 
                for i in range(m-2): Z[i,i:i+3]=[1,-c,1]
                Pc=Pc+Z.T@np.array(ce["B"])@Z
            N=np.array(ce["P"]+[Pc.tolist()]).reshape((3,)*q+(m,m)); assert ce["nodes"]==[0,.5,1]
            def P(y):
                j=np.minimum((y*2).astype(int),1); t=y*2-j; o=np.zeros((len(y),m,m))
                for b in itertools.product((0,1),repeat=q): o+=np.prod(np.where(np.array(b)==1,t,1-t),1)[:,None,None]*N[tuple((j+np.array(b)).T)]
                return o
            res=[]
            for t in (1.,1e-1,1e-2,1e-3,1e-5,1e-6):
                s=rng.dirichlet(np.full(m,.4),40000); s[:m]=np.eye(m); x=np.clip(1-t*(s if t<1 else rng.random(s.shape)**rng.choice([1,3],(len(s),1))),1e-9,1); d=(1-x).sum(1)
                A=mats(k,x*L,weighted); G=P(x[:,1:])-np.swapaxes(A,1,2)@P(x[:,:-1])@A; res.append((np.linalg.eigvalsh((G+np.swapaxes(G,1,2))/2)[:,0]/d).min())
            print("%-9s k=%d min eig(G)/distance at distance scale 1,.1,.01,1e-3,1e-5,1e-6:"%("weighted" if weighted else "classical",k),["%.4f"%y for y in res],flush=True); assert min(res)>0

"""Re-checks claim.md. L=1 in all simulations (eta=h). Exit code 1 on any failure."""
import numpy as np, sys
from fractions import Fraction as Q
from heldout import run, fams, randpw, pw, hs
ok=True
def chk(name,c,info=''):
    global ok; ok&=bool(c); print('PASS' if c else 'FAIL',name,info,flush=True)
refined=lambda D,t,h:(lambda r:2*(1+t*r)/(1+t*(1+r))*D/(h*(hs(t)-h)))(h/hs(t))
# 1. symbol inequality F>=0, equality at w0 (proof.md Lemma 1)
mn=1;eq=0
for t in list(range(1,200))+[1000,10000]:
    s0=hs(t)/2; w0=np.pi/(2*t+1); w=np.concatenate([np.linspace(0,np.pi,20001),np.linspace(0,min(np.pi,8*w0),20001)])
    F=lambda w:np.cos(t*w)-s0+t/s0*(np.sin(w/2)**2-s0*s0)
    mn=min(mn,F(w).min()); eq=max(eq,abs(F(w0)))
chk('Lemma 1 on grids',mn>-1e-9 and eq<1e-9,f'min {mn:.1e} |F(w0)| {eq:.1e}')
# 2. threshold for the quadratic: spectral radius below / at / above h*
bad=[]
for t in range(1,41):
    for r in (.9,.999,1,1.001,1.1,1.6):
        c=np.zeros(t+2); c[0]=1; c[1]=-1; c[-1]+=r*hs(t); m=max(abs(np.roots(c)))
        if not ((r<1 and m<1) or (r==1 and abs(m-1)<1e-9) or (r>1 and m>1)): bad.append((t,r,m))
chk('quadratic: stable iff h<h*',not bad,str(bad[:3]))
# 3. bound on nonconvex families, fresh seed
rng=np.random.default_rng(7); w=0; nt=0
for t in (1,2,4,8):
    for r in (.3,.9,.98):
        h=r*hs(t)
        for nme,(g,x0,D) in fams(rng,150).items():
            S,_,_=run(g,x0,t,h,int(min(4000,20*(t+1)/(1-r)))); k=D>1e-3; w=max(w,(S/refined(np.maximum(D,1e-3),t,h))[k].max()); nt+=k.sum()
chk('explicit bound, 6 nonconvex families',w<=1+1e-9,f'max sum/bound {w:.12f} over {nt} runs')
# 4. equality for tau=1 on the quadratic; 
e=0
for r in (.1,.5,.9):
    h=r; S,_,_=run(lambda y:y,np.ones((1,1)),1,h,4000); e=max(e,abs(S[0]/refined(.5,1,h)-1))
chk('tau=1: quadratic attains the bound',e<1e-9,f'rel err {e:.1e}')
# 5. short adversarial climb
w=0
for t in (1,2,3):
    r=.8; h=r*hs(t); P=64; n=150*(t+1); p=randpw(rng,P)
    def score(p):
        gr,f,inf=pw(p); D=f(p['x'])-inf; S,_,_=run(gr,p['x'][None],t,h,n); return np.where(D>1e-2,S/refined(np.maximum(D,1e-2),t,h),0)
    q=score(p)
    for it in range(40):
        c={k:v+.95**it*rng.standard_normal(v.shape)*(rng.random(v.shape)<.3) for k,v in p.items()}
        c['s']=np.clip(c['s'],-1,1); c['s'][:,0]=np.clip(c['s'][:,0],.05,1); c['s'][:,-1]=np.clip(c['s'][:,-1],.05,1)
        qc=score(c); b=qc>q
        for k in p: p[k]=np.where(b.reshape((-1,)+(1,)*(p[k].ndim-1)),c[k],p[k])
        q=np.maximum(q,qc)
    w=max(w,q.max())
chk('adversarial climb',w<=1+1e-9,f'max sum/bound {w:.12f}')
# 6. variable delay in {0,1,2}, h=3/5 < h*(2)=0.618: exact divergence of period-4 pattern 0,1,2,2 on x^2/2
h=Q(3,5); x=[Q(1)]*3
M=[[Q(int(i==j)) for j in range(3)] for i in range(3)]
for d in (0,1,2,2):
    A=[[Q(0)]*3 for _ in range(3)]; A[0][0]=Q(1); A[0][d]-=h; A[1][0]=Q(1); A[2][1]=Q(1)
    M=[[sum(A[i][k]*M[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
tr=M[0][0]+M[1][1]+M[2][2]; c2=sum(M[i][i]*M[j][j]-M[i][j]*M[j][i] for i in range(3) for j in range(i))
det=(M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
p_1=-1-tr-c2-det   # char poly at z=-1; >0 there and -> -inf at z=-inf gives a real root < -1
p1=1-tr+c2-det     # at z=1; <0 gives a real root > 1
chk('variable delay diverges at h=3/5',p_1>0 or p1<0,f'p(-1)={p_1} p(1)={p1} M={[[str(a) for a in r] for r in M]}')
for hh in (0.58,0.6): 
    x=[1.,1.,1.]
    for k in range(4000):
        for d in (0,1,2,2): x=[x[0]-hh*x[d],x[0],x[1]]
    print('   h',hh,'|x| after 4000 periods',abs(x[0]))
# 7. variable delay, h+tau^2h^2<1: sum|g|^2 <= 2 D/eta
w=0
for t in (1,2,5):
    h=.999*(np.sqrt(1+4*t*t)-1)/(2*t*t)
    for nme,(g,x0,D) in fams(rng,100).items():
        x=x0.copy(); H=[]; S=0
        for k in range(1500):
            H.append(g(x)); H=H[-t-1:]; S=S+(H[-1]**2).sum(0); x=x-h*H[-1-rng.integers(0,len(H))]
        k=D>1e-3; w=max(w,(S*h/(2*np.maximum(D,1e-3)))[k].max())
chk('variable-delay guarantee',w<=1+1e-9,f'max ratio {w:.4f}')
sys.exit(0 if ok else 1)

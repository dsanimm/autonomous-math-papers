"""Checks for claim.md / proof.md. Exact rational arithmetic where stated. ~30-60 s, one thread."""
import itertools, math, random, sys
from fractions import Fraction as F
import networkx as nx
random.seed(7)
def masks(G):
    G=nx.convert_node_labels_to_integers(G);N=[0]*len(G)
    for u,v in G.edges():N[u]|=1<<v;N[v]|=1<<u
    return N
def brute(N):
    n=len(N);s1=s2=0
    for p in itertools.permutations(range(n)):
        seen=x=0
        for v in p:
            if not N[v]&seen:x+=1      # no neighbour came earlier
            seen|=1<<v
        s1+=x;s2+=x*x
    f=math.factorial(n);return F(s2,f)-F(s1,f)**2
def terms(N):
    n=len(N);a=[x.bit_count()+1 for x in N];ed={};p3={}
    for i in range(n):
        for j in range(i+1,n):
            if N[i]>>j&1: ed[i,j]=(F(1,a[i])-F(1,a[j]))**2
            else:
                c=(N[i]&N[j]).bit_count()
                for m in range(n):
                    if (N[i]&N[j])>>m&1: p3[frozenset((i,m,j))]=F(2,a[i]*a[j]*(a[i]+a[j]-c))
    return a,ed,p3
def packing(p3,n):
    T=[sum(1<<i for i in s) for s in p3];best=[]
    def rec(av,cur,i0):
        nonlocal best
        if len(cur)>len(best):best=cur
        if len(cur)+av.bit_count()//3<=len(best):return
        for i in range(i0,len(T)):
            if T[i]&av==T[i]:rec(av&~T[i],cur+[T[i]],i+1)
    rec((1<<n)-1,[],0)
    return [frozenset(i for i in range(n) if b>>i&1) for b in best]
def charges(pack,ed,p3):
    phi={T:F(0) for T in pack}
    for (i,j),d in ed.items():
        k=[T for T in pack if i in T and j in T]
        if k:phi[k[0]]+=d
        else:
            for T in pack:
                if i in T or j in T:phi[T]+=d/2
    for S,w in p3.items():
        k=[T for T in pack if len(S&T)>=2]
        assert len(k)<=1
        if k:phi[k[0]]+=w
        else:
            for T in pack:
                if S&T:phi[T]+=w/3
    return phi
def check(N,br=False):
    a,ed,p3=terms(N);V=sum(ed.values())+sum(p3.values(),F(0))
    if br: assert V==brute(N),'identity'
    pk=packing(p3,len(N));t=len(pk);assert (t==0)==(V==0)
    if not t:return None
    D=max(a);phi=charges(pk,ed,p3)
    assert sum(phi.values())<=V,'allocation'
    assert min(phi.values())>=F(11,36*D*D),'local bound'
    assert V>=F(11*t,36*D*D)
    return D,V*D*D/t
nb=0;lo={}
for G in nx.graph_atlas_g()[1:]:
    N=masks(G);r=check(N,len(N)<=6);nb+=1
    if r:lo[r[0]]=min(lo.get(r[0],F(99)),r[1])
print('all',nb,'graphs on 1..7 vertices ok (identity by brute force up to 6 vertices)')
print('min D^2 Var/t by D:',{d:str(x) for d,x in sorted(lo.items())})
for _ in range(6):
    N=masks(nx.gnp_random_graph(8,random.choice([.3,.5,.7]),seed=random.randrange(10**6)));check(N,True)
k=0
for _ in range(250):
    G=nx.gnp_random_graph(random.randint(8,11),random.choice([.15,.3,.5,.7,.85,.95]),seed=random.randrange(10**6));k+=check(masks(G)) is not None
print('random graphs: 6 identity checks at n=8,',k,'bound checks at n=8..11')
# known values from the literature: 2-dim torus 13/225 per vertex; rook's graph; hypercube
def V(G):
    a,ed,p3=terms(masks(G));return sum(ed.values())+sum(p3.values(),F(0))
assert V(nx.grid_2d_graph(7,7,periodic=True))==F(13*49,225)
n=5;assert V(nx.line_graph(nx.complete_bipartite_graph(n,n)))==F(n*n*(n-1),2*(2*n-1)**2)
assert V(nx.hypercube_graph(5))==F(2**4*4,36)
for D in range(3,40):  # extremal family
    G=nx.complete_graph(D);G.remove_edge(0,1);p=F(2,D*(D-1));assert V(G)==p*(1-p)
print('literature values and K_D minus an edge ok')
# Step 3 of the proof: the m(q-1) mixed sets are distinct P3s meeting T once
cnt=0
for _ in range(150):
    N=masks(nx.gnp_random_graph(16,random.choice([.3,.5,.7]),seed=random.randrange(10**6)));_,_,p3=terms(N)
    for S in random.sample(sorted(p3,key=sorted),min(10,len(p3))):
        w=next(x for x in S if sum(N[x]>>y&1 for y in S)==2);u,v=S-{w}
        nb_=lambda x:{y for y in range(16) if N[x]>>y&1}
        M=nb_(w)&nb_(u);P=nb_(w)-nb_(u)-{u};Q=nb_(u)-nb_(w)-{w};assert v in P
        fam=[]
        for x in (P|Q)-{v}:
            z,z2=(u,w) if x in P else (w,u)
            for y in M:fam.append(frozenset((x,y,z)) if N[x]>>y&1 else frozenset((x,z2,y)))
        assert len(set(fam))==len(fam)==len(M)*(len(P|Q)-1)
        assert all(f in p3 and len(f&S)==1 for f in fam);cnt+=1
print('mixed-set lemma ok on',cnt,'triples')
# Step 4 inequalities on a grid, D>=1e7
for D in (1e7,1e8,1e10,1e13):
    lo_a=max(2604.,math.sqrt(D/math.sqrt(2))-1);g=[lo_a*(D/lo_a)**(i/300) for i in range(301)]
    for a in g:
        a=min(a,D)
        assert 36*(a-7)/min(D,9*a)**3>=2/D**2*(1-1e-9)
        for j in range(201):
            b=min(D,a/3*9**(j/200))
            assert 2*(a-217)/(b*(1+b/D))+2*(b-217)/(a*(1+a/D))>=2-10416/D-1e-9
        E=min(D,a+216);assert D*D*2*(a-432)/(E*E*(a+864))>=2-5184/D-1e-9
print('step 3-4 inequalities ok on grid')
print('ALL CHECKS PASSED')

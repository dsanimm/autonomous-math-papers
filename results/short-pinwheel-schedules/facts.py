"""Stress test of the length argument (proof.md, Lemmas 1 and 2) on arbitrary start lists; integers only.
Item = (value, created_flag/order, ...). Ties: input items first, then created items in order of creation."""
import sys,random,itertools
def path(x,K,start_order=1):
    """fold path from list x to size K. returns states dict N->list, consumed created values list"""
    s=sorted((v,0) if not isinstance(v,tuple) else v for v in x);o=max([t for _,t in s]+[start_order-1])+1
    st={len(s):s};cons=[]
    while len(s)>K:
        a,b=s[0],s[1];cons+= [t[0] for t in (a,b) if t[1]]
        s=sorted(s[2:]+[(2*b[0],o)]);o+=1;st[len(s)]=s
    return st,cons
P=lambda s:sum(v for v,_ in s)-s[0][0]
def delta(s,K):
    g=len(s)-K;x1=s[1][0];return (min(2*x1,s[2*g][0]) if 2*g<len(s) else 2*x1)-x1
def check(x,K):
    st,cf=path(x,K);D={N:delta(s,K) for N,s in st.items() if N>K};A=max(D.values())
    if A==0: return None
    assert all(z<=2*A for z in cf),('F',x,cf,A)
    out=[]
    for N in D:
        s=st[N];gf=P(s)-P(st[K]);gt=None
        if N-K>=2:
            o=max(t for _,t in s)+1
            pre=[t[0] for M in st if M>N for t in st[M][:2] if t[1]]
            c1=[t[0] for t in s[:3] if t[1]]
            s2=sorted(s[3:]+[(3*s[2][0],o)]);t2,_=path(s2,K,o+1)
            gt=P(s)-P(t2[K])
        assert 3*max(gf,gt if gt is not None else gf)>=D[N],('gain',x,N)
        if D[N]==A and 3*gf<A:
            assert gt is not None and 3*s[2][0]<4*s[1][0]+0 or 3*s[2][0]<4*A+1e-9
            used=[t for M in t2 if M>K for t in t2[M][:2] if t[1]]
            for v,t in used:
                lim=4 if t==o else (2 if t<o else 3)
                assert v<=lim*A,('T',x,N,v,t,o,A)
            assert all(v<=2*A for v in c1)
            out.append(max([v for v,_ in used]+[0])/A)
    return max(cf+[0])/A,max(out+[0])
if __name__=='__main__':
    mf=mt=0;c=0
    for K,n,top in ((2,5,9),(2,6,7),(3,6,8),(3,7,6),(3,8,5),(4,8,5),(2,8,4)):
        for x in itertools.combinations_with_replacement(range(1,top+1),n):
            r=check(x,K);c+=1
            if r: mf=max(mf,r[0]);mt=max(mt,r[1])
    print('exhaustive',c,'max re-merged value / A: fold',mf,'triple',mt)
    rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 0)
    import time;t0=time.time();cr=0
    while time.time()-t0<40:
        K=rng.choice((2,3,4,8,8,9,11));n=rng.randrange(K+1,4*K+6);b=rng.choice((3,8,50,10**5))
        m=rng.choice((1,2,4,8))
        x=[rng.randrange(b,2*b+1)*2**rng.randrange(m)//rng.choice((1,1,1,2,3))+1 for _ in range(n)]
        if rng.random()<.5: x=[v for v in x for _ in range(2)][:n]
        r=check(x,K);cr+=1
        if r: mf=max(mf,r[0]);mt=max(mt,r[1])
    print('random',cr,'max: fold',mf,'triple',mt)

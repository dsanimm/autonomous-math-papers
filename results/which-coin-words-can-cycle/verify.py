"""Exact re-check (integers/Fractions only). Exit code 0 iff every check passes. ~1 min, one thread."""
import itertools, sys
from fractions import Fraction as F
from math import comb
from collections import defaultdict
bad=[]
def check(name,ok):
    print(('ok   ' if ok else 'FAIL ')+name,flush=True)
    if not ok: bad.append(name)
def overlaps(A,B): return [B[:k] for k in range(1,min(len(A),len(B))+1) if A[-k:]==B[:k]]
def bordered(w): return any(w[-k:]==w[:k] for k in range(1,len(w)))
def val(A,B,p):
    q=1-p; return sum((1/(p**s.count('1')*q**s.count('0')) for s in overlaps(A,B)),F(0))
def beats_at(A,B,p): return val(B,B,p)-val(B,A,p)-val(A,A,p)+val(A,B,p)>0
# --- second, independent route to the win probability: absorbing chain on prefixes
def win(A,B,p):
    P=sorted({w[:k] for w in (A,B) for k in range(len(w)+1)},key=len); T=[s for s in P if s not in (A,B)]
    def step(s,c):
        s+=c
        while s not in P: s=s[1:]
        return s
    ix={s:i for i,s in enumerate(T)}; n=len(T); M=[[F(0)]*(n+1) for _ in T]
    for s in T:
        r=M[ix[s]]; r[ix[s]]+=1
        for c,w in (('1',p),('0',1-p)):
            t=step(s,c)
            if t==A: r[n]+=w
            elif t!=B: r[ix[t]]-=w
    for i in range(n):
        j=next(j for j in range(i,n) if M[j][i]!=0); M[i],M[j]=M[j],M[i]
        d=M[i][i]; M[i]=[x/d for x in M[i]]
        for j in range(n):
            if j!=i and M[j][i]!=0:
                f=M[j][i]; M[j]=[x-f*y for x,y in zip(M[j],M[i])]
    return M[ix['']][n]
# --- exact sign on all of (0,1): for equal content, p^a q^b * difference is a form in p,q; t=p/q
def vec(s,a,b):
    i=s.count('1'); m=len(s); v=[0]*(a+b+1)
    for r in range(m+1): v[a-i+r]+=comb(m,r)
    return v
def sturm(c):
    c=[F(x) for x in c]
    while c[-1]==0:c.pop()
    while c[0]==0:c.pop(0)
    if len(c)==1:return 0
    S=[c,[k*c[k] for k in range(1,len(c))]]
    while len(S[-1])>1:
        r=S[-2][:]; g=S[-1]
        while len(r)>=len(g):
            f=r[-1]/g[-1]; s=len(r)-len(g)
            for k in range(len(g)): r[s+k]-=f*g[k]
            r.pop()
        while r and r[-1]==0:r.pop()
        if not r:break
        S.append([-x for x in r])
    ch=lambda z:sum(x*y<0 for x,y in zip([u for u in z if u],[u for u in z if u][1:]))
    return ch([s[0] for s in S])-ch([s[-1] for s in S])
memo={}
def positive(c):
    if c not in memo:
        nz=[x for x in c if x]
        memo[c]=bool(nz) and (min(nz)>0 or (nz[0]>0 and nz[-1]>0 and sturm(c)==0))
    return memo[c]
def diff(A,B,a,b):
    v=[0]*(a+b+1)
    for X,Y,s in ((B,B,1),(B,A,-1),(A,A,-1),(A,B,1)):
        for o in overlaps(X,Y):
            for i,x in enumerate(vec(o,a,b)): v[i]+=s*x
    return tuple(v)
def beats(A,B):
    a,b=A.count('1'),A.count('0'); assert (a,b)==(B.count('1'),B.count('0')); return positive(diff(A,B,a,b))
def words(a,b): return [''.join('1' if k in s else '0' for k in range(a+b)) for s in itertools.combinations(range(a+b),a)]
def graph(W): return {A:{B for B in W if B!=A and beats(A,B)} for A in W}
def has_cycle(G):
    G={k:set(v) for k,v in G.items()}
    while True:
        dead=[k for k,v in G.items() if not v]
        if not dead: return bool(G)
        for k in dead: del G[k]
        for v in G.values(): v.difference_update(dead)
def triangles(G): return sum(A in G[C] for A in G for B in G[A] for C in G[B])//3

ok=True
for n in (3,4,5):
    W=[''.join(w) for w in itertools.product('01',repeat=n)]
    for A,B in list(itertools.combinations(W,2))[::7]:
        for p in (F(1,7),F(1,2),F(4,5)):
            x=win(A,B,p); ok&=((x>F(1,2))==beats_at(A,B,p)) and ((x<F(1,2))==beats_at(B,A,p))
for A,B in (('110','01011'),('001','11010'),('1100','000'),('10','0011')):
    for p in (F(1,7),F(1,2),F(4,5)): x=win(A,B,p); ok&=(x>F(1,2))==beats_at(A,B,p)
check('overlap formula agrees with absorbing chain',ok)

ok=True; W=[''.join(w) for n in range(1,6) for w in itertools.product('01',repeat=n)]
for A,B in itertools.permutations(W,2):
    if A in B or B in A: continue
    if A.count('1')>B.count('1'): ok&=not beats_at(A,B,F(1,1000))
    if A.count('0')>B.count('0'): ok&=not beats_at(A,B,F(999,1000))
check('content lemma, all non-factor pairs of lengths 1..5',ok)

for n in range(2,9):
    for a in range(1,n):
        b=n-a; G=graph(words(a,b)); H=graph([w for w in G if not bordered(w)])
        g=min(a,b)>=2 and n>=5; h=min(a,b)>=3 and n>=8
        r=has_cycle(G)==g and (triangles(G)>0)==g and has_cycle(H)==h and (triangles(H)>0)==(h and (a,b)!=(4,4))
        check(f'content ({a},{b}): cycle={g}, unbordered cycle={h}',r)
def cyc(T): return len(set(T))==len(T) and all(beats(x,y) for x,y in zip(T,T[1:]+T[:1]))
check('(4,4) unbordered 4-cycle',cyc(('10111000','11100010','10110100','11010010')) and not any(map(bordered,('10111000','11100010','10110100','11010010'))))
orb=lambda w:min(w,''.join('10'[int(c)] for c in reversed(w)))
H=graph([w for w in words(4,4) if not bordered(w)]); cycles=[]
def dfs(path):
    for y in H[path[-1]]:
        if y==path[0]: cycles.append(tuple(path))
        elif y>path[0] and y not in path: dfs(path+[y])
for w in H: dfs([w])
print('     (4,4) unbordered cycles: (length, orbits) ->',sorted({(len(c),len({orb(w) for w in c})) for c in cycles}),'number',len(cycles))
check('(4,4) unbordered: no cycle has its words in distinct reversal-complement orbits; shortest has length 4',all(len({orb(w) for w in c})<len(c) for c in cycles) and min(map(len,cycles))==4)
for T in (('10100','01100','01010'),('101000','011000','001010'),('110010','101001','011100'),('1100010','1010100','1001100'),('11001010','10111000','10011100')):
    check('small triple '+' > '.join(T),cyc(T))
ok1=ok2=True
for a in range(2,13):
    for b in range(5,13):
        ok1&=cyc(('1'*a+'0'*b,'0'+'1'*(a-1)+'01'+'0'*(b-2),'00'+'1'*a+'0'*(b-2)))
        if a>=3:
            T=('1'*(a-1)+'0'*(b-1)+'10','10'+'1'*(a-2)+'0'*(b-3)+'100','100'+'1'*(a-1)+'0'*(b-2))
            ok2&=cyc(T) and not any(map(bordered,T)) and (a!=b or len({orb(w) for w in T})==3)
check('family 1, a=2..12, b=5..12',ok1); check('family 2 (unbordered), a=3..12, b=5..12',ok2)
T=('1111000010','1011100100','1001111000')
check('balanced length-10 triple beats at 9 biases by absorbing chain',all(win(x,y,F(i,10))>F(1,2) for i in range(1,10) for x,y in zip(T,T[1:]+T[:1])))
print('margins of that triple at p=.1,.5,.9:',[[round(float(win(x,y,F(i,10)))-.5,6) for x,y in zip(T,T[1:]+T[:1])] for i in (1,5,9)])
print('FAILED' if bad else 'ALL PASS',bad); sys.exit(bool(bad))

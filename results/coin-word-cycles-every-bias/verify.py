"""Exact re-check of claim.md. Needs sympy. Exits nonzero on failure. python -B verify.py"""
import sys, time
from fractions import Fraction as F
from itertools import product, combinations
from functools import lru_cache
import sympy as sp
t0=time.time(); p=sp.symbols('p')
def check(ok,msg):
    print(('ok   ' if ok else 'FAIL ')+msg, f'[{time.time()-t0:.1f}s]', flush=True)
    if not ok: sys.exit(1)
def ov(x,y): return [i for i in range(1,len(x)+1) if x[-i:]==y[:i]]
@lru_cache(None)
def num(a,b):
    """p^n q^n * [(bb-ba)-(aa-ab)]; positive iff a is likelier than b to come first"""
    n=len(a); e=0
    for s,x,y in((1,b,b),(-1,b,a),(-1,a,a),(1,a,b)):
        for i in ov(x,y):
            o=y[:i].count('1'); e+=s*p**(n-o)*(1-p)**(n-i+o)
    return sp.Poly(sp.expand(e),p)
q_=1-p
def always(a,b):
    """a beats b at every p in (0,1): exact, by root counting after removing endpoint zeros"""
    P=num(a,b)
    if P.is_zero or P.eval(sp.Rational(1,2))<=0: return False
    for f in (sp.Poly(p,p),sp.Poly(p-1,p)):
        while P.rem(f).is_zero: P=P.quo(f)
    return P.count_roots(0,1)==0
def words(n): return [''.join(t) for t in product('01',repeat=n)]
def cyc(c): return all(always(a,b) for a,b in zip(c,c[1:]+c[:1]))

# 0. the odds formula against an exact Markov-chain solve of the race
def race(a,b,x):
    pre=sorted({w[:i] for w in(a,b) for i in range(len(w)+1)},key=len)
    st=[s for s in pre if s not in(a,b)]; ix={s:i for i,s in enumerate(st)}; m=len(st)
    A=[[F(int(i==j)) for j in range(m)]+[F(0)] for i in range(m)]
    for s in st:
        for ch,pr in(('1',x),('0',1-x)):
            t=s+ch
            while t not in pre: t=t[1:]
            if t==a: A[ix[s]][m]+=pr
            elif t!=b: A[ix[s]][ix[t]]-=pr
    for i in range(m):
        k=next(r for r in range(i,m) if A[r][i]); A[i],A[k]=A[k],A[i]
        A[i]=[v/A[i][i] for v in A[i]]
        for r in range(m):
            if r!=i and A[r][i]: A[r]=[u-A[r][i]*v for u,v in zip(A[r],A[i])]
    return A[ix['']][m]
sg=lambda v:int(bool(v>0))-int(bool(v<0))
bad=cnt=0
for n in(2,3,4,5):
    for k,(a,b) in enumerate(combinations(words(n),2)):
        if n==5 and k%5: continue
        for x in(F(1,6),F(1,2),F(7,10)):
            cnt+=1; bad+= sg(race(a,b,x)-F(1,2))!=sg(num(a,b).eval(sp.Rational(x.numerator,x.denominator)))
check(bad==0,f'overlap formula agrees with Markov chain on {cnt} races')

# 1. all-bias relation for lengths 2..5, over ALL pairs
def allbias(n):
    out={}
    for a in words(n): out[a]=set()
    for a,b in combinations(words(n),2):
        if always(a,b): out[a].add(b)
        elif always(b,a): out[b].add(a)
    return out
def acyclic(out):
    alive=set(out)
    while alive:
        s=[a for a in alive if not out[a]&alive]
        if not s: return False
        alive-=set(s)
    return True
def tri(out): return [(a,b,c) for a in out for b in out[a] if a<b for c in out[b] if a<c and a in out[c]]
for n in(1,2,3,4): check(acyclic(allbias(n)),f'length {n}: no cycle of any size survives all biases')
T5=tri(allbias(5)); print('    ',sorted(T5)); check(len(T5)==6,'length 5: exactly six 3-cycles survive all biases')

# 2. a cycle for every n>=5
check(cyc(('10100','01100','01010')),'n=5 triple')
for c in range(3,16):
    check(cyc(('101'+'0'*c,'011'+'0'*c,'00101'+'0'*(c-2))),f'family n={c+3}')

# 3. every bias has a 3-cycle at length 4
A,B,C='0111','1101','1011'
check(sp.expand(num(A,B).as_expr()-p**2*q_**3*(1-2*p**2))==0 and always(B,C) and always(C,A),'0111>1101>1011>0111 exactly for p<1/sqrt2; complement covers p>1-1/sqrt2')

# 4. balanced, common border lengths, lengths 2,4,6: no strict cycle at any single bias
comp=lambda w:w.translate(str.maketrans('01','10'))
rc=lambda w:comp(w)[::-1]
def anybias(n,strict_orbits=True):
    grp={}
    for w in words(n):
        if 2*w.count('1')==n: grp.setdefault(tuple(ov(w,w)[:-1]),[]).append(w)
    found=set()
    for key,W in grp.items():
        roots=set()
        for a,b in combinations(W,2):
            P=num(a,b)
            if P.is_zero: continue
            for f,_ in P.factor_list()[1]:
                for (l,r),_ in f.intervals(eps=sp.Rational(1,10**15)):
                    if r>0 and l<1: roots.add((l,r))
        r=sorted(roots); pts=[sp.Integer(0)]+[(l+h)/2 for l,h in r]+[sp.Integer(1)]
        for l,h in zip(pts,pts[1:]):
            if h-l<sp.Rational(1,10**12): check(False,"root separation too small")
            x=(l+h)/2
            s={(a,b):sg(num(a,b).eval(x)) for a in W for b in W if a!=b}
            for c in product(W,repeat=3):
                if c[0]<c[1] and c[0]<c[2] and c[1]!=c[2] and s[c[0],c[1]]==s[c[1],c[2]]==s[c[2],c[0]]==1:
                    if not strict_orbits or len({min(w,rc(w)) for w in c})==3: found.add(c)
    return found
for n in(2,4,6): check(not anybias(n),f'balanced length {n}, common borders, distinct reverse-complement orbits: no cycle at any p')
print('     without the orbit condition, length 6 has',len(anybias(6,False)),'triples cycling at some p')
T=('00011110','10001011','01011100')
orb=lambda w:min(w,rc(w),comp(w),w[::-1])
check(cyc(T) and all(ov(w,w)[:-1]==[1] and w.count('1')==4 for w in T) and len(set(map(orb,T)))==3,'length 8 example cycles at every p')
print('ALL CHECKS PASSED')

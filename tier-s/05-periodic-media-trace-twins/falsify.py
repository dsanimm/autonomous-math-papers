"""Falsify using one carry-free integer product, without matching any decks."""
import json, itertools, math
from collections import defaultdict

def bracelet(w):
    return min(v[i:]+v[:i] for v in (w,w[::-1]) for i in range(len(w)))

def word(x):
    return ''.join('A'*i+'B' for i in x)

def trace(w):
    # A=diag(2**(k+1),1), B=[[R,1],[1,R**(k+1)]].
    k=w.count('B')
    r=k+1
    s=r*(len(w)-k+1)
    a,b,c,d=1,0,0,1
    for letter in w:
        if letter=='A':
            a,c=a<<r,c<<r
        else:
            a,b,c,d=(a<<s)+b,a+(b<<(s*r)),(c<<s)+d,c+(d<<(s*r))
    return a+d

def primitive(w):
    return w not in (w+w)[1:-1]

def swap(w):
    return w.translate(str.maketrans('AB','BA'))

def expected(k,m):
    if k!=6 or m%3: return set()
    t=m//3
    out=set()
    for u in range(t+1):
        for v in range(t+1):
            h,z=t-u,t-v
            if u==h or {u,h}&{v,z}:continue
            pair=frozenset(bracelet(word(g)) for g in [(u,v,h,u,h,z),(u,v,h,z,u,h)])
            assert len(pair)==2 and all(map(primitive,pair))
            out.add(pair)
    assert len(out)==((t+1)//2)*(t//2)
    return out

counts=defaultdict(int)
for k in range(1,7):
    for m in range(0,21):
        seen=defaultdict(set)
        for bars in itertools.combinations(range(m+k-1),k-1):
            ends=(-1,)+bars+(m+k-1,)
            x=tuple(b-a-1 for a,b in zip(ends,ends[1:]))
            counts['rooted_gaps']+=1
            if x!=bracelet(x):continue
            w=word(x)
            seen[trace(w)].add(bracelet(w))
            counts['bracelets']+=1
        actual={frozenset(z) for z in seen.values() if len(z)>1}
        assert actual==expected(k,m),(k,m,actual)
        counts['pairs']+=len(actual)
        counts['compositions']+=1
for k in (7,8,9):
    table=defaultdict(set)
    for pos in itertools.combinations(range(2*k),k):
        w=''.join('A' if i in pos else 'B' for i in range(2*k))
        table[trace(w)].add(min(bracelet(w),bracelet(swap(w))))
    n=sum(math.comb(len(x),2) for x in table.values())
    counts['balanced_nonexchange_pairs_'+str(2*k)]=n
    assert (n==0)==(k<=8)
for d in range(1,51):
    x,y='A','ABABB'
    u,v=(''.join(i*d for i in w) for w in (x+x+y+x+y+y,y+y+x+y+x+x))
    assert primitive(u) and primitive(v) and bracelet(u) not in (bracelet(v),bracelet(swap(v)))
    if d<=3: assert trace(u)==trace(v)
    counts['balanced_dilations']+=1
# Attempt to collapse the first non-swap pair by a local adjacent exchange.
a,b=sorted(next(iter(expected(6,9))))
for i in range(len(a)-1):
    if a[i]==a[i+1]:continue
    w=a[:i]+a[i:i+2][::-1]+a[i+2:]
    if bracelet(w) not in (a,b):
        assert trace(w)!=trace(a)
        counts['negative_controls']+=1
assert counts['negative_controls']>0
# Original equal-phase C12 pair must separate here. Also attack k=7,m=9.
assert trace('AAAABABBABBAABBB')!=trace('AAAABBABAABBBABB')
x,y='AAABABBABABBBABB','AAABABBBABBABABB'
assert x.count('A')==y.count('A')==7 and bracelet(x)!=bracelet(y) and trace(x)==trace(y)
# Independently check the block factorization on boundary and interior choices.
for u,v,h,z in [(0,1,2,1),(0,1,3,2),(1,0,2,3),(5,1,8,12),(0,3,6,3)]:
    g=(u,v,h,u,h,z)
    j=(u,v,h,z,u,h)
    for a in range(max(0,v-h),min(u,v)+1):
        X='A'*a+'B'+'A'*(v-a)
        Y='A'*(h-v+a)+'B'+'A'*(u-a)
        assert bracelet(X+X+Y+X+Y+Y)==bracelet(word(g))
        assert bracelet(Y+Y+X+Y+X+X)==bracelet(word(j))
        counts['block_realizations']+=1
counts['violations']=0
print(json.dumps(counts,indent=2))

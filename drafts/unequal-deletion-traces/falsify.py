"""Direct oracle: all equality patterns, including alphabets larger than four."""
from itertools import combinations
from collections import defaultdict
from dumb_verifier import bound
import json, csv

def words(n,x=(0,)):
    if len(x)==n:
        yield x
    else:
        for a in range(max(x)+2):
            yield from words(n,x+(a,))

def global_max(q,n):
    l=n-1
    if q==2:
        k=l//2
        return 2*k*(k-1+l%2)
    return (l-1)**2-(q==3)*(l-2)

def extremal(q,x):
    if q==2:
        d=''.join(str(int(i!=j)) for i,j in zip(x,x[1:]))
        t='10'*(len(d)//2)+'1' if len(d)%2 else '10'*(len(d)//2-1)+'11'
        return d in (t,t[::-1])
    return all(len(set(x[i:i+q]))==q for i in range(len(x)-q+1)) if q==3 else all(len(set(x[i:i+4]))==4 for i in range(len(x)-3))

patterns=tests=negative=0
for n in range(3,11):
    keep=[tuple(i for i in range(n) if i not in a) for a in combinations(range(n),3)
          if a[1]-a[0]==1 or a[2]-a[1]==1]
    assert len(keep)==(n-2)**2
    best=defaultdict(int)
    for x in words(n):
        patterns+=1
        b=len({tuple(x[i] for i in k) for k in keep})
        w=sum(a!=c for a,c in zip(x,x[1:]))
        for q in range(max(2,max(x)+1),n+2):
            tests+=1
            assert b<=bound(q,n,w),(x,q,b)
            best[q,w]=max(best[q,w],b)
            if n>=7 or (q==2 and n==6):
                assert (b==global_max(q,n))==extremal(q,x),(x,q,b)
        if n==7 and max(x)<=1 and b>n-2: negative+=1
    for q in range(2,n+2):
        for w in range(n): assert best[q,w]==bound(q,n,w)
assert negative>0
rows=list(csv.DictReader(open('search.csv')))
for r in rows:
    n,q,w=map(int,[r['n'],r['q'],r['w']])
    if q==2 and n>=6 or q>2 and n>=7:
        if int(r['size'])==global_max(q,n):
            expected=(1 if n%2==0 else 2) if q==2 else (2 if q==3 else 6)
            assert int(r['count'])==expected and extremal(q,r['example'])
# Test formulas independently across much larger lengths and sparse extremes.
large=0
for n in list(range(7,401))+[997,4096,10001]:
    for q in (2,3,4,9):
        a=[bound(q,n,w) for w in range(n)]
        assert max(a)==global_max(q,n) and a.count(max(a))==1
        large+=len(a)
print(json.dumps(dict(partitions=patterns,comparisons=tests,large_profile_entries=large,
                     binary_length7_beating_alternation=negative,violations=0)))

"""Independent exact oracle. Eliminate the dense augmented matrix, with no path sums."""
import itertools as it, math, json
from fractions import Fraction as F
from pathlib import Path

def cond2(word,u,v,b):
    n=len(word)
    rows=[[b*int(i==j)-(v if word[i] else u)*int(j==(i+1)%n)
           for j in range(n)]+[int(i==j) for j in range(n)] for i in range(n)]
    norm=sum(t*t for r in rows for t in r[:n])
    last=1
    for j in range(n):
        pivot=rows[j][j]
        if not pivot:
            assert j==n-1
            return None
        for i,r in enumerate(rows):
            if i==j:continue
            new=[(pivot*y-r[j]*z) for y,z in zip(r,rows[j])]
            assert all(y%last==0 for y in new)
            rows[i]=[y//last for y in new]
        last=pivot
    assert all(rows[i][j]==last*int(i==j) for i in range(n) for j in range(n))
    return F(norm*sum(t*t for r in rows for t in r[n:]),last**2)

def formula(n,k,u,v,b):
    d=math.gcd(n,k); p,q=n//d,k//d
    a=F(u,b)**2; x=F(v,u)**2; P=a**p*x**q
    if P==1:return None
    scale=(n+a*(n-k+k*x))/(1-F(u,b)**(n-k)*F(v,b)**k)**2
    lo=sum(a**l*x**(l*k//n)*(n+(x-1)*(l*k%n)) for l in range(n))
    if d==1:
        r=next(j for j in range(p) if (q*j+1)%p==0)
        B=a**r*x**((r*q+1)//p)
        g=B+P/B
    else:g=sum(P**j for j in range(1,d))
    return scale*lo,scale*(lo+g*(x-1)**2/x)

def classify(w):
    n=len(w); k=sum(w); d=math.gcd(n,k); p=n//d
    h=[(n*sum(w[:j])-k*j)//d for j in range(n)]
    width=max(h)-min(h)
    if width<p:return 0
    if d==1:
        if sorted(z-min(h) for z in h)==[0,*range(2,p),p+1]:return 1
    elif width==p and min(h.count(min(h)),h.count(max(h)))==1:return 1
    return 2

def check(n,k,u,v,b):
    predicted=formula(n,k,u,v,b)
    vals={}
    for ones in it.combinations(range(n),k):
        w=[int(i in ones) for i in range(n)]
        value=cond2(w,u,v,b)
        if predicted is None:assert value is None
        else:
            label=classify(w)
            assert (value==predicted[label] if label<2 else value>predicted[1]),(w,value,predicted)
        vals[value]=vals.get(value,0)+1
    d=math.gcd(n,k)
    if predicted:
        assert tuple(sorted(vals)[:2])==predicted
        assert [vals[z] for z in predicted]==[n//d,n*(1+(d>2))]
    return sum(vals.values()),predicted is None

if __name__=='__main__':
    stats=[]
    for triple in [(1,2,1),(1,2,3),(1,4,2),(99,101,100),(2,7,3)]:
        stats0=[check(n,k,*triple) for n in range(4,12) for k in range(2,n-1)]
        stats.append(dict(weights=triple,slices=len(stats0),matrices=sum(v for v,s in stats0),
                          singular=sum(v for v,s in stats0 if s)))
    # Attack stabilizer case with nonprimitive cuts. Include equality and ties at d=2.
    cuts=0
    for d in range(2,17):
        for mask in range(1,2**d-1):
            w=mask|(mask<<d)
            c=[(mask & ~(w>>t)).bit_count() for t in range(1,d)]
            assert all(j<=s for j,s in enumerate(it.accumulate(c),1))
            assert (max(c)==1 and min(c)==1)==(mask.bit_count() in {1,d-1})
            cuts+=1
    result=dict(suites=stats,cuts=cuts,violations=0)
    Path('falsification.json').write_text(json.dumps(result,indent=2))
    print(result)

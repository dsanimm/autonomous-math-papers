"""Exact finite checks for 'How strong can a circle of coin words be?'.

Python 3.10+ standard library. Run with assertions enabled.
The enumeration uses neither sampled biases nor floating-point arithmetic.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations

flip = str.maketrans("01","10")

def orbit(s):
    c = s.translate(flip)
    return min(s,c,s[::-1],c[::-1])

def borders(s):
    return tuple((j,s[:j].count("1")) for j in range(1,len(s)) if s[-j:]==s[:j])

def necklaces(h):
    for ones in combinations(range(1,h),h//2):
        word = "".join("1" if i in ones else "0" for i in range(h))
        if all(word < word[i:]+word[:i] for i in range(1,h)):
            yield word

def collect(h):
    # One representative for each rotation of the period. The cut
    # positions are increasing, so each cyclic order is counted once.
    found = defaultdict(dict)
    total = defaultdict(int)
    m = h//2
    count = 0
    for z in necklaces(h):
        count += 1
        s = z*3
        for r in range(0,h,2):
            groups = defaultdict(list)
            for i in range(h):
                w = s[i:i+h+r]
                if w.count("1")*2!=h+r:
                    continue
                b = borders(w)
                groups[tuple(k for k,v in b)].append((i,b,orbit(w)))
            for group in groups.values():
                for (i,A,X),(j,B,Y),(k,C,Z) in combinations(group,3):
                    if max(j-i,k-j,h+i-k)>=m or len({X,Y,Z})<3:
                        continue
                    blocks = s[i:j],s[j:k],s[k:h+i]
                    shape = tuple(sorted((max(t.count("1"),t.count("0")),min(t.count("1"),t.count("0"))) for t in blocks))
                    for strict in range(1+(A==B==C)):
                        found[r,strict].setdefault(shape,(z,i,j,k))
                        total[r,strict] += 1
    return count,found,total

def margin(f,v):
    return (f-v/f)/(2*(2-f-v/f))

def score(h,shape,a):
    t = a*(1-a)
    f = min(a**k*(1-a)**l for k,l in shape)
    return margin(f,t**(h//2))

def predicted(n,strict):
    if n%12 in ((2,) if strict else (0,2,8)): return F(1,83)
    if n%8==2: return F(1,92)
    if n%10 in ((2,) if strict else (0,2)): return F(1,101)
    if n%12 in ((0,10) if strict else (10,)): return F(65,12928)
    if not strict or n%14 not in (8,12): return F(73,19505)
    return F(2,733)


# Three cuts at offsets 0, 6, 12, each block with three ones.
witnesses = {
    "011100011010011001": (2,8,14),
    "011010101001100110": (16,),
    "011010100110101001": (10,),
    "010110101001101001": (4,),
    "010011001011000111": (0,6,12),
}


def race(x,y,p):
    """Direct payout formula, including any short, accidental overlaps."""
    def payout(u,v):
        return sum(1/(p**v[:j].count("1")*(1-p)**v[:j].count("0"))
                   for j in range(1,len(u)+1) if u[-j:]==v[:j])
    a = payout(x,x)-payout(x,y)
    b = payout(y,y)-payout(y,x)
    assert a>0 and b>0
    return (b-a)/(2*(a+b))


def words(z,cuts,n):
    s = z*(n//len(z)+2)
    return tuple(s[i:i+n] for i in cuts)


def stream_win(x,y,p):
    """Solve the shared-coin absorbing chain by sparse rational elimination."""
    prefixes = {w[:j] for w in (x,y) for j in range(len(w))}
    index = {w:i for i,w in enumerate(sorted(prefixes,key=lambda t:(len(t),t)))}
    rows = []
    for w,i in index.items():
        # Unknown i is the probability of eventually finishing x first.
        # Move the two successor terms to the left. Index -1 holds constants.
        row = {i:F(1)}
        for bit,weight in (("1",p),("0",1-p)):
            dest = w+bit
            if dest==y:
                continue
            if dest==x:
                j = -1
            else:
                while dest not in index:
                    dest = dest[1:]
                j = index[dest]
            row[j] = row.get(j,0)-weight
        rows.append(row)
    for i in range(len(rows)-1,0,-1):
        eq = rows.pop()
        pivot = eq.pop(i)
        for row in rows:
            a = row.pop(i,None)
            if a:
                factor = a/pivot
                for j,c in eq.items():
                    row[j] = row.get(j,0)-factor*c
    return -rows[0].get(-1,0)/rows[0][0]


def finite_example():
    for n in (14,242):
        triple = words("001011010011",(1,5,9),n)
        assert len(set(map(orbit,triple)))==3
        assert len(set(map(borders,triple)))==1
        assert all(w.count("1")==n//2 for w in triple)
        for p in (F(1,3),F(1,2),F(2,3)):
            for x,y in zip(triple,triple[1:]+triple[:1]):
                assert stream_win(x,y,p)-F(1,2)==race(x,y,p)
    gap = F(1,83)-race(*triple[:2],F(2,3))
    assert 3<gap*10**80<4
    print("shared-stream automata, 18 exact comparisons, finite gap at n=242")


def baseline():
    checked=set()
    for z,residues in witnesses.items():
        assert len(z)==18 and z not in (z+z)[1:-1]
        assert all(z[j:j+6].count("1")==3 for j in (0,6,12))
        for r in residues:
            checked.add(r)
            for n in (18+r, 18*13+r):
                triple = words(z,(0,6,12),n)
                assert all(w.count("1")==n//2 for w in triple)
                assert len(set(map(orbit,triple)))==3
                assert len(set(map(borders,triple)))==1
                if n>=232:
                    for p in (F(1,3),F(1,2),F(2,3)):
                        t=p*(1-p)
                        for x,y in zip(triple,triple[1:]+triple[:1]):
                            error=abs(race(x,y,p)-margin(t**3,t**9))
                            assert error < 18*F(2,3)**(n-17)
    assert checked==set(range(0,18,2))
    print("period 18 covers every even residue")


def table():
    counts = {4:(1,0,0),6:(3,0,0),8:(8,4,4),10:(25,44,28),
              12:(75,448,320),14:(245,2848,2084)}
    best={}
    for h,want in counts.items():
        count,found,total=collect(h)
        got=(count, *(sum(v for (r,u),v in total.items() if u==s) for s in (0,1)))
        assert got==want
        print("period, necklaces, common borders, equal means",h,*got)
        for r in range(0,h,2):
            for strict in (0,1):
                best[h,r,strict]=max((score(h,sh,F(1,3)) for sh in found[r,strict]),
                                      default=F(0))
    for strict in (0,1):
        profile = []
        for n in range(0,840,2):
            value=max([F(2,733)]+[best[h,n%h,strict] for h in counts])
            assert predicted(n,strict)==value, (n,strict,value)
            profile.append(value)
        least=next(2*j for j in range(1,len(profile)+1) if profile==profile[j:]+profile[:j])
        assert least == (840 if strict else 120)
        print("equal means required",bool(strict),"period in letters",least,
              "range",min(profile),max(profile))
    t=F(2,9)
    eta=margin(t**3,t**9)
    err=18*F(2,3)**(232-20)
    assert eta==F(2,733) and eta-err>F(1,510)
    assert F(2,3)*eta+err<eta-err and err<F(1,10**30)

def block(size,tag,tail):
    spare=size-5-len(tag)-len(tail)
    assert spare>=0 and spare%2==0
    return "00001"+tag+"01"*(spare//2)+tail


def unbordered():
    def overlaps(x,y):
        return [j for j in range(1,len(x)) if x[j:]==y[:-j]]
    for n in range(48,170,2):
        k,r=divmod(n,6)
        d=2*k+(r>0)
        a=block(d,"0101","011011" if r else "0110111")
        b=block(d,"0110","01110111" if r else "0110111")
        c=block(n-2*d,"1001","0110111")
        cuts=(0,len(a),len(a)+len(b))
        triple=words(a+b+c,cuts,n)
        assert all(len(w)==n and not borders(w) and w.count("1")==n//2 for w in triple)
        assert len(set(map(orbit,triple)))==3
        for x,y,t in zip(triple,triple[1:]+triple[:1],(a,b,c)):
            assert overlaps(x,y)==[len(t)] and overlaps(y,x)==[n-len(t)]
            for p in (F(1,3),F(1,2),F(2,3)):
                f=p**t.count("1")*(1-p)**t.count("0")
                assert race(x,y,p)==margin(f,(p*(1-p))**(n//2))
    print("unbordered constructions and direct payouts, even n from 48 through 168")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    baseline()
    finite_example()
    table()
    unbordered()

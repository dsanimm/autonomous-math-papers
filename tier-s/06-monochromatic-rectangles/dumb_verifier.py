"""Check the complete finite witness set for the eight-row theorem."""
import itertools, json, math, sys
from pathlib import Path
def check(ok):
    if not ok:
        raise ValueError("invalid certificate")
def loads(w):
    return sorted(sum((x>>i&1)==(x>>j&1)==c for x in w)
                  for i,j in itertools.combinations(range(8),2) for c in (0,1))
def target(n):
    q,h=divmod(12*n,56)
    if h==4:
        return [q-1]*4+[q]*44+[q+1]*8
    if h==52:
        return [q]*8+[q+1]*44+[q+2]*4
    return [q]*(56-h)+[q+1]*h
def verify(data):
    check(type(data)==list and len(data)==21)
    for n,s in enumerate(data,1):
        w=bytes.fromhex(s)
        check(len(w)==n and bytes(sorted(w)).hex()==s)
        check(all(x.bit_count()==4 for x in w))
        z=loads(w)
        if n<8:
            m=n*(n-1)
            q,h=divmod(8*((n-1)**2//4),m or 1)
            check(sum(math.comb(t,2) for t in z)==m*math.comb(q,2)+h*q)
        else:
            check(z==target(n))
            check(target(n+14)==[t+3 for t in z])
        if n==14:
            check(z==[3]*56)
if __name__=='__main__':
    verify(json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'certificate.json').read_text()))
    print('PASS')

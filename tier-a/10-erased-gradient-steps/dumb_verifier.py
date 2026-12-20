import json, sys
from fractions import Fraction as Q
from pathlib import Path

def check(ok):
    if not ok:
        raise SystemExit("invalid certificate")

grid = ['1001/1000','11/10','6/5','1233703757/1000000000','616851879/500000000',
        '5/4','3/2','2','3','10','100','1000']
rows = json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'certificate.json').read_text())
domain = [(k,Q(v)) for k in range(2,8) for v in grid]
check(len(rows)==len(domain))
for row,(k,K) in zip(rows,domain):
    check(type(row[0]) is int and row[:2]==[k,str(K)] and len(row)==9)
    x,y,L,R,I,lo,hi = map(Q,row[2:])
    check(row[2:]==list(map(str,(x,y,L,R,I,lo,hi))))
    check(1/K < y < x < 1)
    B = ((K-1)/(K+1))**(k+1)
    check(L==(1-x)*(1-y)**k and R==(K*x-1)**k*(K*y-1))
    peak = (k/y+1/x)/(k+1)
    check(I==(x*peak-1)**k*(1-y*peak))
    # For ratios <= x/y, the endpoint envelope is at least min(B,L,R).
    # For larger ratios the increasing interior maximum is at least I.
    check(lo==min(B,L,R,I) and hi==min(B,max(L,R,I)))
    check(0 < lo <= hi <= lo*(1+Q(1,10**18)))
    gain = k==2 or (k==3 and K<=Q(1233703757,10**9))
    check(hi<B if gain else min(L,R,I)>B)
for n,a,b,l,r in [(1233703757,978966611392,821399058486,-44,-7),
                  (1233703758,978966611285,821399057858,280,352)]:
    K,x,y = Q(n,10**9),Q(a,10**12),Q(b,10**12)
    B = ((K-1)/(K+1))**4
    peak = (3/y+1/x)/4
    for Z in [(1-x)*(1-y)**3,(K*x-1)**3*(K*y-1),(x*peak-1)**3*(1-y*peak)]:
        check(l < 10**12*(Z/B-1) < r)
print("OK",len(rows))

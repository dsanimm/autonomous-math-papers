if not __debug__: raise RuntimeError("Run without -O")
from collections import Counter
def windows(w,k):
    return Counter((w+w)[i:i+k] for i in range(len(w)))
def signs(w,p,q):
    r,s,t=[1,0,0],[0,1,0],[0,0,1]
    for letter in w:
        delayed=s if letter=='1' else t
        r,s,t=([q*x-p*y for x,y in zip(r,delayed)],
               [q*x for x in r],[q*x for x in s])
    assert r[2]==s[2]==t[2]==0
    d=q**len(w)
    T=(r[0]+s[1])*d
    E=r[0]*s[1]-r[1]*s[0]
    return ''.join('+' if x>0 else '-' if x<0 else '0'
                   for x in (d*d-T+E,d*d+T+E,d*d-E))
U,V='1122','11222'
for n,h,p,q in [(2,0,193,320),(2,1,387,640),(8,0,200611,327680)]:
    X=U*n+V+U*(n+h)+V
    Y=U*(n-1)+V+U*(n+1+h)+V
    assert len(X)==len(Y)==8*n+10+4*h
    assert 5*p>3*q and p*p+p*q<q*q
    k=4*n+3
    assert windows(X,k)==windows(Y,k)
    assert windows(X,k+1)!=windows(Y,k+1)
    if h: assert all(w not in (w+w)[1:-1] for w in (X,Y))
    assert signs(X,p,q)==('+-+' if h else '-++')
    assert signs(Y,p,q)=='+++'
print("ALL THEOREM WITNESSES VERIFIED EXACT")

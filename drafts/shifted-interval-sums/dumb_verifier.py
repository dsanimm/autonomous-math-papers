"""Integer replay of separation identities and sharpness witnesses."""
import json, sys
from pathlib import Path
def check(ok):
    if not ok: raise ValueError("invalid certificate")
def verify(path):
    raw=Path(path).read_text(encoding="ascii")
    data=json.loads(raw)
    check(raw==json.dumps(data,separators=(',',':'))+'\n')
    proofs,rows=data
    check(len(proofs)==2 and len(rows)==312)
    for mode,weights in enumerate(proofs):
        check(len(weights)==4 and all(type(w) is int and w>=0 for w in weights))
        for i in range(8):
            x,y,a,k,t,b,u,z=[int(i==r) for r in range(8)]
            c=k+z-t-a
            slacks=[x-u+z-2*a,k+z-2*c-y-u,k-2*t-z-(1-mode)*b,u-mode*b]
            check(sum(w*s for w,s in zip(weights,slacks))==x-y-z-b-u)
    it=iter(rows)
    for b in range(1,5):
        for t in range(1,13):
            for L in range(1,t+1):
                k=max(2*t+b+1,2*b+t+(t+L-1)//L)
                q=2+(t+L+b)%4
                row=next(it)
                holes=row[5]
                check(all(type(x) is int and b<x<k-b for x in holes))
                check(holes==sorted(set(holes)) and len(holes)==t)
                A=sorted(set(range(k+1))-set(holes))
                check(max(y-x-1 for x,y in zip(A,A[1:]))==L)
                S={0}
                h=[]
                for j in range(L+1):
                    S={x+a for x in S for a in A}
                    h.append((j+1)*k+1-len(S))
                    check(h[-1]==t//L*max(0,L-j*b)+max(0,t%L-j*b))
                m=q*k
                reach=1
                for a in A:
                    for _ in range(q+3): reach|=reach<<(m+a)
                mask=(1<<m)-1
                check((reach>>((q+2)*m))&mask==mask)
                g=(q+2)*m-(reach&((1<<((q+2)*m))-1)).bit_count()
                check(g==k*q*(q+1)//2-q+sum(h[:q+1]))
                check(json.dumps(row)==json.dumps([k,b,t,L,q,holes,h,g]))
if __name__=="__main__":
    verify(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("certificate.json"))
    print("PASS")

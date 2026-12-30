"""Exact replay of every witness and a small independent exhaustive prefix."""
import sys,json,itertools as it

V=[(1,)+v for v in it.product([1,-1],repeat=3)]
D=[[abs(sum(a*b for a,b in zip(v,u))) for v in V] for u in V]
def check(test):
    if not test: raise ValueError('invalid certificate')
def gram(c):
    n=sum(c)
    f=2*n-max(sum(w*k for k,w in zip(row,c)) for row in D)//2
    g=[[sum(w*v[i]*v[j] for v,w in zip(V,c)) for j in range(4)] for i in range(4)]
    # Newton identities for det(t I - G).
    p,tr,m=[1],[0],g
    for k in range(1,5):
        tr.append(sum(m[i][i] for i in range(4)))
        p.append(-sum(p[i]*tr[k-i] for i in range(k))//k)
        if k<4: m=[[sum(a*b for a,b in zip(row,col)) for col in g] for row in m]
    return f,p
def target(n,f):
    q,r=divmod(f,4); d=n-f
    if d>0: return 4*q+2*(d+1),4*((d-1)**2+d*r)
    return (n,12) if n%4==0 and d%2 else (4*((n+3)//4),0)
def signs(p,a,b):
    def s(x,y):
        if y<0: return -s(-x,-y)
        if x>=0: return int(x+y*b>0)
        return (b*y*y>x*x)-(b*y*y<x*x)
    out=[]
    for k in range(4):
        x=y=0
        for v in p: x,y=a*x+b*y+v,x+a*y
        out.append(s(x,y))
        p=[v*(4-k-i) for i,v in enumerate(p[:-1])]
    return out
if __name__=='__main__':
    rows=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'certificate.json'))
    keys=[(n,f) for n in range(4,33) for f in range(5*n//4+1) if 5*n-4*f!=1 and (5*n!=4*f or (f-n)%2==0)]
    check(type(rows)==list and len(rows)==len(keys))
    for row,(n,f) in zip(rows,keys):
        check(len(row)==17 and all(type(z)==int for z in row))
        c,p=row[2:10],row[12:]
        check(min(c)>=0 and sum(c)==n and row[:2]==[n,f] and gram(c)==(f,p))
        check(tuple(row[10:12])==target(n,f))
        t=signs(p,*target(n,f)); check(t[0]==0 and min(t)>=0)
    for n in range(4,6):
        for v in it.combinations_with_replacement(range(8),n):
            f,p=gram([v.count(j) for j in range(8)])
            check((n,f) in keys and min(signs(p,*target(n,f)))<=0)
    print('PASS',len(rows),'witnesses, exhaustive n=4..5')

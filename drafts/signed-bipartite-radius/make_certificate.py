"""Build integer witnesses, independently compute charpolys by Leibniz expansion."""
import itertools as it,json,csv,math
V=[(1,)+v for v in it.product([1,-1],repeat=3)]
def balanced(t):
    return [t//4+(i<t%4) for i in range(4)]
def witness(n,f):
    h=f-n
    if h<0: x=[-h,0,0,0]
    else: x=balanced(2*h+h%2)
    y=balanced(n-sum(x))
    groups=[iter(x),iter(y)]
    c=[next(groups[v.count(-1)%2]) for v in V]
    g=[[sum(w*u[i]*u[j] for u,w in zip(V,c)) for j in range(4)] for i in range(4)]
    p=[0]*5
    for perm in it.permutations(range(4)):
        t=[(-1)**sum(a>b for i,a in enumerate(perm) for b in perm[i+1:])]
        for i,j in enumerate(perm):
            t=[(i==j)*a-g[i][j]*b for a,b in zip(t+[0],[0]+t)]
        p=[a+b for a,b in zip(p,t)]
    q,r=divmod(f,4)
    a,b=(4*q+2*(1-h),4*((h+1)**2-h*r)) if h<0 else (n+(-n)%4,12 if n%4==0 and h%2 else 0)
    return [n,f,*c,a,b,*p]
rows=[]
with open('search.csv') as fp:
    stats=list(csv.DictReader(fp))
for n in range(4,33):
    assert sum(int(z['counts']) for z in stats if int(z['n'])==n)==math.comb(n+7,7)
for z in stats:
    assert int(z['minimizers'])>0
    rows.append(witness(int(z['n']),int(z['f'])))
open('certificate.json','w').write('[\n'+',\n'.join(map(json.dumps,rows))+'\n]\n')

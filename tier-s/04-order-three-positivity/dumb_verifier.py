import json,sys
from fractions import Fraction as F
from math import comb as C, factorial
from pathlib import Path
def check(p):
    if not p: raise ValueError("invalid certificate")
w=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('certificate.json')).read_text())
t=F(19,20)
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def row(k): return [0]+[F(C(k-1,j-1))/t**j for j in range(1,9)]
M=[[sum(C(j,h)*C(8-j,k-h)*(-t)**(k-h) for h in range(k+1)) for j in range(9)] for k in range(5)]
A=M[:4]+list(map(row,[1,2,3,5,9]))
check(set(w)=={'active','dual','columns'} and w['active']==[1,2,3,5,9])
y=list(map(F,w['dual']))
check(len(y)==9 and max(y[4:])<0 and [dot(y,c) for c in zip(*A)]==[1]+[0]*8)
V=[list(map(F,c)) for c in w['columns']]
check(len(V)==4 and all(len(c)==9 for c in V))
for a in V:
    check(all((-1)**j*a[j]>0 for j in range(4,9)) and all(dot(z,a)==0 for z in A[4:]))
    v=[dot(row(k),a) for k in range(1,18)]
    check(min(v)>=0 and [k+1 for k,x in enumerate(v) if x==0]==w['active'])
    v=v[9:]
    while v:
        check(v[0]>0)
        v=[b-a for a,b in zip(v,v[1:])]
def g(x): return 37603000*x**3-1368564450*x**2+14745611070*x-40632586851
def p(x): return 5355500*x**3-223710900*x*x+3174815010*x-15614006499
l,h=F(169,10),F(423,25)
check(max(g(l),g(h))<0 and 6*37603000*l>2*1368564450)
check(p(F(16918,1000))<0<p(F(16919,1000)))
check(3*5355500*l*l-2*223710900*l+3174815010>0 and 6*5355500*l>2*223710900)
for u in range(5):
    r=(F(169,10)+F(423,25)*u)/(1+u)
    a=[dot(c,[u**i for i in range(4)])/(1+u)**3 for c in zip(*V)]
    b=[sum(C(8,h)*(-t)**h*r**(k-h)/factorial(k-h) for h in range(k+1)) for k in range(5)]
    check([dot(z,a) for z in M[:4]]==b[:4])
    check(a[0]==1-F(5355500*r**3-223710900*r*r+3174815010*r,15614006499))
    check(dot(M[4],a)-b[4]==-r*g(r)/902472000)
print("PASS")

"""Outward integer bounds for all grid endpoints, with exact special-angle ties."""
import ast,csv,functools,itertools,json,math,runpy
from pathlib import Path
v=runpy.run_path('dumb_verifier.py')
P,pi,asin,div=(v[k] for k in ('P','pi','asin','div'))
@functools.lru_cache(None)
def angle(x,b,u):
    if x<0: return -angle(-x,b,1-u)
    return asin(div(x*P,b,u),u)
def cell(args):
    l,r=[sum(angle(x,b,u) for x,b in args) for u in (0,1)]
    # Accumulate exact multiples of pi/6 where possible.
    sixths={-2:-3,-1:-1,0:0,1:1,2:3}
    if all(2*x%b==0 for x,b in args):
        n=sum(sixths[2*x//b] for x,b in args)
        if n%12==0: return n//12,True
    j=l//(2*pi[0])
    for k in range(j-1,j+2):
        if max(2*k*p for p in pi)<l and r<min(2*(k+1)*p for p in pi): return k,False
    raise ArithmeticError(args)
out=[]
for row in csv.DictReader(open('search.csv')):
    m,p,b=map(int,(row['m'],row['p'],row['b']))
    alphabet=ast.literal_eval(row['grid_in_milli'])
    tied=[]; deficient=ties=total=patterns=0; least=1001
    for f in itertools.combinations_with_replacement(alphabet,m):
        patterns+=1
        d,e=min(1000*b,1000+f[0]),min(1000*b,1000-f[-1])
        (i,t1),(j,t2)=[cell([(x+t,1000) for x in f]+[(t,1000*b)]) for t in (-d,e)]
        weight=math.factorial(m)//math.prod(math.factorial(len(list(a))) for _,a in itertools.groupby(f))
        total+=weight
        if t1 or t2:
            ties+=weight
            tied.append([f,i if t1 else None,j if t2 else None])
        if j-i-int(t2)<p:
            least=min(least,max(map(abs,f)))
            deficient+=weight
    if [total,deficient,ties,least]!=[int(row[k]) for k in ('words','deficient','near_endpoints','least_deficient_milli')]: raise ValueError(row)
    out.append(dict(m=m,p=p,b=b,patterns=patterns,total=total,deficient=deficient,ties=ties,exact=tied,least=least))
Path('grid_check.json').write_text(json.dumps(out,indent=2))
print(out)

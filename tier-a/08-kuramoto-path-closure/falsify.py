"""Independent quotient enumeration and two-variable boundary attack. Requires mpmath."""
import ast, csv, json, itertools, math, functools, collections
from pathlib import Path
import mpmath as mp
mp.mp.dps=80
tau=2*mp.pi
def arg(x,b=1):
    return mp.atan2(x,mp.sqrt((b-x)*(b+x)))
@functools.lru_cache(None)
def milli(x,b):
    return arg(mp.mpf(x),b)
def count(l,u):
    # Explicit lattice points with near-zero residuals treated as endpoints.
    return sum(l+mp.mpf('1e-65')<j*tau<u-mp.mpf('1e-65') for j in range(int(mp.floor(l/tau)),int(mp.ceil(u/tau))+1))
cert={(m,p,b):k for m,p,b,k in json.loads(Path('certificate.json').read_text())}
def bracket(m,p,b):
    k=cert[m,p,b]
    return 1-mp.mpf(k+1)/(10**12+1),1-mp.mpf(k)/(10**12+1)
grids=[]
for row in csv.DictReader(open('search.csv')):
    m,p,b=map(int,(row['m'],row['p'],row['b']))
    grid=ast.literal_eval(row['grid_in_milli'])
    lower,upper=bracket(m,p,b)
    stats=[0]*4
    patterns=0
    for f in itertools.combinations_with_replacement(grid,m):
        # Start the cycle at the closing edge. Reconstruct edge flows from nodal injections.
        inj=[f[0]]+[y-x for x,y in zip(f,f[1:])]+[-f[-1]]
        offsets=list(itertools.accumulate(inj))
        edges=list(zip(offsets,[1000]*m+[1000*b]))
        left=max(-cap-x for x,cap in edges)
        right=min(cap-x for x,cap in edges)
        l,u=(mp.fsum(milli(x+t,cap) for x,cap in edges) for t in (left,right))
        near=any(abs(y/tau-mp.nint(y/tau))<mp.mpf('1e-65') for y in (l,u))
        rad=mp.mpf(max(map(abs,f)))/1000
        if lower<=rad<=upper: raise ValueError(f)
        bad=count(l,u)<p
        if bad and rad<lower: raise ValueError((f,p,b))
        weight=math.factorial(m)//math.prod(math.factorial(z) for z in collections.Counter(f).values())
        patterns+=1
        for j,val in enumerate((True,rad<lower,bad,near)): stats[j]+=weight*int(val)
    if stats!=[int(row[k]) for k in ('words','below_boundary','deficient','near_endpoints')]:
        raise ValueError((m,b,stats))
    grids.append(dict(m=m,b=b,p=p,multisets=patterns,words=stats[0],endpoint_ties=stats[3]))
# Independently solve for simultaneous endpoint hits instead of using the scalar formula.
solved=attacks=0
eps=mp.mpf('1e-36')
for m,p,b in cert:
    lo,hi=bracket(m,p,b)
    q=m-2
    def extrema(r,x):
        d=1-r
        l=arg(-d,b)-mp.pi/2+arg(2*r-1)
        u=arg(d,b)+mp.pi/2+arg(1-2*r)
        if m<6: return l+q*arg(2*r-1),u+q*mp.pi/2
        return l+q*arg(x-d),u+q*arg(x+d)
    if m<6:
        r=mp.findroot(lambda r: extrema(r,r)[0],(lo,hi))
        x=r
    else:
        def system(r,x):
            l,u=extrema(r,x)
            return l+tau*(p//2),u-tau*((p+1)//2)
        r,x=mp.findroot(system,((lo+hi)/2,mp.sin((p%2)*mp.pi/q)*mp.sqrt(1-(1-lo)**2)))
    if not lo<r<hi or abs(x)>r or count(*extrema(r,x))!=p-1: raise ValueError((m,p,b,r,x))
    solved+=1
    for dr in (-eps,eps):
        rr=r+dr
        l,u=extrema(rr,min(x,rr))
        if (count(l,u)<p)!=(dr>0): raise ValueError((m,p,b,dr))
        attacks+=1
    # Perturb the equality pattern at exactly fixed radius. Both directions and
    # mean-preserving splits should recover the missing winding.
    if m>=6:
        for z in (mp.mpf('1e-25'),-mp.mpf('1e-25'),mp.mpf('1e-6'),-mp.mpf('1e-6')):
            for split in (False,True):
                l,u=extrema(r,x)
                for a in ([z,-z] if split else [z]):
                    l+=arg(x+a-(1-r))-arg(x-(1-r))
                    u+=arg(x+a+(1-r))-arg(x+(1-r))
                if count(l,u)<p: raise ValueError((m,p,b,z,split))
                attacks+=1
    # The closing edge can itself saturate for one-sided profiles.
    for s in (-1,1):
        for a in (mp.mpf(0),lo,lo/2):
            f=s*a
            l=max(-b,-1-f); u=min(b,1-f)
            if count(arg(l,b)+m*arg(f+l),arg(u,b)+m*arg(f+u))<p: raise ValueError((m,p,b,f))
            attacks+=1
out=dict(dps=mp.mp.dps,grids=grids,patterns=sum(v['multisets'] for v in grids),roots=solved,attacks=attacks,violations=0)
Path('falsification.json').write_text(json.dumps(out,indent=2))
print(out)


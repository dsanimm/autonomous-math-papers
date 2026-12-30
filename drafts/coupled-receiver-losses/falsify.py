"""Independent labeled-view graphs; no count compression, walk recurrence or symmetry reduction."""
from itertools import combinations, product
from collections import defaultdict, deque
from pathlib import Path
import random,json

def distance(n,f,e):
    ids=set(range(n))
    g=defaultdict(set)
    forced=[set(),set()]
    for m in range(f+1):
        for faults in combinations(ids,m):
            good=sorted(ids.difference(faults))
            for bits in product((0,1),repeat=len(good)):
                base=dict(zip(good,bits))
                views={}
                for i in good:
                    for a in range(len(e)):
                        v=set()
                        for erased in combinations(ids-{i},a):
                            for lies in product((0,1),repeat=m):
                                z=base|dict(zip(faults,lies))
                                v.add((i,tuple(-1 if j in erased else z[j] for j in range(n))))
                        views[i,a]=v
                        if len(set(bits))==1:
                            forced[bits[0]].update(v)
                for i,j in combinations(good,2):
                    for a,bmax in enumerate(e):
                        for b in range(bmax+1):
                            left,right=views[i,a],views[j,b]
                            for u in left: g[u].update(right)
                            for u in right: g[u].update(left)
    queue=deque((v,0) for v in forced[0])
    seen=set(forced[0])
    while queue:
        v,d=queue.popleft()
        if v in forced[1]:
            return d,len(g),sum(map(len,g.values()))//2
        for u in g[v]-seen:
            seen.add(u)
            queue.append((u,d+1))
    raise ValueError('disconnected')

data=json.loads(Path('certificate.json').read_bytes())
results=[]
rng=random.Random(1803)
trials=0
adjusted=0
for n,f,e,r,w,x in data:
    # Use an alternating extremizer, without following any DP predecessors.
    for k in range(1, n+1):
        h,a,b=max((((k+2)//2)*i+((k+1)//2)*j,i,j)
                  for i,m in enumerate(e) for j in range(m+1))
        if h+k*f>=n-2*f:
            break
    assert k==len(r)
    word=([a,b]*(k+1))[:k+1]
    p=f
    for i,t in enumerate(word[:-1]):
        assert p<n-f-t
        if i==k-1:
            if n-f-word[-1]<=p:
                adjusted+=1
            word[-1]=min(word[-1],n-f-p-1)
            q=n-f-word[-1]
        else:
            q=p+f+t
        assert p<q<=p+t+f and 0<=word[i+1]<=e[t]
        p=q
    if n<=6:
        d,nv,ne=distance(n,f,e)
        assert d==len(r),(n,f,e,d,len(r))
        results.append(dict(n=n,f=f,e=e,d=d,vertices=nv,edges=ne))
    # Direct order statistics on signed inputs with ties and far-out lies.
    for trial in range(32):
        m=rng.randrange(f+1)
        good=list(range(n-m))
        vals=rng.choices([-8,-3,0,1,9],k=n-m) if trial else [2]*(n-m)
        i,j=rng.sample(good,2)
        a=rng.randrange(len(e))
        b=rng.randrange(e[a]+1)
        def output(i,a):
            row=vals+rng.choices([-10000,0,10000],k=m)
            gone=rng.sample([j for j in range(n) if j!=i],a)
            kept=sorted((v for j,v in enumerate(row) if j not in gone),reverse=True)
            return sum(kept[z[a]] for z in r)
        p,q=output(i,a),output(j,b)
        assert min(vals)*len(r)<=min(p,q)<=max(p,q)<=max(vals)*len(r)
        assert abs(p-q)<=max(vals)-min(vals)
        trials+=1
assert any(z['n']==6 and z['e']==[2,1,0] and z['d']==2 for z in results)
out=dict(graphs=len(results),trials=trials,alternating=len(data),adjusted=adjusted,violations=0,details=results)
Path('falsification.json').write_text(json.dumps(out,indent=1))
print(len(results),trials,max(z['edges'] for z in results))

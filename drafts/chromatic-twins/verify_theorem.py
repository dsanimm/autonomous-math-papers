if not __debug__: raise RuntimeError("Run without -O")
from itertools import combinations
def prepare(n):
    edges=list(combinations(range(n),2))
    bad=[0]*len(edges)
    counts=[0]*(n+1)
    costs=[0]*(n+1)
    def visit(w):
        if len(w)<n:
            for a in range(max(w,default=-1)+2):visit(w+[a])
            return
        k=max(w)+1
        t=n-sum(sorted(map(w.count,set(w)))[-2:])
        bit=1<<sum(x.bit_count() for x in counts)
        counts[k]|=bit
        costs[t]|=bit
        for i,(u,v) in enumerate(edges):
            if w[u]==w[v]:bad[i]|=bit
    visit([])
    def key(mask):
        valid=sum(counts)
        degrees=[0]*n
        while mask:
            bit=mask&-mask
            j=bit.bit_length()-1
            u,v=edges[j]
            degrees[u]+=1
            degrees[v]+=1
            valid&=~bad[j]
            mask-=bit
        return (tuple(sorted(degrees)),tuple((valid&c).bit_count() for c in counts)),next(
            i for i,c in enumerate(costs) if valid&c)
    return edges,key
for n,size in enumerate([1,2,4,11,34,145],1):
    edges,key=prepare(n)
    seen={}
    for mask in range(1<<len(edges)):
        k,t=key(mask)
        assert seen.setdefault(k,t)==t
    assert len(seen)==size
edges,key=prepare(7)
for s,ports,col,t in [('01 02 04 06 14 24 25 26 35 36','1436','-000111',1),
                      ('01 02 12 14 16 23 34 45 46 56','0256','01-0-10',2)]:
    e=[tuple(map(int,p)) for p in s.split()]
    assert key(sum(1<<edges.index(x) for x in e))==(((2,2,2,3,3,4,4),(0,0,0,3,25,32,11,1)),t)
    assert all(col[u]!=col[v] or col[u]=='-' for u,v in e)
    assert [sum(int(i) in edge for edge in e) for i in ports]==[2,3,2,3]
    for i in range(7):
        reached={(i+1)%7}
        for _ in range(6):
            for edge in e:
                if i not in edge and reached.intersection(edge):reached.update(edge)
        assert len(reached)==6
print("ALL THEOREM WITNESSES VERIFIED EXACT")

"""All rationals in a record use the same positive denominator T."""
import json, sys
from pathlib import Path

def check(rows):
    grid = [(h,r,g) for h in range(2,11) for r in range(1,7)
            for g in [*range(3,2*(h-1)*r+5),999]]
    if type(rows)!=list or len(rows)!=len(grid): return False
    for key, row in zip(grid,rows):
        if type(row)!=list or len(row)!=6: return False
        h,r,g,T,x,y = row
        if type(x)!=list or type(y)!=list: return False
        if any(type(a)!=int for a in [h,r,g,T,*x,*y]): return False
        if (h,r,g)!=key or T<=0: return False
        D=(h-1)*r+1
        if len(x)!=D+1 or len(y)!=D or min(x+y)<0: return False
        if sum(x)!=T or x[0]!=1: return False
        # Ax <= 0, with every row tight in the submitted witness.
        load=mass=0
        for j in range(1,D+1):
            load+=(h-(j+r-2)//r)*x[j-1]
            mass+=x[j]
            if load!=mass+(2*j>=g)*x[0]: return False
        # 1 + A^T y = T e_0, with dual objective 1/T.
        if 1+sum((h-(2*j>=g))*v for j,v in enumerate(y,1))!=T: return False
        tail=0
        for i in range(D,0,-1):
            if 1+(h-(i+r-1)//r-1)*tail!=y[i-1]: return False
            tail+=y[i-1]
    return True

if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('certificate.json')
    if not check(json.loads(path.read_bytes())): sys.exit('REJECT')
    def witness(merge):
        # A rooted tree with outdegrees 3, 2, 1, 0 by layer.
        # Optionally identify two children of distinct parents in layer 2 or 3.
        edges = []
        layer = [0]
        size = 1
        for depth, load in enumerate((3, 2, 1), 1):
            nxt = []
            for i, u in enumerate(layer):
                for j in range(load):
                    if depth == merge and i == 2 and j == 0:
                        w = nxt[0]
                    else:
                        w = size
                        size += 1
                        nxt.append(w)
                    edges.append((u, w))
            layer = nxt
        assert len({frozenset(e) for e in edges}) == len(edges)
        loads = [sum(a == i for a, b in edges) for i in range(size)]
        assert max(loads) == 3 and all(loads[u] <= loads[v]+1 for u,v in edges)
        # Check the cycle length and construct an optimum by pruning leaves.
        graph = [set() for _ in range(size)]
        for u, v in edges:
            graph[u].add(v)
            graph[v].add(u)
        assigned = {}
        while any(len(s)==1 for s in graph):
            u = next(i for i,s in enumerate(graph) if len(s)==1)
            v = graph[u].pop()
            graph[v].remove(u)
            assigned[u] = v
        cycle = [i for i,s in enumerate(graph) if s]
        assert len(cycle) == (0 if merge is None else 2*merge)
        if cycle:
            u = cycle[0]
            while u not in assigned:
                v = next(v for v in graph[u] if assigned.get(v) != u)
                assigned[u] = v
                u = v
        assert {frozenset(e) for e in assigned.items()} == {frozenset(e) for e in edges}
        return size

    if not __debug__:
        raise RuntimeError("enable Python assertions")
    assert [witness(j) for j in (2, 3, None)] == [14, 15, 16]
    print("PASS: 2052 LP pairs and three price-three orientations")

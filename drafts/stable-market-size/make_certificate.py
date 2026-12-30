"""Construct simple witnesses via repeated perfect matchings in padded multigraphs."""
import json
from collections import defaultdict
from pathlib import Path

def color(items,degree):
    # Each item is a left node, right node and an edge record to be labeled.
    left,right={},{}
    edges=defaultdict(list)
    for a,b,e in items:
        edges[left.setdefault(a,len(left)),right.setdefault(b,len(right))].append(e)
    size=max(len(left),len(right))
    holes=[]
    for side in (0,1):
        rem=[degree]*size
        for pair,stack in edges.items():rem[pair[side]]-=len(stack)
        assert min(rem)>=0
        holes.append([v for v,r in enumerate(rem) for _ in range(r)])
    for a,b in zip(*holes):edges[a,b].append(None)
    for c in range(degree):
        mate={}
        def insert(x,seen):
            for y in range(size):
                if y in seen or not edges[x,y]:continue
                seen.add(y)
                if y not in mate or insert(mate[y],seen):
                    mate[y]=x
                    return True
            return False
        for x in range(size):
            if not insert(x,set()):raise ValueError('matching')
        for y,x in mate.items():
            e=edges[x,y].pop()
            if e is not None:yield c,e

def build(n,d,u,L):
    m=n-u
    # Group offsets 0 (matched) and m (single); ranks stored zero based.
    flow=[[0]*d for i in range(d)]
    for i in range(d):
        send=max(0,u-i*(m-u)) if i%L==0 else 0
        flow[i][i]=u-send
        for j in range(i+1,min(i+L+1,d)):
            part=send if j==i+L else min(send,m-u)
            flow[i][j]=part
            send-=part
        assert send==0
    edges=[]
    for i in range(d):
        for j in range(d):
            for _ in range(flow[i][j]):
                edges.extend([[m,i,0,j],[0,j,m,i]])
        edges.extend([[0,i,0,i] for _ in range(m-sum(row[i] for row in flow))])
    for group,s in [(0,m),(m,u)]:
        if not s:continue
        bins=defaultdict(int)
        items=[]
        for e in edges:
            if e[0]==group:
                items.append((e[1],(e[2],bins[e[2]]//s),e))
                bins[e[2]]+=1
        for c,e in color(items,s):e[0]=group+c
    for group,s in [(0,m),(m,u)]:
        if s:
            for c,e in color([(e[3],e[0],e) for e in edges if e[2]==group],s):
                e[2]=group+c
    A,B=([[None]*d for _ in range(n)] for _ in range(2))
    for x,i,y,j in edges:A[x][i]=y;B[y][j]=x
    return [n,d,u,L,A,B]

if __name__=='__main__':
    cases=[(n,d,u,l) for n in range(1,10) for d in range(1,n+1)
           for u in range(n-d+1) if d*u<=(d-1)*(n-u) for l in range(1,max(2,d))]
    cases.extend((2*d-1,d,d-1,l) for d in (6,9,16) for l in range(1,d))
    cases.extend((22,11,10,l) for l in range(1,11))
    data=[build(*c) for c in cases]
    Path('certificate.json').write_text('[\n'+',\n'.join(json.dumps(r,separators=(',',':')) for r in data)+'\n]\n')
    print(len(data),'witnesses')

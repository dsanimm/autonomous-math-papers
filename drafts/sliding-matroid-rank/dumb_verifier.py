"""Exact minimal Moore partitions on raw histories of vectors in F2^3."""
import itertools as it, json, math, sys
from pathlib import Path

def compute(w,k,z):
    alphabet=range(1-z,8)
    words=[h for n in range(w+1) for h in it.product(alphabet,repeat=n)]
    idx={h:i for i,h in enumerate(words)}
    trans=[[idx[(h+(x,))[-w:]] for x in alphabet] for h in words]
    labels=[]
    for h in words:
        sums={0}
        for x in h:
            sums.update([x^s for s in sums])
        labels.append(int(len(sums)>=2**k))
    for _ in range(w+1):
        ids={}
        new=[]
        for c,row in zip(labels,trans):
            key=(c,tuple(labels[i] for i in row))
            new.append(ids.setdefault(key,len(ids)))
        if new==labels:
            break
        labels=new
    else:
        raise ValueError('unstable')
    count=1
    if k<=min(3,w):
        for r in range(1,k+1):
            flags=(1,7,21)[min(r,k-1)]
            count+=flags*math.comb(w-k+r-1+z,r-1+z)
    if count!=len(ids):
        raise ValueError('count')
    return [w,k,z,count,labels]

def check(data):
    rows=[compute(*p) for p in it.product(range(1,5),range(1,5),range(2))]
    return json.dumps(rows)==json.dumps(data)

if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('certificate.json')
    if not check(json.loads(path.read_text())):
        sys.exit('REJECT')
    print('ACCEPT')

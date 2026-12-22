"""Independent check; shares no code with tools/build2.py (Lemma 1-2 stress test imports tools/facts.py).
Usage: verify.py runs all parts in 2 processes; exit 0 only if every part passes."""
import json,sys,random,itertools,os,subprocess
from fractions import Fraction as F
from math import gcd,lcm,ceil
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for v in ('OMP','OPENBLAS','MKL','NUMEXPR'): os.environ[v+'_NUM_THREADS']='1'
import numpy as np
C=26892
def need(c,m):
    if not c: print('FAIL',m,flush=True);sys.exit(1)
GC={}
def gaps(word,l,q):
    if (word,l,q) not in GC:
        p=np.array([i for i,ch in enumerate(word) if ord(ch)-65==l],dtype=np.int64);c=len(p);L=len(word);j=np.arange(c)
        GC[word,l,q]=(c,[int((p[(j+q*k)%c]+(j+q*k)//c*L-p).max()) for k in range(1,c+1)]) if c else (0,[])
    return GC[word,l,q]
def valid(d,word,asg):
    """exact: mean bound and every gap bound for each task served on every q-th visit of its letter; no two tasks share a visit"""
    by={}
    for i,(l,q,r) in enumerate(asg):
        if not 0<=r<q: return False
        by.setdefault(l,set()).add((q,r));c,G=gaps(word,l,q)
        if c==0 or d[i]*q*len(word)>c: return False
        if any(d[i].numerator*(g-1)>=k*d[i].denominator for k,g in enumerate(G,1)): return False
    if sum(map(len,by.values()))!=len(asg): return False
    return all((a[1]-b[1])%gcd(a[0],b[0]) for v in by.values() for a,b in itertools.combinations(v,2))
def length(word,asg): return len(word)*lcm(*[q//gcd(q,word.count(chr(65+l))) for l,q,_ in asg])
def brute(d,word,asg,T):
    cnt={};s=np.full(T,-1);look={}
    for i,(l,q,r) in enumerate(asg): look.setdefault(l,[]).append((q,r,i))
    for t in range(T):
        l=ord(word[t%len(word)])-65;m=cnt.get(l,0);cnt[l]=m+1
        for q,r,i in look.get(l,[]):
            if m%q==r: need(s[t]<0,'double booking');s[t]=i
    for i,x in enumerate(d):
        c=np.concatenate([[0],np.cumsum(s==i)]);k=1
        while ceil(k/x)<=T//2:
            h=ceil(k/x)
            if (c[h:]-c[:-h]).min()<k: return False
            k+=1
    return s
def part_ideal():
    cases=json.load(open('data/cases.json'));worst=F(0);nb=0
    for c in cases:
        d=[F(x) for x in c['d']];n=len(d);w=c['word']
        need(all(x>0 for x in d) and sum(d)<=F(5,6),'density');need(valid(d,w,c['asg']),c['name'])
        L=length(w,c['asg']);need(L==c['L'] and L<=C*(n-1),'length');worst=max(worst,F(L,n-1))
        if L<=3000 and n<=40:
            s=brute(d,w,c['asg'],2*L+50);need(s is not False and (s[:L+50]==s[L:2*L+50]).all(),'brute/period '+c['name']);nb+=1
    print('ideal:',len(cases),'schedules valid;',nb,'also by direct window count and repeat check; max length/(n-1) =',float(worst))
    c=next(c for c in cases if len(c['d'])==24 and c['name']=='halving');d=[F(x) for x in c['d']]
    need(not valid([x*2 for x in d],c['word'],c['asg']),'control: doubled density')
    bad=[list(a) for a in c['asg']];bad[-1]=list(bad[-2]);need(not valid(d,c['word'],bad),'control: collision')
    need(brute([F(1,2),F(1,3),F(1,6)],'ABABAC',[(0,1,0),(1,1,0),(2,1,0)],60) is False,'control: ABABAC at period 3')
    # plain folding on the halving instance, n=300
    v=[2**(300-i) for i in range(299)]+[2**(2)];v.sort();dep=[(x,0) for x in v]
    while len(dep)>8: dep=sorted(dep[2:]+[(2*dep[1][0],1+max(dep[0][1],dep[1][1]))])
    e=max(t for _,t in dep);L=next(c['L'] for c in cases if len(c['d'])==300 and c['name']=='halving')
    need(e==292 and L==27648,'n=300 headline');print('halving n=300: plain folding nests 2^%d, constructed length %d'%(e,L))
def part_real():
    U=[];words=[]
    for l in open('data/repo/P8.txt'):
        p=l.strip().split(',')
        if len(p)==9: words.append(p[0]);U.append([(F(b.lstrip('<=')),b[1]=='=') for b in p[1:]])
    Uf=np.array([[float(u) for u,_ in b] for b in U]);cn=np.array([[w.count(chr(65+i)) for i in range(8)] for w in words]);ln=np.array([len(w) for w in words])
    per=[1,2,5,10,20,50,100,200,1000];sh=[3,2,2,25,25,3,20,1,4];want=json.load(open('result.json'))['realistic_median_ratio']
    for n in (10,20,50,100,300):
        R=[];nof=[]
        for o in json.load(open(f'data/real_{n}.json')):
            p=o['periods'];need(p==random.Random(o['seed']).choices(per,sh,k=n),'periods')
            s=sum(F(1,x) for x in p);d=[F(5,6)/s/x for x in p]
            need(valid(d,o['word'],o['asg']) and length(o['word'],o['asg'])==o['best'],'real schedule')
            # rival: ordinary folding, best of many tie-breaks; its saved schedule is checked, and must not lose to one recomputed here
            need(valid(d,o['plain_word'],o['plain_asg']) and length(o['plain_word'],o['plain_asg'])==o['plain'],'rival schedule')
            t=sorted((x,1) for x in d)
            while len(t)>8:
                m=max(t[0][1],t[1][1]);t=sorted(t[2:]+[(2*t[1][0],2*m)])
            t=t[::-1];x=np.array([float(a) for a,_ in t]);mult=np.ones(len(words),dtype=np.int64)
            for i,(_,q) in enumerate(t): mult=np.lcm(mult,q//np.gcd(q,cn[:,i]))
            tot=mult*ln;j=next(j for j in np.argsort(tot,kind='stable') if (Uf[j]>=x-1e-12).all() and all(a<u or (c and a==u) for (a,_),(u,c) in zip(t,U[j])))
            need(o['plain']<=int(tot[j]),('rival too weak',n,o['seed'],int(tot[j]),o['plain']))
            need(o['plain']<=F(415,4)/min(d) and max(p)<=1000*min(p),'103.75*a_max');R.append(o['plain']/o['best']);nof.append(o['plain']/o['floor_only'])
        k=sum(r>1 for r in R);med=float(np.median(R));need(abs(med-want[str(n)])<0.005 and k*2>=len(R),'median ratio')
        print(f'automotive periods n={n}: 40 schedules valid; best ordinary folding/new median {med:.2f}, without three-way merge {np.median(nof):.2f}, shorter in {k}/40')
def part_lemma():
    sys.path.insert(0,'tools');import facts,time
    mf=mt=0;c=0
    for K,n,top in ((2,5,9),(2,6,7),(3,6,8),(3,7,6),(3,8,5),(4,8,5),(2,8,4)):
        for x in itertools.combinations_with_replacement(range(1,top+1),n):
            r=facts.check(x,K);c+=1
            if r: mf=max(mf,r[0]);mt=max(mt,r[1])
    rng=random.Random(77);t0=time.time()
    while time.time()-t0<25:
        K=rng.choice((2,3,4,8,8,9,11));n=rng.randrange(K+1,4*K+6);b=rng.choice((3,8,50,10**5));m=rng.choice((1,2,4,8))
        x=[rng.randrange(b,2*b+1)*2**rng.randrange(m)//rng.choice((1,1,1,2,3))+1 for _ in range(n)]
        if rng.random()<.5: x=[v for v in x for _ in range(2)][:n]
        r=facts.check(x,K);c+=1
        if r: mf=max(mf,r[0]);mt=max(mt,r[1])
    need(mf<=2 and mt<=4,'re-merge bound');print('lemmas 1-2 hold on',c,'lists; largest re-merged value/A: fold',mf,'(proved 2), three-way',round(mt,3),'(proved 4)')
    # original 2K lemma, still used for 17/20 and 13/15
    def fold(v,stop):
        v=sorted(v)
        while len(v)>stop: v=sorted(v[2:]+[2*v[1]])
        return v
    pot=lambda v:sum(v)-min(v);k=0
    for K,top in ((2,14),(3,9),(4,5)):
        for x in itertools.combinations_with_replacement(range(top+1),2*K):
            if x[1]: x=list(x);need(3*(pot(x)-min(pot(fold(x,K)),pot(fold(x[3:]+[3*x[2]],K))))>=x[1],('2K gain',x));k+=1
    print('2K gain lemma holds on',k,'states')
    need(54*498==C and 6*2**8*498==764928 and 6*2**9*1008==3096576 and 6*2**11*4080==50135040,'constants')
    need(all(2**(n-8)<=54*(n-1) for n in range(8,16)) and all(2**(n+1)<=C*(n-1) for n in range(2,8)),'small n')
    need(min(n for n in range(8,60) if C*(n-1)<498*2**(n-8))==18,'crossover')
    need(F(5,24)*498==F(415,4),'103.75');A=F(5,6)/(8-F(1,3));need(3*(F(5,6)+A)/8<1,'period>=1 kept')
    need(1000*F(6,5)*F(415,4)==124500,'124.5 rho n');print('constants, small n and crossover n=18 ok')
if __name__=='__main__':
    if len(sys.argv)>1: globals()['part_'+sys.argv[1]]();sys.exit(0)
    a=subprocess.Popen([sys.executable,'-B',__file__,'lemma'])
    bad=[p for p in ('ideal','real') if subprocess.run([sys.executable,'-B',__file__,p]).returncode]
    if a.wait(): bad.append('lemma')
    print('FAILED '+str(bad) if bad else 'OK');sys.exit(bool(bad))

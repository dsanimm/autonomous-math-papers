from pathlib import Path
import sys,json,statistics,subprocess,time,copy
def run(file):
    t=time.perf_counter()
    r=subprocess.run([sys.executable,'-B','dumb_verifier.py',file],capture_output=True)
    return r,time.perf_counter()-t
a=json.loads(Path('certificate.json').read_text())
times=[]
for i in range(15):
    r,t=run('certificate.json')
    if r.returncode: raise RuntimeError(r.stderr)
    times.append(t)
mutations=[]
for i in range(len(a)):
    b=copy.deepcopy(a)
    b[i][-1]+=(-1)**i
    mutations.append(b)
mutations.extend([a[:-1],a+[a[0]],a[::-1],[[3,True,1,a[0][-1]]]+a[1:],[[3,1,2,a[0][-1]]]+a[1:],a[0],None])
if len(set(map(json.dumps,mutations)))!=len(mutations): raise ValueError()
tmp=Path('.build/altered.json')
tmp.parent.mkdir(exist_ok=True)
for i,b in enumerate(mutations):
    tmp.write_text(json.dumps(b))
    r,_=run(tmp)
    if not r.returncode or b'ValueError' not in r.stderr: raise RuntimeError(i)
tmp.unlink()
stats=dict(python=sys.version,seconds=times,median=statistics.median(times),distinct_rejected=len(mutations),adjacent_intervals=len(a))
Path('timing.json').write_text(json.dumps(stats,indent=2))
print(stats)

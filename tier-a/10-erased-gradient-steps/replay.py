from pathlib import Path
import json,sys,statistics,time,subprocess,platform
from copy import deepcopy
def run(file):
    start=time.perf_counter()
    p=subprocess.run([sys.executable,'dumb_verifier.py',str(file)],capture_output=True)
    return p,time.perf_counter()-start
f=Path('certificate.json')
rows=json.loads(f.read_text())
times=[]
for _ in range(15):
    p,t=run(f)
    assert p.returncode==0 and p.stdout.strip()==b'OK 72',p.stderr
    times.append(t)
tests={}
for i in [0,11,15,16,36,71]:
    for j in range(9):
        z=deepcopy(rows)
        z[i][j]=z[i][j]+1 if j==0 else '0'
        tests[f'row{i}_field{j}']=z
tests.update(drop=rows[1:],copy=rows+[rows[0]],reverse=rows[::-1])
tmp=Path('.build/mutation.json')
tmp.parent.mkdir(exist_ok=True)
seen=set()
for name,z in tests.items():
    data=json.dumps(z)
    assert data not in seen
    seen.add(data)
    tmp.write_text(data)
    p,_=run(tmp)
    assert p.returncode!=0 and b'invalid certificate' in p.stderr,name
tmp.unlink()
out=dict(python=platform.python_version(),times_s=times,median_s=statistics.median(times),rejected=len(seen),tests=list(tests))
Path('timing.json').write_text(json.dumps(out,indent=2))
print(out['median_s'],out['rejected'])

"""Time isolated Python replays and require rejections by mathematical checks."""
from pathlib import Path
from fractions import Fraction as F
import copy,json,statistics,subprocess,sys,time
base=json.loads(Path('certificate.json').read_text())
args=[sys.executable,'-I','-S','-B','-O','dumb_verifier.py']
times=[];results=[]
for _ in range(9):
    t=time.perf_counter()
    out=subprocess.run(args,capture_output=True,check=True)
    times.append(round(1000*(time.perf_counter()-t),3))
    assert out.stdout.strip()==b'PASS' and times[-1]<2000
path=Path('.tamper.json')
try:
    for i in range(3):
        for edit in ['capacity up','capacity down','shift price','shift assignment','shift boundary','drop row']:
            a=copy.deepcopy(base)
            B,v,y,A=a[i]
            if edit.startswith('capacity'):a[i][1]=str(F(v)+F(1 if edit.endswith('up') else -1,10**20))
            if edit=='shift price':y[:2]=[str(F(y[0])+F(1,100)),str(F(y[1])-F(1,100))]
            if edit=='shift assignment':A[0][:2]=['99/100','1/100']
            if edit=='shift boundary':B[0]-=1;B[1]+=1
            if edit=='drop row':A.pop()
            path.write_text(json.dumps(a))
            r=subprocess.run(args+[str(path)],capture_output=True)
            assert r.returncode and b'ValueError: invalid certificate' in r.stderr,(i,edit,r.stderr)
            results.append([i,edit,r.returncode])
finally:path.unlink(missing_ok=True)
log=dict(python=sys.version,args=args[1:],times_ms=times,median_ms=statistics.median(times),rejected=results)
Path('timing.json').write_text(json.dumps(log,indent=1)+'\n')
print(times,log['median_ms'],len(results))

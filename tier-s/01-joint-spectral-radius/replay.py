"""Fresh-process checks, including interpreter startup, file read and exit."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json,statistics,subprocess,sys,time,hashlib,platform
def run(*args):
    return subprocess.run([sys.executable,*args],capture_output=True,text=True)
p=Path('certificate.json')
data=p.read_bytes()
times=[]
for _ in range(9):
    t=time.perf_counter()
    r=run('dumb_verifier.py')
    times.append(round(1000*(time.perf_counter()-t),3))
    if r.returncode or not r.stdout.startswith('PASS'):raise RuntimeError(r)
attacks={'empty':b'','truncated':data[:1000],'extra':data+b'!', 'duplicate':data.replace(b'"N": 17',b'"N": 8, "N": 17')}
for i,name in enumerate(json.loads(data)['rows'][-1]):
    x=json.loads(data)
    row=x['rows'][-1]
    value=row[name]
    if isinstance(value,list):value[0]+=1
    elif isinstance(value,int):row[name]+=1
    else:row[name]='0'
    attacks[name]=(json.dumps(x,indent=2)+'\n').encode()
with TemporaryDirectory(dir='.') as td:
    f=Path(td)/'bad.json'
    for kind,bad in attacks.items():
        f.write_bytes(bad)
        test=run('-O','dumb_verifier.py',str(f))
        if test.returncode!=1 or test.stderr.strip()!='REJECT':raise RuntimeError((kind,test))
log=dict(python=platform.python_version(),host=platform.platform(),sha256=hashlib.sha256(data).hexdigest(),
         lines=len(Path('dumb_verifier.py').read_text().splitlines()),result=r.stdout.strip(),
         elapsed_ms=times,median_ms=statistics.median(times),min_ms=min(times),max_ms=max(times),
         rejected=list(attacks),under_one_second=max(times)<1000)
Path('timing.json').write_text(json.dumps(log,indent=2)+'\n')
print(log)

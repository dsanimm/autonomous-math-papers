from pathlib import Path
import copy, json, statistics, subprocess, sys, time, tempfile
base=json.loads(Path('certificate.json').read_text())
def replay(name):
    start=time.perf_counter()
    c=subprocess.run([sys.executable,'dumb_verifier.py',str(name)],capture_output=True)
    assert not c.stderr,c.stderr
    return c.returncode,time.perf_counter()-start
samples=[]
for _ in range(13):
    status,t=replay('certificate.json')
    assert status==0
    samples.append(t)
tests=[]
with tempfile.TemporaryDirectory(dir='.') as tmp:
    dest=Path(tmp)/'mutation.json'
    for group,entries in base.items():
        for key in (entries if isinstance(entries,dict) else [None]):
            vec=entries[key] if key else entries
            for i in range(len(vec)):
                altered=copy.deepcopy(base)
                row=altered[group][key] if key else altered[group]
                if key: row[i][max(range(len(row[i])),key=row[i].__getitem__)]+=1
                else: row[i]+=1
                dest.write_text(json.dumps(altered))
                assert replay(dest)[0]==1
                tests.append([group,key,i])
    for group in base:
        dest.write_text(json.dumps({k:v for k,v in base.items() if k!=group}))
        assert replay(dest)[0]==1
        tests.append([group,'delete'])
result=dict(python=sys.version,samples_s=samples,median_s=statistics.median(samples),
            rejected=len(tests),mutations=tests)
Path('timing.json').write_text(json.dumps(result,indent=1))
print(result['median_s'],len(tests))
assert len(tests)>=25 and result['median_s']<1.0

import json, platform, statistics, subprocess, sys, time
from pathlib import Path
from copy import deepcopy
from dumb_verifier import verify
rows=json.loads(Path('certificate.json').read_text())
times=[]
for _ in range(15):
    t=time.perf_counter()
    subprocess.run([sys.executable,'dumb_verifier.py'],capture_output=True,check=True)
    times.append(time.perf_counter()-t)
mutants=[rows[1:],rows[::-1],rows+[rows[-1]]]
for i in range(33):
    for col in [0,1,2,3,4]:
        b=deepcopy(rows)
        if col==4:
            j=i%6+1
            for k in {j,12-j}: b[i][4][k]+=1
        elif col in [1,2]: b[i][col]=str(i+70)
        else: b[i][col]+=1
        mutants.append(b)
assert len(set(map(json.dumps,mutants)))==len(mutants)
for m in mutants:
    try: verify(json.loads(json.dumps(m)))
    except ValueError: continue
    raise RuntimeError('mutant survived')
report=dict(python=platform.python_version(),fresh_seconds=times,median_seconds=statistics.median(times),distinct_mutants_rejected=len(mutants),lines=len(Path('dumb_verifier.py').read_text().splitlines()))
Path('timing.json').write_text(json.dumps(report,indent=2))
print(report)

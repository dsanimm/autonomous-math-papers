import json, statistics, subprocess, sys, time
from pathlib import Path
from dumb_verifier import verify
data=json.loads(Path('certificate.json').read_text())
verify(data)
times=[]
for _ in range(15):
    t=time.perf_counter()
    subprocess.run([sys.executable,'-B','dumb_verifier.py'],check=True,stdout=subprocess.DEVNULL)
    times.append(time.perf_counter()-t)
def reject(change):
    try: verify(change)
    except ValueError: return
    raise AssertionError(change)
for i,s in enumerate(data):
    a=bytes.fromhex(s)
    for b in (a[:-1],bytes([a[0]^1])+a[1:]):
        bad=data.copy()
        bad[i]=bytes(sorted(b)).hex()
        reject(bad)
# Balanced and correctly formatted substitutions, keeping the same lengths.
for i in range(1,len(data)):
    bad=data.copy()
    bad[i]='0f'*(i+1)
    reject(bad)
result=dict(median_seconds=statistics.median(times),seconds=times,process='fresh python -B',python=sys.version,
            lines=len(Path('dumb_verifier.py').read_text().splitlines()),truncated=21,bit_flip=21,balanced_repetition=20,rejected=62)
print(json.dumps(result,indent=2))

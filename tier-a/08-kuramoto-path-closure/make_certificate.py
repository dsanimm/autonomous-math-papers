from math import asin,acos,cos,sin,pi
import json
from pathlib import Path
def threshold(m,p,b):
    lo,hi=0.,1.
    for _ in range(64):
        h=(lo+hi)/2
        q=m-2
        y=asin(h/b)
        s=((m-1)*asin(1-2*h)-pi/2-y if m<6 else
           cos((p%2)*pi/q)*sin((p*pi-acos(1-2*h)-y)/q)-h)
        if s>0: lo=h
        else: hi=h
    return int((10**12+1)*lo)
cases=[(m,1) for m in range(3,11)]+[(12,2),(18,3),(24,4),(60,7),(200,20),(10000,1)]
rows=[[m,p,b,threshold(m,p,b)] for m,p in cases for b in (1,3,1000)]
Path('certificate.json').write_text('[\n'+',\n'.join(map(json.dumps,rows))+'\n]\n')

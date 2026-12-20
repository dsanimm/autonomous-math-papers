"""Store 64 times a circulant Gram row, exact squared weight and squared raw optimum."""
from fractions import Fraction as Q
import json
from pathlib import Path
rows=[]
for j in range(33):
    x=3-Q(j,32)
    g=[2*j*[1,0,-1,0][i%4]+(32-j)*[2,-1,-1][i%3] for i in range(12)]
    rows.append([j,str((6-x)/x),str(36/x),4 if 0<j<32 else 2,g])
Path('certificate.json').write_text(json.dumps(rows,indent=1)+'\n')

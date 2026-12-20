"""Generate the specified panel from the theorem, check it and benchmark fresh processes."""
import json,sys,statistics,time,subprocess
from fractions import Fraction as Q
from pathlib import Path
from dumb_verifier import verify,panel

def mechanism(r,m,A,d,w):
    h,k=m-1,(r-1)*m
    F,H,G=h+(k+1)*A,k-h+A,h*(h+(k-1)*A)
    if A>=w*h:
        c=(1-d)/(A+k+h)
        j=1
    else:
        u=(1-d-k*d/h)/F
        v=(h-A)*(1-d)/(G-A*H)
        c,j=max((u,2),(v,3))
    a=d+A*c
    b=(1-a-h*c)/k
    # Combine the same-part singleton with a second tight event.
    x,y=[None,(k+A,A*h),(-h,-h*(h+k*A)),(H,-G)][j]
    L=[Q(0)]*4
    L[j]=(A-w*h)/(y+A*x)
    L[0]=1-x*L[j]
    return a,b,c,k*b+(1+w)*h*c,*L

if __name__=="__main__":
    data=[list(map(str,(*p,*mechanism(*p)))) for p in panel()]
    verify(data)
    Path("certificate.json").write_text(json.dumps(data,indent=1)+"\n")
    trials=[]
    for i in range(11):
        t=time.perf_counter()
        subprocess.run([sys.executable,"dumb_verifier.py"],check=True,capture_output=True)
        trials.append(time.perf_counter()-t)
    # Distinct single-field changes, kept numeric and in reduced form.
    changes=[]
    for i in range(65):
        n,j=(i*37)%len(data),i%13
        row=data[n]
        old=row[j]
        row[j]=str(Q(old)+Q(1,97))
        try: verify(data)
        except ValueError: changes.append([n,j])
        else: raise RuntimeError((n,j))
        row[j]=old
    receipt=dict(panel_size=len(data),fresh_process_seconds=trials,median=statistics.median(trials),
                 rejected=len(changes),mutated_cells=changes,increment="1/97")
    Path("timing.json").write_text(json.dumps(receipt,indent=1))
    print(len(data),receipt["median"],len(changes))

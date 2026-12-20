import sys,json
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations as pairs

def check(ok):
    if not ok: raise SystemExit("FAIL")
def certify(data):
    check(len(sys.argv)<=2)
    if len(sys.argv)==2 or Path(__file__).with_name("certificate.json").is_file():
        raw=(Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).with_name("certificate.json")).read_text(encoding="utf8").strip()
        check(raw==json.dumps(data,separators=(",",":")))
    print("PASS",json.dumps(data,separators=(",",":")))

knots=[(0,-84),(2,-59),(4,-56),(5,-33),(10,92),(12,140)]
slopes=[F(b-a,y-x) for (x,a),(y,b) in zip(knots,knots[1:])]
check(slopes==[F(25,2),F(3,2),23,25,24])
def forced(t):
    return [(x,13*x-4*t[i-1]-9*t[(i+1)%3]) for i,x in enumerate(t)]
def good(s):
    return all(y-x<=b-a<=25*(y-x) for (x,a),(y,b) in pairs(sorted(s),2))
L=[t for a,b,c in pairs(range(13),3) for t in [(a,b,c),(a,c,b)] if good(forced(t))]
ans=[(x,y) for x,y in pairs(L,2) if min(x+y)==0 and good(forced(x)+forced(y))]
check(len(L)==110 and ans==[((0,4,12),(2,5,10)),((0,12,8),(2,10,7))])
check(sorted(sum([forced(x) for x in ans[0]],[]))==knots)
widths=[sum(x[0]==0 and max(x)==d for x in L) for d in range(2,13)]
check(widths==[0,2,2,0,2,2,4,2,2,4,4])
def col(u,v):
    for i in (0,2,4):u,v=v,((13-slopes[i])*v-4*u)/9
    return [729*u,729*v]
check([col(1,0),col(0,1)]==[[360,-296],[-369,433]])
check(360*433-369*296==64*729)
def diag(x):
    v=x-(25*x-158)/9
    w=(v/2-4*x+84)/9
    z=(-10*w-4*v+148)/9
    return list(map(str,(v,w,z,(3552-296*x+369*v)/1330)))
bounds=[diag(F(49,5)),diag(F(79,8))]
check(bounds==[['2/15','673/135','13178/1215','1751/3325'],['0','89/18','887/81','629/1330']])
certify(dict(knots=knots,multiplier="64/729",bounds=bounds,widths=widths,pairs=ans))

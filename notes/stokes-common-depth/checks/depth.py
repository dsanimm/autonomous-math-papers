"""Sharp depth follow-up. See depth.md for the analytic steps. No baseline writes."""
from flint import arb as A, arb_series as S, ctx
import independent as low
from independent import require
from independent_high import Bound, one, theta, prefix, potentials, finite, perturbation

R = A("3.116")
cut = 240


def remainder(data, radius="2e-8", degree=14):
    # Same weighted jet construction as independent_high, variable radii and cutoff.
    d,l,f,z,b,q = data
    n = ctx.cap-1
    u = A(radius)
    Z,B,Q,L = Bound(z,u/10),Bound(b,u),Bound(q,u),Bound(l)
    r = 4*(Z.size+Z.e)
    require(r < 1, "composition")
    power = Bound(S([1]))
    ye = r**degree/(1-r)
    te = ye*(degree+r/(1-r))
    for i in range(1,degree):
        power = power*Z
        cost = f[i].abs_upper()*power.e
        ye += cost
        te += i*cost
    Y,T = Bound(f(z),ye),Bound(theta(f)(z),te)
    db = L*Q*(B.drop()*Y*Y + Y.drop()*Y + B*B*T*Y.inv()*d)*(1/d)
    dq = L*(Q+B*B*(-1))*(1/d)
    dz = L*Q*B*Z
    ratio = max((a.e/(n+1)/v.e).upper() for a,v in [(db,B),(dq,Q),(dz,Z)])
    require(ratio < 1, ("tail",ratio))
    deriv = Bound(theta(b),db.e)
    log = deriv*B.inv() + Bound(theta(l))*L.inv()*(one/2)
    ve = (B*L*L).e + (deriv*L*d).e
    we = n*log.e + (log*log).e + (L*log*(1/d)).e
    return ratio,(ve+we/576).upper()


def linear(v,delta,err,forever):
    n = ctx.cap-1
    ends = (v,v+delta/cut**2) if forever else (v+delta/cut**2,v+delta/48**2)
    fs = [[f[i] for i in range(1,n+1)] for f in ends]
    m = [one]
    peak = one
    for j in range(1,51+n if forever else cut+1):
        row = min(sum(x*y for x,y in zip(f,reversed(m))).lower() for f in fs)
        if j>n:
            row = (row-err*peak).lower()
        if forever and j>50:
            target = m[50]+(j-50)*slope
            require(row>=target, ("join",j,row,target))
            m.append(target)
        else:
            m.append(row)
        peak = max(peak,m[-1].upper())
        if j==50:
            slope = m[50]-m[49]
            require(slope>0 and m[50]>=max(m[:50]),"slope")
    require(min(m)>A(".001"), ("multiplier",min(m)))
    if forever:
        slack = min((sum(f)-1-err).lower() for f in fs)
        require(slack>0, ("slope slack",slack))
        return slack


def upper():
    a,count = 198540000,0
    margins = [one]*4
    while a<200000000:
        b = min(200000000,a+(a-198538000)//80)
        n = 112 if a<198560000 else 96 if a<198800000 else 80
        data = prefix(A(a).union(A(b))/10**8,R,n)
        v,delta = potentials(*data[:2],data[4])
        f = finite(v,delta,47)
        require(f>1, ("finite",a,f))
        ratio,e = remainder(data)
        try:
            linear(v,delta,e,False)
            slack = linear(v,delta,e,True)
        except ArithmeticError:
            print("failed",a,b,n,e)
            raise
        margins = [min(x,y.lower()) for x,y in zip(margins,[1-ratio,1-e,slack,f/1000])]
        a,count = b,count+1
        if count%50==0 or a==200000000:
            print("upper",count,a,[float(x) for x in margins],flush=True)


def transfer():
    perturbation()
    h2 = A("3.964")
    require((-h2).exp()<A(".019") and h2*A(".23")*144>2,"depth")
    t = h2-A("1.30")
    require(t*A(".23")>A(".60") and 2*A("1.8")**2/(1-(-t).exp())<10,"decay")


def small():
    for a in range(19854,19900,5):
        h = low.I.box(low.F(a,10000),low.F(min(a+5,19900),10000))
        data = low.series(h,12)
        for p in range(2,13):
            y = low.reflected(p,h,data)[0]
            require(y.lo>0 if p==2 else y.hi<0, ("low",a,p))
    print("low 10 boxes",flush=True)



def turning():
    # Existence of a stationary zero in a small reference chart only.
    r = A("3.12")
    x0,x1 = A("3.115872")/r,A("3.112")/r
    lo,hi = A("1.98537945"),A("1.98537955")
    for side,h in enumerate([lo,hi,lo.union(hi)]):
        data = prefix(h,r,176)
        _,e = remainder(data,"2e-12",28)
        b = data[4]
        require(sum(min(A(0),t.lower()) for t in b.coeffs()[1:])-A("2e-12")>-1,"b positive")
        v,_ = potentials(*data[:2],b)
        from flint import arb_poly
        f = arb_poly(v.coeffs())-1
        if side==0:
            require(f.derivative().derivative()(x1.union(one)) < -10,"concavity")
            gap = -f(x0)-f.derivative()(x0)**2/20-e
        elif side==1:
            gap = f(x0)-e
        else:
            gap = -max(f(x1).upper(),f(one).upper())-e
        print("turn",side,e.str(5),gap.str(5),flush=True)
        require(gap>0,"turning")


def obstruction(h,p,n=192,radius="2e-12",degree=32):
    """Enclose [Uw]_p after preconditioning. See depth.md."""
    require(p>=48 and A(h)>A("1.982") and A(h)<=2, "domain")
    data = prefix(A(h),R,n)
    v,delta = potentials(*data[:2],data[4])
    ratio,e = remainder(data,radius,degree)
    # Construct an arbitrary finite polynomial followed by a constant.
    # Flatten the first two moments only in the multiplier proposal.
    u = (v+delta/p**2).coeffs()
    u[0] = A(0)
    a = [x.mid() for x in u]
    miss = 1-sum(a)
    slope = sum(i*x for i,x in enumerate(a))
    a[3] += 4*miss+slope
    a[4] -= 3*miss+slope
    m = [one]
    K = 96
    for i in range(1,K+1):
        m.append((sum(x*y for x,y in zip(a[1:],reversed(m)))-int(i==20)).mid())
    norm = max(abs(x).upper() for x in m)
    size = n+K
    m.extend([m[-1]]*n)
    # (U M)_k, with U truncated through n.
    from flint import arb_poly
    prod = arb_poly(m)*arb_poly(u)
    t = [prod[i] for i in range(size+1)]
    w = [one]
    c = [A(4*i*(p-i))/p**2 for i in range(p+1)]
    total, old = one,A(0)
    for j in range(1,p+1):
        if j>=size:
            old += (t[size]-m[size]*c[j-size])*w[j-size]
        rhs = old
        rhs += sum((t[k]-m[k]*c[j-k])*w[j-k] for k in range(1,min(j+1,size)))
        rhs += A(0,(norm*e*total).upper())
        if j<p:
            w.append(rhs*p**2/(4*j*(p-j)))
            total = (total+w[-1].abs_upper()).upper()
    print("root check",h,p,n,ratio.str(4),e.str(4),rhs.str(8),flush=True)
    return rhs


def controls():
    h,p = "1.9854",64
    y = obstruction(h,p,96,"2e-8",14)
    data = prefix(A(h),R,96)
    v,delta = potentials(*data[:2],data[4])
    u = (v+delta/p**2).coeffs()
    w = [one]
    for j in range(1,p+1):
        s = sum(u[k]*w[j-k] for k in range(1,j+1))
        if j<p:
            w.append(s*p**2/(4*j*(p-j)))
    require(y>0 and y.overlaps(s),"preconditioned vs direct")
    try:
        linear(v,delta,one,True)
    except ArithmeticError:
        print("controls passed",flush=True)
    else:
        raise ArithmeticError("excess tail passed")

def witnesses():
    controls()
    turning()
    y = obstruction("1.98517",16384)
    require(y < -1,"opposite sign")
    y = obstruction("1.985346",98304)
    require(y < -1,"opposite sign")


if __name__=="__main__":
    transfer()
    small()
    upper()
    witnesses()


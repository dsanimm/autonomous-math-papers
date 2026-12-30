"""Outward interval calculation for proof.md C2-C5. Run with python -B."""
import json, sys, flint
from pathlib import Path
from flint import arb as A, arb_series as S, arb_poly as Poly, ctx
import independent

ctx.prec = 144
one, zero = A(1), A(0)


def theta(f):
    return S([i*a for i, a in enumerate(f)])


def prefix(h, R, n):
    ctx.cap = n+1
    rho = (-2*h).exp()
    k = rho/(1+rho)
    d = 1-2*k
    l = S([1, -k*R/10])
    # P_n from qP=1 and q_n = -lambda_n A_n, isolating both end terms.
    a, P, t = [one], [one], [zero]
    powers = [one]
    for i in range(1, n+1):
        powers.append(powers[-1]*rho)
        lam = (1-powers[i])/(d*i)
        c = sum(a[j]*a[i-j]*powers[j] for j in range(1,i))
        u = sum(t[j]*P[i-j] for j in range(1,i))
        a.append(1/(1-rho) if i == 1 else (u-c)/(1+powers[i]-lam))
        t.append(a[i]*lam)
        P.append(c+a[i]*(1+powers[i]))
    f = S(a)
    Z, b, q = [zero,-rho*rho*d*R], [one,k*R], [one,R]
    power = [[],Z]
    Y = [one,a[1]*Z[1]]
    T = [zero,Y[1]]
    for i in range(2,n+1):
        ctx.cap = i+1
        B, Q = S(b), S(q)
        Z.append((l*B*Q*S(Z))[i]/(i-1))
        power.append([zero]*i)
        for j in range(2,i+1):
            power[j].append(sum(x*y for x,y in zip(Z[1:],power[j-1][i-1:j-2:-1])))
        terms = [a[j]*power[j][i] for j in range(1,i+1)]
        Y.append(sum(terms))
        T.append(sum(j*x for j,x in enumerate(terms,1)))
        y = S(Y)
        G = (B-1)*y*y + (y-1)*y + d*B*B*(S(T)/y)
        b.append((l*Q*G)[i]/(d*i-1))
        q.append((l*(Q-S(b)**2))[i]/(d*i-1))
    return d, l, f, S(Z), S(b), S(q)


def potentials(d,l,b):
    slope = theta(l)/l
    L = theta(b)/b + slope/2
    V = 1-l*(l*b-d*theta(b))
    W = theta(L)+L*(l/d-L)-theta(l)/(2*d)+(1-l*l)/(4*d*d)
    # Eliminate first-order cancellation before bounding.
    v,w = V.coeffs(),W.coeffs()
    v[1] = b[1]*(d-one+one/5)
    w[1] = b[1]*(1+1/d)+l[1]*(1-1/(d*d))/2
    return S(v), 4*S(w)-S(v)/(d*d)


def finite(v, delta, last):
    out = []
    for p in range(13,last+1):
        F = (p*p*v+delta).coeffs()
        w = [one]
        for i in range(1,p):
            w.append(sum(F[j]*w[i-j] for j in range(1,i+1))/(4*i*(p-i)))
        out.append(sum(F[j]*w[p-j] for j in range(1,p+1)).lower())
    return min(out)


def multiplier(v, delta, err, n):
    cap = A(3)/8
    endpoints = [u.coeffs()[1:n+1] for u in (v,v+delta/2304)]
    slack = min((cap*(sum(u)-1)-err).lower() for u in endpoints)
    if not slack > 0:
        return slack, 0, zero
    M = [one]
    run = 0
    for j in range(1,1001):
        row = min(sum(x*y for x,y in zip(u,reversed(M))).lower() for u in endpoints)
        if j > n:
            row = (row-err).lower()
        if not row > A("1e-12"):
            return slack, -j, row
        M.append(min(cap,row))
        run = run+1 if M[-1] == cap else 0
        if run == n:
            return slack, j, min(M)
    return slack, -1001, min(M)


def norm(poly, start=0):
    n = ctx.cap-1
    return (sum((n+i)*x.abs_upper() for i,x in
                enumerate(poly.coeffs()[start:],start))/A(n)).upper()


class Bound:
    """Polynomial through ctx.cap-1 and weighted norm of omitted terms."""
    def __init__(self, s, e=zero):
        self.p = Poly(s.coeffs()) if isinstance(s,S) else s
        self.size = norm(self.p)
        self.e = e.upper()

    def __mul__(self, other):
        if not isinstance(other,Bound):
            return Bound(self.p*other,self.e*abs(other))
        prod = self.p*other.p
        e = norm(prod,ctx.cap)+self.e*(other.size+other.e)+self.size*other.e
        return Bound(prod.truncate(ctx.cap),e)

    def __add__(self, other):
        return Bound(self.p+other.p,self.e+other.e)

    def inv(self):
        g = Bound(S(self.p.coeffs()).inv())
        r = (self*g).e
        if not r < 1:
            raise ArithmeticError("inverse")
        return Bound(g.p,g.size*r/(1-r))

    def drop(self):
        return Bound(self.p-1,self.e)


def tail(d,l,f,z,b,q):
    n = ctx.cap-1
    T0 = A("2e-6")
    Z, B, Q, L = Bound(z,T0/10), Bound(b,T0), Bound(q,T0), Bound(l)
    r = 4*(Z.size+Z.e)
    if not r < 1:
        raise ArithmeticError("composition")
    # Charge polynomial powers directly and bound the remainder twice,
    # once with the Euler factor and once without.
    power = Bound(S([1]))
    ye, te = r**14/(1-r), r**14*(14-13*r)/(1-r)**2
    for i in range(1,14):
        power = power*Z
        cost = f[i].abs_upper()*power.e
        ye += cost
        te += i*cost
    Y, T = Bound(f(z),ye), Bound(theta(f)(z),te)
    db = L*Q*(B.drop()*Y*Y + Y.drop()*Y + B*B*T*Y.inv()*d)*(1/d)
    dq = L*(Q+B*B*(-1))*(1/d)
    dz = L*Q*B*Z
    ratios = [(u.e/(n+1)/v.e).upper() for u,v in [(db,B),(dq,Q),(dz,Z)]]
    # Known coefficients of db = theta(b) and L are used exactly.
    deriv = Bound(theta(b),db.e)
    log = deriv*B.inv() + Bound(theta(l))*L.inv()*(one/2)
    ve = (B*L*L).e + (deriv*L*d).e
    we = n*log.e + (log*log).e + (L*log*(1/d)).e
    return ratios, (ve+we/576).upper(), r.upper()


# Depth units of 1/100000, initial mesh and lengths of series.
mesh = [(200000,45,32),(202000,20,52),(205000,40,52),(210000,70,52),
        (220000,140,52),(240000,320,52),(260000,650,52),(300000,1400,52),
        (350000,2400,52),(450000,3500,52),(600000,5000,56),
        (800000,8000,64),(1150000,14000,64)]


def scale(mid):
    import math
    r = 2*mid
    for _ in range(9):
        r -= (r+2*math.log(r)-2*mid-.55)/(1+2/r)
    return max(3040,round(1000*r))


def box(a,b,n):
    h = (A(a).union(A(b)))/100000
    R = A(scale((a+b)/200000))/1000
    if not (R >= 3 and R <= 19):
        raise ArithmeticError("scale")
    data = prefix(h,R,n)
    v,delta = potentials(*data[:2],data[-2])
    f = finite(v,delta,32 if b<=200000 else 47)
    if not f > 1:
        raise ArithmeticError("finite",f)
    out = dict(finite=f)
    if a>=200000:
        ratios,err,r = tail(*data)
        if not all(x<1 for x in ratios):
            raise ArithmeticError("tail",ratios)
        slack,j,m = multiplier(v,delta,err,n)
        if j<=0:
            raise ArithmeticError("multiplier",j,m,slack)
        out.update(invariance=one-max(ratios),composition=one-r,
                   plateau=slack,minimum_M=m,negative_tail=-err,negative_steps=A(-j))
    return out


def sweep():
    a = 199000
    summary = []
    for end, step, n in mesh:
        start, count, minimum, cuts = a, 0, {}, 0
        pending = []
        while a < end:
            b = pending.pop() if pending else min(end,a+step)
            try:
                result = box(a,b,n)
            except ArithmeticError:
                if b-a<2:
                    print('unresolved',a,b,n)
                    raise
                cuts += 1
                pending.extend([b,(a+b)//2])
                continue
            for k,x in result.items():
                minimum[k] = min(x.lower(), minimum.get(k,x.lower()))
            a = b
            count += 1
        summary.append([start,end,n,count,cuts,minimum])
        print(start,end,n,count,cuts,{k:float(x) for k,x in minimum.items()},flush=True,file=sys.stderr)
    return summary


def perturbation():
    D = A(".96")
    P = A(".65")
    e = A("1e-6")
    t = A(".23")
    m = t*12**2
    gap = D*12/13  # lower bound for d(p-1)/p
    row = A(".17")
    G = A(".4")
    S0 = A(".6")
    C = A("1.09")
    def error(p):
        return 20*A(p)**4*(A("9.5")*p)**p*(-A(".6")*(p-1)**2).exp()
    # Monotone estimates at p=13. To compare the last row divide by p^2.
    tests = dict(
        rho=A(".019")-A("-3.98").exp(),
        depth=(one-A(".019"))/(1+A(".019"))-D,
        induction=C-1/(2*D-1), growth=4-C*C*one.exp(),
        composition=2-P.exp(),
        direct=A(".083")-A(".076")/A(".924"),
        reciprocal=A(".091")-A(".083")/A(".917"),
        q_tail=A(".3")-(A("1.8")*A(".083")+A(".091"))/(2*D-1),
        derivative=A(".2")-A("1.8")*A("1.091")**2*A(".076")/A(".924")**2,
        gamma=G-(A(".091")+A(".2"))/A(".8"),
        collision=(13*D-1)**2/(4*D*144)-t,
        decreasing=A("3.98")*m-2,
        wavenumber=one-one/4-one/13-e/169,
        speed=S0-(one+1/(13*D.sqrt()))/2-e/13,
        defect=2*13*D.sqrt()-1,
        decay=(A("3.98")-2*P)*t-A(".6"),
        reflected=10-2*A("1.8")**2/(1-A("-2.68").exp()),
        small=e-10*169*A("-86.4").exp(),
        decreasing_e=A("1.2")*12-2*one/13,
        row=row-G*S0**2/gap,
        absorb=(1-e/(13*gap))/4-row,
        row_difference=1-(G*2*S0+row)/gap,
        solution_difference=3*one/4-3*row-(1+1/(4*gap))/13,
        final=13*one/2-3*G*S0**2-(G*2*S0+one/4)/13,
        log_slope=A("1.2")*12-4*one/13-(A("9.5")*13).log()-1,
        log_curvature=A("1.2")-one/13,
        prefactor=(13*D-1)/(13+1/D)-A(".75"),
        finite=A(".1875")-error(13)-A(".1"),
        infinite=A(".75")*576*A("1e-12")-error(48)-A("1e-11"))
    for k,x in tests.items():
        independent.require(x > 0,k)
    independent.require(error(13)<A(".1") and error(48)<A("1e-11"),"transfer")
    return tests,error(13),error(48)


def reverted(depth,p,R):
    # Original Bernoulli equation (2), with no dependence on (10).
    ctx.cap = p+1
    h = A(depth)
    d = h.tanh()
    c = d.sqrt()
    y,ky = [zero,one/2],[zero,one/(2*d)]
    for j in range(2,p+1):
        K = j/(j*h).tanh()
        F = (d-2*S(y))*((1+S(ky))**2-theta(S(y))**2)
        y.append(-F[j]/(2*(d*K-1)))
        ky.append(K*y[-1])
    q = 1-2*S(y)/d
    ahat = (1-d*q*theta(q*theta(S(y))))/(1+S(ky))
    inv = q.inv()
    integ = S([zero]+[inv[j]/j for j in range(1,p+1)])
    z = (-S([0,1])*integ.exp()/d).reversion()
    G = (q/ahat)(z)
    w0 = (p*c-1/c)/2
    sv = [-w0]
    for j in range(1,p+1):
        rhs = (j*c-w0)*sum(G[j-i]*sv[i] for i in range(j))
        if j<p:
            sv.append((j*c-w0)*rhs/(d*j*(p-j)))
    return -R**p*rhs


def controls():
    cases = []
    for depth,p in [('1.99',32),('2',13),('2',47),('2',48),('11.5',48)]:
        R = A(scale(float(depth)))/1000
        with ctx.workprec(640):
            target = reverted(depth,p,R)
        D,l,_,_,b,_ = prefix(A(depth),R,p)
        v,delta = potentials(D,l,b)
        # With W suppressed, the transformed obstruction should disagree.
        def evaluate(kernel):
            w = [one]
            for i in range(1,p+1):
                value = sum(kernel[j]*w[i-j] for j in range(1,i+1))/4
                if i<p:
                    w.append(value/(i*(p-i)))
            return (D*p-1)/(p+1/D)*value
        x = evaluate(v*p**2+delta)
        bad = evaluate(v*(p**2-1/D**2))
        independent.require(x>0 and target.overlaps(x) and
                            abs(target/x-1)<A("1e-25") and not target.overlaps(bad),
                            (depth,p,x,target,bad))
        cases.append([depth,p])
    # An excessive tail charge and a zero first row must both be rejected.
    independent.require(multiplier(v,delta,A(100),p)[1]==0,"tail control")
    artificial = S([0,0,2]+[0]*(p-3)+[1])
    independent.require(multiplier(artificial,S([0]),zero,p)[1]==-1,"zero row")
    return cases



def verify():
    tests, small, large = perturbation()
    boundary = controls()
    low = independent.verify()
    grid = sweep()
    bounds = dict(finite="9", invariance=".56", composition=".86",
                  plateau=".00060", minimum_M="3.62e-10",
                  negative_tail="-.00228", negative_steps="-163")
    for a,b,n,count,cuts,row in grid:
        independent.require(not cuts and count>0, "mesh changed")
        for k,x in row.items():
            independent.require(x>A(bounds[k]),k)
    independent.require(grid[0][-1]["finite"]>412,"extension")
    independent.require(small<A("2.664e-5") and large<A("1.103e-440"),"errors")
    independent.require(min(x.lower() for x in tests.values())>A("4.21e-10"),"slack")
    return dict(low=low, flint=flint.__version__, bits=ctx.prec,
                reference=dict(mesh_units="1e-5", closed=True,
                  grid_lo_hi_step_N_count=[[a,b,step,n,count]
                    for (a,b,n,count,_,_),(_,step,_) in zip(grid,mesh)],
                  extension="1.99 to 2, p=13..32, p^2[Uw]_p > 412",
                  main="2 to 11.5, p=13..47 finite, p>=48 multiplier",
                  strict_lower=bounds, perturbation_slacks=len(tests),
                  minimum_slack_gt="4.21e-10", error_upper_at_13_48=["2.664e-5","1.103e-440"],
                  true_scaled_lower_finite_infinite=["0.1","1e-11"]),
                controls=dict(reversion_640_bits=boundary,relative_difference_lt="1e-25",
                              rejected=["omit W at every point","excess tail","zero first row"]),
                dependencies="independent.md, proof.md A and C and explicit.md, formal identities and majorants, Python and Arb. Provisional.")


if __name__ == "__main__":
    receipt = Path(__file__).with_name("independent.json")
    result = verify()
    if sys.argv[1:] == ["--save"]:
        receipt.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf8")
    elif sys.argv[1:]:
        raise SystemExit("usage: independent_high.py [--save]")
    else:
        independent.require(json.loads(receipt.read_text(encoding="utf8"))==result,"receipt mismatch")
    print("Passed joint water checks", receipt)

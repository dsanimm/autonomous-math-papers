# Independent water calculation

See the [outside check](review.md) for scope and limitations.

## C2. Low orders and deep water, 30 December 2026 IST

From the note folder run `python -B checks/independent.py` (standard library).
A normal exit prints one JSON object. No input files are read or written.
These are arithmetic checks of the coefficient proof. They give no amplitude
uniformity, sharp depth, priority or new independent scientific review.

### Arithmetic and coverage

Endpoints are integers in units of $10^{-72}$. Arithmetic rounds out by
integer floor and ceiling, with integer square root and an extra upper unit.
For $-180\le x\le180$ the exact fixed-point input fits Decimal precision
86 for nonpositive arguments and 170 otherwise. Its correctly rounded exp
has absolute error below one fixed-point unit even at the upper endpoint
($e^{180}<10^{79}$). After scaling and truncation the code subtracts one
and adds two units. Below -180 it uses $[0,10^{-72}]$ since
$2.7^{180}>10^{72}$. Tiny reflections stay enclosed. The arithmetic
depends on Python integer, Fraction and Decimal semantics.

The grid in sweep uses exact multiples of 1/10000, clips the last step of
each segment and shares closed endpoints. Float bisection only suggests
endpoints for the positive collision in [BCMV v3](https://arxiv.org/pdf/2405.05854v3),
pp. 14–15, (2.18)–(2.19), (2.24). The interval residual at the left must be
strictly negative for the entire depth box and at the right strictly positive.
Both square roots increase with wavenumber. Point controls also intersect
with four interval Newton enclosures using the derivative of that same sum.
The $10^{-12}$ initial padding may double. Every sign test is strict with
no tolerance. An unresolved box of width at most $10^{-8}$ fails the run.

### Independent calculation

I used Part A, C1 and explicit §§1–6 before any previous verifier or receipt.
The identities and target sign are shared. The implementation uses neither
Arb nor code from the previous certificate. In $s$ coordinates put
$a=A(-\rho d s e^P)$, $b=1/a$. Solve $q A(z)A(\rho z)=1$ in
the original coordinate first. For $n\ge2$, use
$(nd-1)q_n=a_n-b_n+\sum_{0<i<n}a_i q_{n-i}$, then
$G_n=b_n+d\sum_{i=1}^n i b_i G_{n-i}$.
Here and in the reflection calculation the exponential row
$F_j(u)=[s^j]\exp(uP)$ obeys
$jF_j=u\sum_{m=1}^j q_m F_{j-m}$, with $F_0=1$.

For reflection, use the *inverse* residue formula as well as the forward map
in explicit (7). Since $QP=q-1$, the row for $q\exp(uP)$ is
$(1+j/u)F_j(u)$. The coefficient in the original variable is
$v_i^z=v_i+\sum_{j=1}^i v_{i-j}(1-j/k_i)F_j(-k_i)$.
Thus compute the sum before solving for $v_i$, move only
$\delta_i v_i$ to the left, then distribute
$\delta_i v_i^z(1+j/k_i)F_j(k_i)$ to future levels. Include the inverse
sum even at $i=p$, where $v_p=0$. The final right side is
$\Theta_s=2(-d)^p\sqrt{\Omega_0\Omega_p}\,\beta_1^{(p)}$.

The point comparator uses BCMV p. 23 (3.22)–(3.24) reduced by the same
Bernoulli and strip identities as Part A. It rebuilds $y$ from
$(d-2y)J=d$ and the coefficients from Part A (3), without $A(z)$,
$s$, $G$ or the reflected solve. It evaluates BCMV p. 37 (5.8),
(5.11)–(5.12) by grouping all paths by their last signed vertex. The
edge phases telescope to $i$ for a positive final sign, cancelled by
$1/i$. Each internal vertex supplies its own sign and frequency divisor.
The comparator shares the collision enclosure and arithmetic. It tests
the reduction at specific points and relies on the analytic derivation
of the wave equations. It does not rederive the water-wave PDE.

### Half-line and results

For $h\ge11.5$, deep uses rational convolutions and exact maxima through
degree 30. It bounds $e^{-23}$ above by $1.026188\,10^{-10}$ wherever
a rational majorant is convenient. A coarser trial $1.03\,10^{-10}$
gave $M(X,E)>0.1295$ for that **relaxed** input. With the tighter
verified bound the slack exceeds $1.10\,10^{-5}$. For powers such as
$r^m$ use $\exp(-23m)$ directly. The norm bound on $\gamma-1$
uses $(\|D\|+\|b-1\|)/(1-\|D\|)$. For the large-order log test use
$\log 1000<7$, $\log 2<0.7$. At $p=3$, $d\ge1-2\rho$
gives $(3d-1)^2/4\ge(1-3\rho)^2\ge1-6\rho$.
The checks depend on the formal power-series comparisons, coupling
beyond degree 30, induction, residue identities and monotonic reductions
in explicit.md. They do not mechanize these arguments.

The run enclosed 365 closed boxes on $[1.99,11.5]$ for each of
$p=2,\ldots,12$, with no additional splits. All 4,015 signs passed.
The lower bounds for $\Theta_s$ at $p=2$ and $-\Theta_s$ at
$p=3,\ldots,12$, in increasing order, were

    4.383120e-4  2.495262e-10  3.206837e-10  1.539281e-10
    5.237834e-11 1.368250e-11  2.886153e-12  5.090218e-13
    7.698956e-14 1.018044e-14  1.194789e-15

All internal denominators were at least 1.000775. At depths 1.99, 3 and
11.5 the 33 direct and transformed enclosures overlapped, with absolute
difference at most $1.015520\,10^{-55}$ (required below $10^{-35}$).
Doubling the transformed result gave disjoint enclosures in every case.
Omitting off-diagonal reflection while retaining the exact collision and
diagonal terms reversed all three order-two signs. All 56 scalar slacks
were positive, including over 0.016 for the multiplier, 0.0045 for the
order-two reflection and 0.221 for the large-order log bound. There was
no discrepancy with the stated signs. The higher-order section compares the implementations.

**Check on explicit.md §2.** For all $i\ge1$ put $D_i=\max(i,2)d_*-1$.
The ratios to $E_i^{\rm series}$ for $X,E,U,F$ are respectively
$1/i,1,1/(iD_i),(1+1/i)/D_i$. Applying $J$ divides a ratio by $i$.
All these positive ratios are nonincreasing because $D_i$ is positive
and nondecreasing. The finite code check through 30 is only a control.

### C3 interface

Import `independent` from `checks/`. `verify()` returns the complete
JSON-ready C2 result, including decimal strings rounded outward to seven
significant digits. It is included in the joint receipt. `I.of("1.99")` and
`I.box(lo, hi)` accept exact inputs. Interval `lo` and `hi` are integer
numerators with common denominator `U`. Use `series(h,N)` for the tuple
`(d,q,G)` through degree N, `collision(p,h,d.sqrt())` for the root and
`reflected(p,h,data)` for the scaled obstruction, root, positive divisor
before the power of -d, and denominator lower bound in integer units.
Only orders through 12 were qualified here. Absolute rounding and natural
interval dependency may be prohibitive for higher orders and tail bounds.
The next section uses ball arithmetic for those calculations.

## C3. Higher orders and joint receipt, 30 December 2026 IST

From the note folder, run `python -B checks/independent_high.py`
with python-flint 0.9.0. This recomputes C2 via `independent.verify()`, runs
the higher-order checks below and compares the result to `independent.json`.
Use `--save` only to generate the new receipt. A full check can take several
minutes. Printed progress uses approximate numbers.
The receipt contains conservative bounds tested with outward rounding.
All signs in the stated ranges were reproduced. The receipt records the provisional status at the time of calculation.

### The calculation

The high orders use Arb at 144 bits. Integer endpoints in units of
$10^{-5}$ define closed boxes with shared boundaries, clipping at each
band end. The grid in the receipt records both ends, step, prefix degree
and box count. No bisection was needed. The float solve of
$R+2\log R=2h+0.55$ just selects a scale near where
$\rho R^2e^R$ exceeds one. We use the resulting integer thousandths
with a floor of 3.04 and check $3\le R\le19$.

For the reference problem in proof.md C2, reconstruct the coefficients
of $A$ by isolating the two endpoints in $P_0=A(z)A(\rho z)$
and imposing $qP_0=1$. At degree $i$, compute $Z_i$ in (10)
first, then form the whole column $[x^i] Z^j$ by convolution with
$Z$. Sum with weights $A_j$ and $jA_j$ separately, divide the
resulting series for $T/Y$, and solve the triangular equations for
$b_i,q_i$. In the potentials use
$V_1=b_1(d-1+1/5)$ and
$W_1=b_1(1+1/d)+l_1(1-1/d^2)/2$ to avoid cancellation.
With $\Delta=4W-V/d^2$, the finite row uses $p^2 V+\Delta$,
dividing only at internal levels by $4j(p-j)$.

For the tail, `Bound` retains a polynomial of **signed balls** and an
upper bound on the omitted norm with weights $1+i/N$. Multiply
the polynomials before taking absolute bounds in degrees above $N$.
For polynomial norms $a,b$ and tail bounds $u,v$ add
$u(b+v)+av$ by submultiplicativity. For inverses, the finite inverse
cancels through degree $N$ identically for the true input. If the
remaining product has norm at most $r<1$, the inverse tail costs at
most the inverse polynomial norm times $r/(1-r)$.
For composition charge powers 1 through 13 separately, then add
$r^{14}/(1-r)$ for $Y$ and $r^{14}(14-13r)/(1-r)^2$ for
$T$, now with $r=4\|Z\|$. These bounds include all degrees of
powers 14 and above, so some known terms are charged again.

The three proposed tail radii for $(b,q,Z)$ are
$(2,2,0.2)10^{-6}$. The integrated images under (10) use
$1/(N+1)$ after including any factor $1/d$. The argument for
coefficientwise convergence is C4's triangular induction. Recover the
weighted tail of $Qb$ from the unintegrated equation. The unweighted
tail of $QL$ costs at most $N$ times the weighted tail of $L$.
Use $V_e+W_e/576$ for all $p\ge48$.

For each multiplier row minimize the two signed ball convolutions
at $1/p^2=0,1/2304$, subtract the tail once when the row exceeds
$N$, and cap the lower endpoint at $3/8$. The tail charge suffices
because all multiplier coefficients including the constant are at most
one. After $N$ consecutive caps the lower bound
$(3/8)(\sum_{i=1}^N U_i-1)-\mathrm{err}>0$ at both endpoints
continues the cap indefinitely. C3's induction then gives
$[Uw]_p\ge M_p$.

### Margins and transfer

| Check | Strict bound |
| --- | --- |
| 23 boxes in [1.99,2], orders 13 through 32 | $p^2[Uw]_p>412$ |
| 572 boxes in [2,11.5], orders 13 through 47 | $p^2[Uw]_p>9$ |
| Composition and largest integrated image / radius | $4\|Z\|<0.14$, ratio below 0.44 |
| Tail, all orders from 48 | $\sum_{i>N}|U_i|<0.00228$ |
| Multiplier, same orders | $M_j>3.62\,10^{-10}$, plateau slack above 0.00060, reached by row 162 |

In C5, bound $d(p-1)/p$ below by $g=0.96(12/13)$.
The collision lower bound divided by $(p-1)^2$ is minimized at
$d=0.96,p=13$ since $(pd-1)/\sqrt d$ increases with $d$ and
$(pd-1)/(p-1)=d-(1-d)/(p-1)$. The upper bound for the larger
endpoint frequency divided by $p$ is
$(1+1/(13\sqrt{0.96}))/2+10^{-6}/13$.
The reflection sum uses the geometric ratio $e^{-2.68}$ and
$2.68\cdot0.23>0.60$. With the row bound $0.17p$, absorb the
current term using $(1-10^{-6}/(13g))/4>0.17$.
Divide the difference recurrence by $p$ and the final row estimate
by $p^2$, replacing inverse powers of $p$ by their maxima at 13.
The log derivative of the scaled transfer error is negative there
and its derivative is at most $1/13-1.2<0$.

The resulting upper bounds on $R^p|\Theta_s-\bar\Theta_s|$ are
$2.664\,10^{-5}$ from 13 and $1.103\,10^{-440}$ from 48.
Even using only $p^2[Uw]_p>1$ or $M_p>10^{-12}$ and
$(dp-1)/(p+1/d)>0.75$, the exact $-R^p\Theta_s$ exceeds
0.1 in the finite checks and $10^{-11}$ in the infinite check.
Undoing the scale gives the stated signs for each finite depth.

### Controls, comparison and dependencies

At (depth, order) = (1.99,32), (2,13), (2,47), (2,48), (11.5,48)
a separate 640-bit evaluation starts from Part A (2) and (3).
Revert $s=-z\exp(\theta^{-1}(1/q-1))/d$, compose
$q/\widehat A$ with the inverse and solve explicit (6) with the
reference collision and no reflection. The scaled enclosures overlap
(11) with relative difference below $10^{-25}$. Suppressing $W$
gives disjoint intervals in all five cases. Excess tail and a zero first
multiplier row both fail. An initial direct check using C2's fixed grid
was inconclusive at (11.5,48) after rescaling. That precision failure is
why the point comparator uses series reversion at higher precision.

Only after this calculation, compared against certify.py, check_explicit.py
and certificate.json. The old 96-bit cover has 396 low, 16 extension and
704 main boxes. All five series $b,q,Z,V,W$ through degree 48 overlapped
at the same scales at depths 1.99, 2, 2.35, 6 and 11.5 (1,225 comparisons).
The old deep script also passed. C2 uses inverse reflection and rational
bounds, including a separate estimate of the order-three frequency.
The new high-order code uses a different mesh, composition, scales and
tail calculation. It still shares Arb, the reference transformation,
the multiplier argument and analytic majorants. This reproduces the
specified inequalities without an independent derivation of the PDE or
a formal verification of the infinite inductions. Coverage below 2 for all orders requires the additional [lower strip calculation](depth.md).

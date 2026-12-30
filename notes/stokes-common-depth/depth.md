# How close is the common depth to sharp?

See the [outside check](review.md) for scope and limitations.

Run
`python -B checks/depth.py` from the note folder
with python-flint 0.9.0. This checks the additional intervals only.
It uses the C2 and C3 implementations, so it is not a third independent
calculation. Use the joint run in independent.md for the rest of the half-line.


**Enclosure** $\boxed{1.985346 < H_* \le 1.9854}$.
In particular, all the deep signs hold from 1.9854 on. Order 98,304
has a zero in the open interval displayed by the bounds. No largest
zero, uniqueness or sharp endpoint has been established. A local
stationary zero of the reference turning function is separately
enclosed in $(1.98537945,1.98537955)$.

## What the bounds mean

Write $s_2=1,\ s_p=(-1)^{p-1}$ for $p\ge3$, and write $\beta_p$
for the leading coefficient. Let $Z$ be the union of their positive
real zero sets. Define

$$
 H_*=\inf\{H>0:\ \forall h\ge H,\ \forall p\ge2,\ \beta_p(h)\ne0\}.
$$

Then $H_*=\sup Z$, and the same infimum results from requiring
$s_p\beta_p(h)>0$ everywhere on that half-line. Indeed continuity and
the known signs for $h\ge2$ force the sign of each nonvanishing
function on a connected ray. The endpoint is included precisely if the
supremum is not attained. A pointwise statement is very different.
Each fixed order has only finitely many zeros (proof.md, corollary b),
so outside a countable set *every* coefficient is nonzero, even at
arbitrarily small positive depths. The infimum of those individual
good depths is zero. Onset of an eventual sign in the order variable at
one depth is yet another condition. No uniform amplitude follows.

## Extending the upper bound

Use Part C of proof.md with its original $s=-\tau/d$, $R=3.116$
and $U=V+\Delta/p^2$. All decimals in the checks denote exact
rationals enclosed outwards. For **every** $h\ge1.982$ we still have
$\rho\le e^{-3.964}<0.019$ and $d>0.96$. In C5 replace 3.98
by 3.964 and 2.68 by 2.664 throughout, including in the geometric sum.
Indeed $2.664(0.23)=0.61272>0.60$ and
$2(1.8)^2/(1-e^{-2.664})<10$. The monotonicity test at
$m=0.23(12)^2$ still gives $3.964m>2$.
`transfer` checks these changes as well as the earlier inequalities.
Thus the same scaled transfer errors $<0.1$ for $p\ge13$ and
$<10^{-11}$ for $p\ge48$ apply, including at the lower witnesses.

* Orders 2 through 12 use ten closed boxes from 1.9854 to 1.99,
  width at most 0.0005, with C2's exact collision and reflection.
  The previous independent cover starts at 1.99.
* From 13 use closed boxes up to 2. In units of $10^{-8}$ start at
  198540000 and advance by $\lfloor(a-198538000)/80\rfloor$
  from left endpoint $a$, clipping at 200000000. Use degree $N=112$
  until the left end reaches 1.9856, then 96 until 1.988, then 80.
  Use C3's signed polynomial products with the omitted weighted norms of
  $b,q,Z$ bounded by $2,2,0.2$ times $10^{-8}$ respectively.
  Check the three integrated inclusions and composition as in C3.
  The same calculation supplies $e\ge\sum_{k>N}|U_k|$, using 48
  in the denominator even for larger orders.
* For 13 through 47 check $p^2[Uw]_p>1$ directly. For 48 through
  240 use the multiplier inequality from proof.md C3 **only through
  row 240**. A different multiplier covers every order from 240 on.
  Both use the two endpoints of the corresponding closed interval of
  $1/p^2$, so the second includes zero. There is no sampling in order.

For each range start $M_0=1$. At row $j$ take the smaller lower
endpoint for the two prefix convolutions $\sum_{i=1}^{\min(j,N)} U_i M_{j-i}$. When $j>N$ subtract $e\max_{k<j} M_k$.
Use the resulting lower bound for $M_j$ through 240 in the finite
case and through 50 in the infinite case. In the latter continue with

$$
 M_j=M_{50}+(j-50)(M_{50}-M_{49}).
$$

Check that the slope is positive, $M_{50}$ dominates all earlier terms,
and the line is below the row bound through $50+N$.
For $j\ge50+N$, the sufficient slack

$$
 \sum_{i=1}^N U_i M_{j-i}-M_j-e M_{j-1}
$$

is affine in $j$ with positive slope
$(M_{50}-M_{49})(\sum_{i=1}^N U_i-1-e)$, checked at both endpoints.
Hence it stays nonnegative. This uses only finite convolution identities,
so an unbounded multiplier needs no summability hypothesis. All $M_j$
exceed 0.001. The C3 induction gives $[Uw]_p\ge M_p$.
Equation (11) has positive prefactor $>0.75$ before $p^2/4$,
so the scaled sign survives the exact perturbation in both ranges.

## A finite-order obstruction

For a large fixed $p$ put $c_j=4j(p-j)/p^2$ and $w_0=1$.
The reference recurrence is $c_j w_j=[Uw]_j$ for $0<j<p$.
To control cancellation, multiply **the residual** by an auxiliary
series $M$ with $M_0=1$, unrelated to the upper-bound inequalities.
Writing $U^{[N]}$ for the degree $N$ prefix, the following row encloses
$c_j w_j$ below $p$ and $[Uw]_p$ at $p$:

$$
 \sum_{i<j}\left((U^{[N]}M)_{j-i}-c_i M_{j-i}\right) w_i
 \quad\pm\quad e\,\max_k|M_k|\sum_{i<j}|w_i|.
$$

All earlier residuals vanish, including at zero. The error follows
directly by convolution. Combining the two coefficients before multiplying
by the ball for $w_i$ matters near the middle where $c_i$ approaches 1.

The multiplier is a computational choice. From the midpoints of the
positive-degree coefficients of $U$ adjust degrees 3 and 4 to aim for
sum 1 and first moment zero, giving a polynomial $a$. Take rounded
coefficients from $(1-x^{20})/(1-a)$ through degree 96, then repeat
the last value forever. No accuracy or positivity of this approximation
is assumed. The actual prefix of $U$ is never adjusted. Both multiplier
and truncated convolution are constant from $N+96$, so older terms
can be accumulated in one running sum of their combined contributions. In the jet remainder, when
composition is stopped before power $D$, charge $r^D/(1-r)$
and $r^D(D+r/(1-r))/(1-r)$ for the two omitted power sums.

### Reproduction and margins

From the `checks` directory, the original upper run of `python -B depth.py`
passed transfer, 10 low boxes and 533 higher boxes. The script now also
runs the witnesses, checked separately with
`python -B -c "import depth; depth.witnesses()"` for the controls,
turning bracket and order 16,384, then
`python -B -c "import depth; y=depth.obstruction('1.985346',98304); depth.require(y < -1,'opposite sign')"`
for the additional order. Allow several minutes on a busy laptop.
At 144 bits the upper sweep gave integrated image ratios below 0.185,
$e<0.000165$, slope factor $\sum U_i-1-e>2.20\,10^{-6}$
for the truncated sum and $p^2[Uw]_p>579$ at 13 through 47.
The order-64 control at 1.9854 overlapped direct summation with
positive sign. An artificially enlarged tail of one failed the linear
test as intended.

For the lower witnesses $N=192,\ D=32$, with radii
$(2,2,0.2)10^{-12}$ for $b,q,Z$. Integrated ratios were below 0.068.
The following are widened enclosures of **reference** quantities.

| Depth | Order | Tail upper bound | $[Uw]_p$ |
| --- | ---: | ---: | ---: |
| 1.98517 | 16,384 | $1.38\,10^{-10}$ | $[-3.69,-3.68]10^{2007}$ |
| 1.985346 | 98,304 | $1.37\,10^{-10}$ | $[-4.4,-3.8]10^{12076}$ |

Only the strict upper bound $-1$ is needed in each row.
By (11) and the transfer estimate, $-R^p\Theta_s<0$ for the true
coefficient in each case. The same expression is positive at 1.9854.
Thus by continuity there is a sign-changing zero of each respective
order between its tested depth and 1.9854. The huge magnitudes above
are scaled quantities and give no useful physical amplitude estimate.

## Why a turning point alone does not settle the threshold

`python -B critical.py c` printed 1.98541259765625 to 1.9854141235351563
for its finite mesh and approximate integration. Yet
`python -B turning.py 1.9854 1.99` returned a nominal real root already at
1.9854 (about 4.0428 in the coordinate $-\tau$). These are diagnostics,
not reliable enclosures. A separate exploratory calculation bisected a finite-order sign
change under a bracket assumption. Such bisection cannot establish that
the selected zero is the last one.

One can instead test the turning condition inside the reference chart.
For $R=3.12$, write $x_0=3.115872/R,\ X=[3.112/R,1]$.
From Part C, $1-V=b^2 l^2\alpha$, with $Q\log s=b l$.
The calculation checks that the sum of the negative lower coefficients
of $b$, less the omitted norm, is greater than $-1$, hence $b>0$
on $[0,1]$. Also $l>0$ there. Thus $s$ is positive with nonzero
derivative in the interior, by integrating $Q\log(s/(Rx))=bl-1$.
The series solve (10) there by the same tail argument, and are
continuous up to 1. For continuity also in depth one may use the
uniform weighted tail estimates on the box for $b,q,Z,Qb$, whose
unweighted remainders after degree $m>N$ are bounded by their
weighted bounds times $N/m$.

Let $F$ be the degree-176 truncation of $V-1$, with error at most
$e$ on $X$. Use radius $2\cdot10^{-12}$ for $b,q$, one tenth
of that for $Z$, and $D=28$. At the lower depth check $F''<-10$
throughout $X$, so
$\max_X(V-1)\le F(x_0)+F'(x_0)^2/20+e<0$.
At the upper depth $F(x_0)-e>0$. Both spatial endpoints stay strictly
negative throughout the depth interval. The maximum varies continuously,
so at some intermediate depth it vanishes at an interior stationary point.
Thus $\alpha=0$ and its first spatial derivative vanishes there. This
checks local existence only, without uniqueness, a first global contact,
or any large-order asymptotic formula.

A missing implication is a lower obstruction arbitrarily near the
putative limit. One would need, for instance, a sign reversal relative
to the deep sign at some order in every left neighborhood, including
control of the competing complex contributions and of the remainder
as their turning points coalesce. A formal phase without a nonzero
amplitude and error estimate cannot give this. Conversely the multiplier
needs positive convolution slack, including the finite $p^{-2}$
correction and the depth enclosure error. At exact tangency the leading
slack at the maximizing scale vanishes. These are two different gaps.

The first trial lower endpoint 1.98537950 failed the maximum test
(gap about $-4.03\,10^{-8}$). With the widened endpoints above the
lower, upper and spatial boundary tests had positive gaps exceeding
$7.1\,10^{-8},1.5\,10^{-7},1.1\,10^{-5}$, respectively,
including tail error below $7.1\,10^{-10}$.

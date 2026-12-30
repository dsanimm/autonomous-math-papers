# Amplitude and order of the Stokes instability bands

See [review.md](review.md) for checks and limitations. This note concerns the local longitudinal pair
continuing the indicated flat collision, with the Floquet exponent free
to move. "Open" means that the pair has nonzero real parts on an open
interval. We do not require a quantitative approximation by an ellipse.

* At fixed finite $h\ge2$ the all-order common amplitude interval
  remains open as a problem. Below we obtain a sufficient radius for
  orders $2,\ldots,N$. On $2\le h\le11.5$ it can be taken at least
  $\exp[-(5/4)N\log N-O(N)]$, with non-effective constants.
* **No single positive amplitude interval works over all sufficiently large finite depths when order four is included.**
  For every sufficiently large finite $h$ the fourth local band closes at
  $\epsilon_{\rm close}(h)=(\sqrt{20}+o(1))e^{-h}$.
  This is an actual double eigenvalue with no adjacent unstable segment
  of this pair. It does not contradict the fixed-order theorem. It says
  nothing about other pairs at that amplitude, or about a sequence of
  closing amplitudes at one fixed depth.

## What the original estimates control

Source checked 30 Dec IST, [BCMV v3](https://arxiv.org/pdf/2405.05854v3),
pp. 5–6, 12–14, 17, 21–23, 31–38. Theorem 2.3 gives a wave interval
uniform above any positive lower depth. Lemma 2.5 gives Fourier support
and parity. Theorem 1.2 uses Theorem 2.11 and Theorem 4.7, with Lemma
4.8 for the ellipse. Lemmas 4.1–2 use a separating contour and a Kato
map for each collision. Equations (4.13), (4.18)–(4.22), (4.27),
(4.30) and Theorem 5.3 give, writing $\delta=\mu-\phi$,

$$
 D=4\beta^2-T^2,\quad T=T_1\delta+T_2\epsilon^2+
 O_{p,h}(\delta^2+|\delta|\epsilon^2+\epsilon^4),\qquad
 \beta=\epsilon^p(\beta_1^{(p)}+O_{p,h}(|\delta|+\epsilon^2)).
$$

Here $T$ is the reduced Hermitian trace. At its zero the growth
is exactly $|\beta|$. The signed endpoint offsets from this zero
are $\mp2\beta_1^{(p)}\epsilon^p/T_1+O_{p,h}(\epsilon^{p+2})$.
The signs and the smallness neighborhoods require control of the
remainders. The estimates give no order-independent relative error.

Write $c=\sqrt{\tanh h}$, $\Omega(k)=\sqrt{k\tanh(hk)}$,
$k_j=\phi+j$, $s_j=ck_j-\omega_*$, as in proof.md.
At fixed finite depth, uniformly also on compact depth intervals above 2,

$$
 \phi=(cp-1/c)^2/4+O(e^{-a p^2}),\qquad
 T_1=\Omega'(\phi)+\Omega'(\phi+p)
 =2cp/(c^2p^2-c^{-2})+O(e^{-a p^2}).
$$

Here and below $a>0$ may decrease. Indeed the collision equation
$\Omega(\phi)+\Omega(\phi+p)=cp$ first gives $\phi\asymp p^2$
by comparison with square roots, then replacing both terms by square
roots costs exponentially little even after dividing by their derivative.
The complementary frequency gap at fixed $\mu=\phi$ is $c+O(1/p)$.
In $|j|\le Kp$ both branches have derivative $c+O(1/p)$
and each has one resonant index. Outside, $|s_j|\ge c|j|-O(p)$
dominates $\Omega(k_j)\le C p+\sqrt{|j|}$ for large fixed $K$.
Thus the transversality in $\mu$ deteriorates even though isolation
from other modes persists. A fixed gap alone does not bound the
operator perturbation, which differentiates modes of size $p^2$.

## A symmetric two-mode calculation at fixed finite depth

Use the conformal first cosine amplitude $t=\epsilon+O_h(\epsilon^3)$.
The uniform conversion at large depth is justified below. Put
$P=c+p_\epsilon,\ A=1+a_\epsilon,\ K=D_x+\mu,\ D_x=-i\partial_x,$
$F(k)=k\tanh((h+f_\epsilon)k)$. For eigenvalue $i\omega$
and vector $(H,-ig)$, (2.12) becomes

$$
 N_1=(KP-\omega)H-F(K)g,\qquad N_2=(PK-\omega)g-AH .
$$

The rows in order $N_2,N_1$ are symmetric in Fourier coordinates
for real parameters. Keep $g_0,g_p$, solve all $N_2=0$ and
$N_{1,j}=0$ off those indices, and call the two remaining $N_1$
rows $S(g_0,g_p)^t$. Thus $S$ is symmetric, also by analytic
continuation. At $t=0$ its diagonal entries are
$(ck_j+c\delta-\omega)^2-F(k_j+\delta)$, $j=0,p$.
All other Fourier blocks are invertible, with inverse decaying like
$1/|j|$ at infinity for fixed $p,h$. No division by $\Omega$
at a possible zero Fourier frequency is involved.

Use $\xi=p(\omega-\omega_*-c\delta)$. At zero amplitude and zero
detuning the diagonal Jacobian in $(\delta,\xi)$ has rows

$$
 (-F'(k_j),-2s_j/p),\quad j=0,p .
$$

They have opposite second signs and negative first entries. The inverse
is bounded uniformly in order since the rows tend to $(-1,\pm c)$.
Solve $S_{00}=S_{pp}=0$ for $(\delta_c,\xi_c)$. This center need
not coincide with the Kato trace center. Write $b_p(t,h)=S_{p0}$
there. By (2.11) and band addition (5.18)–(5.20), diagonals are even
and the off-diagonal series starts at degree $p$ with parity $p$.
The center is even. At degree $p$ every interaction is maximally
upward, so there is no center correction. With $g_0=1,g_p=0$ the
equations are precisely Part A, steps 0–2 of proof.md. Enforcing $N_2=0$
on the last row gives $N_{1,p}=\Theta$ at that degree. In particular

$$
 b_p=t^p(\Theta_p+O_{p,h}(t^2)),\qquad
 \Theta_p=2\sqrt{\Omega(k_0)\Omega(k_p)}\,\beta_1^{(p)} .
$$

The sign convention matters in comparing different depths.

### A sufficient radius with explicit order dependence

There are constants $r,M>0$ depending only on a compact finite
depth interval in $[2,\infty)$, or on a single such depth, for which
$b_p$ is analytic and bounded by $M$ on
$|t|\le R_p=r p^{-5/2}$. Here are details of the uniform estimates.

1. Use unknowns $(H/p,g)$, rows $(N_1/p,N_2)$, input Fourier
   $\ell^2$ norm weighted by $1+|k_j|/p^2$, output unweighted.
   At zero detuning the non-endpoint flat inverse has numerator
   $\left(\begin{smallmatrix}s_j&F(k_j)/p\\p&s_j\end{smallmatrix}\right)$
   and denominator $s_j^2-F(k_j)$. For $|j|\le Kp$ the numerator
   is $O(p)$ and the denominator has modulus at least a constant
   times $|j||j-p|\gtrsim p$ by the two branch bounds. Outside,
   the numerator is $O(|j|)$ and the denominator $\gtrsim j^2$.
   This proves a uniform weighted inverse bound. At the endpoints the
   retained equation for the eliminated variable has coefficient $-p$.
   Small complex $\delta,\xi$ preserve these bounds by perturbation,
   since $F'$ is bounded in a fixed strip on compact depth intervals.
   Finitely many small orders use isolation (2.34) and compactness.
2. The wave perturbation has operator norm $O(p^2|t|)$ between these
   spaces. Indeed $P-c,A-1=O(t)$ in $C^1$, the differentiated
   products cost $O(p^2)$, and the depth correction is $O(t^2)$
   with bounded multiplier derivative $k^2\operatorname{sech}^2(hk)$
   on slightly reduced complex neighborhoods. The flat extension of
   unit endpoint data has bounded input norm. Neumann inversion gives
   the same for the perturbed extension on $|t|\le r_0 p^{-2}$.
   To bound the output, add $(s_j-\xi/p)N_{2,j}/p$ to $N_{1,j}/p$
   at the endpoints. This cancels the flat $H$ term exactly and the
   remaining perturbation is bounded there. Thus $S/p=O(1)$.
3. All entries have vanishing first derivative in $t$, including
   $p=2$. Cauchy estimates give $S-S|_{t=0}=O(p^5|t|^2)$ on
   half that disk, also for detuning derivatives on smaller fixed boxes.
   The flat diagonal second derivatives are uniformly bounded. On the
   disk $R_p$ choose $r$ small. The inverse flat Jacobian times
   the diagonal equations gives a contraction after subtraction from
   the identity on a small fixed ball (derivative norm below $1/2$,
   displacement at zero below half its radius). This gives the analytic
   center, $|\delta_c|+|\xi_c|=O(p^5|t|^2)$, and the asserted bound.
4. At $\delta_c$ the determinant as a function of real $\xi$ is
   strictly concave locally, uniformly in order. Its flat second
   derivative at zero is $8s_0s_p/p^2<0$, bounded away from zero.
   Its value at $\xi_c$ is $-b_p^2$, its first derivative there
   $-2b_p\partial_\xi S_{p0}$. The latter derivative of the entry is
   uniformly small by step 3, hence the local maximum is at most
   $-b_p^2+O(b_p^2|\partial_\xi S_{p0}|^2)<0$ if $b_p\ne0$.
   There are two nearby complex roots counted with multiplicity.
   Indeed on a sufficiently small fixed circle in $\xi$, the flat
   determinant at $\delta=0$ has a uniform lower modulus proportional
   to the squared radius, and step 3 and the center bound allow Rouché
   after reducing $r$. Conjugation pairs the roots, giving growth
   on an open real Floquet interval.

Consequently for $|t|<R_p$,

$$
 |b_p/t^p-\Theta_p|\le M R_p^{-p}
 \frac{(|t|/R_p)^2}{1-(|t|/R_p)^2}.
$$

Provided $\Theta_p\ne0$ for every $2\le p\le N$, a sufficient
common interval through $N$ is

$$
 0<t<\min_{2\le p\le N}
 R_p\sqrt{\frac{|\Theta_p|R_p^p}{2M+|\Theta_p|R_p^p}} .
$$

The interval is positive by [proof.md, Theorem 2](proof.md) for all
finite $h\ge2$. Its constants are non-effective.
For $2\le h\le11.5,\ p\ge48$, proof.md C2–C5 give

$$
 (d R_0)^p|\Theta_p|>
 (0.75/4)p^2\,10^{-12}-10^{-11}>10^{-13}p^2 ,
 \quad d=c^2,\ R_0\le19 .
$$

This uses the actual multiplier floor and transfer error in (11)
and C3–C5. Thus $|\Theta_p|>10^{-13}p^2 19^{-p}$. Compactness
handles the finite exceptions. Substitution proves the stated
$N$-bound, also after amplitude conversion. For larger fixed finite
depth the same nonvanishing theorem gives a positive finite-prefix
minimum with depth-dependent constants. The displayed exponential
rate is claimed here only on $2\le h\le11.5$. The factorial in Part B is
a fixed-order depth expansion and cannot replace $\Theta_p$ in an
order limit. The reviewed extension in depth.md also supplies nonzero leading terms on its added interval.

**Missing fixed-depth estimate.** One sufficient route is a continuation
of the isolated two-mode problem with transverse, opposite frequency
slopes and controlled off-diagonal derivatives as in step 4, through a
common $0<t<t_0(h)$, plus

$$
 \sup_{p\ge2,\ 0<t<t_0(h)}
 \left|b_p(t,h)/(t^p\Theta_p(h))-1\right|<1 .
$$

A sign-preserving factorization could suffice even with unbounded
relative errors. Neither the shrinking Neumann disk nor the shrinking
sufficient interval disproves such a physical interval. A continuation
may require moving frequency coordinates or a different reduction.

## Letting depth vary. A fourth-band closure

### Uniformity near the limiting collision

For this section fix $p=4$. We justify passing to the limit in
the *next* centered coefficient and bounding the remainder. Continuity
of each fixed-order leading coefficient by itself would not suffice.

In Part A's conformal coordinate let $y$ have cosine coefficient $t$
at frequency one, let $C$ be the wave speed and set $f=\langle y\rangle$.
From BCMV (2.6), (3.22)–(3.25) and proof.md Part A step 1, before
taking top harmonics, one has

$$
 X=1+|D_x|\coth((h+f)|D_x|)y,\quad
 J=X^2-(D_xy)^2,\qquad (C^2-2y)J=C^2,
$$


$$
 q=1-2y/C^2,\quad P=Cq,\qquad
 A=(1-C^2 q D_x(qD_xy))/X .
$$

The zero multiplier in $X-1$ is defined as zero. In fact $X=x_u$,
$B=-Cq y_u$, and the relative potential is $-Cu$ on the
surface, giving the displayed equations without a mean approximation.

For completeness, put $y=t(\cos u+v)$ with $v$ even and free of the
first harmonic. Divide the Bernoulli residual by $t$. At $t=0$,
$v=0,C^2=\tanh h$, its derivative in $v$ has multipliers
$2(c^2 |j|\coth(h|j|)-1)$, with constant multiplier $-2$.
The $C^2$ column is $2\coth h\cos u$. These form a bounded
isomorphism from the indicated $H^s$ subspace times scalars to even
$H^{s-1}$, say $s=6$. With $\rho=e^{-2h}$, the multiplier for
nonzero $j$ uses $(1+z)/(1-z)$, $z=(\rho e^{-2f})^{|j|}$.
This is analytic near $\rho=0,f=0$ in multiplier norm after taking
out the single derivative, by the convergent geometric expansion.
The analytic implicit function theorem therefore gives a uniform
complex $t$ disk up to infinite depth. The same proof locally at
finite depths supplies the compact bounds used above. Each finite-depth
BCMV branch satisfies this equation and agrees by local uniqueness.
Translation by $\pi$ flips $t$, so the speed and mean are even.
For the normalization (3.15), pp. 21–23, the physical first harmonics
projected onto $(\cos x,c^{-1}\sin x)$, divided by its squared
norm, give $\epsilon$. Their integrals after $x=u+\mathcal P(u)$
use $y,C\mathcal P$ for the two profiles and $X\,du$ for the measure,
where $\mathcal P_u=X-1$ and $\mathcal P$ is odd. They are analytic
with uniform bounds and give $\epsilon=t+O(t^3)$ uniformly by parity
and the linear solution. No claim is made for arbitrary depth-dependent
singular reparametrizations.

At infinite depth $\phi=9/4,\omega_*=15/4$. All $k_j$ stay away
from zero in a common complex neighborhood. The symbols $F(k_j+\delta)$
converge to ${\rm sign}(9/4+j)(9/4+j+\delta)$ uniformly as operators
$H^1\to L^2$, by the exponential bound on the hyperbolic tangent in
each half-plane (the real part of the signed argument grows at least
as a positive constant times $h|9/4+j|$). The flat reduced inverse
exists at the limit. Indeed for positive $k$ the only roots are
$9/4,25/4$, and for negative $k$, $k+\sqrt{|k|}\le1/4$.
Neumann inversion and the diagonal Jacobian give a common analytic
disk for the centered entry with convergence there on smaller disks.
This avoids assuming analyticity in $\rho$ for fractional Bloch
frequencies. It also avoids using this argument at odd orders where
the limiting lattice contains zero.

### Exact coefficients and checks

Run from the note folder with standard Python, assertions on.

    python -B checks/amplitude.py

The script works in rational Fourier coefficients indexed by degree
and signed mode. It solves the displayed Bernoulli equation through
degree seven at infinite depth. At degree $n$ the linear factor for
$y_{n,j}$ is $2(|j|-1)$. At odd $n>1$ the positive first mode
instead determines $[t^{n-1}]C^2$ with factor one. The residual
vanishes through degree seven. In particular $[t^2]C^2=1$ and
$y_{6,4}=313/144$ in complex Fourier convention.

At $(\mu,\omega)=(\phi+d_2 t^2,\omega_*+w_2 t^2)$, at each degree
let $r,s$ be the known earlier contributions to $N_1,N_2$ in
mode $j$, and put $l=k_j-\omega_*$. Then
$H=lg+s$, $g=(r+ls)/(|k_j|-l^2)$ off the endpoints. At the
endpoints the higher $g$ coefficients vanish and $r+ls$ is the
Schur entry. At zero shifts the degree-two diagonal pair is $u,v$.
The required shifts solve

$$
 u-(p-1)(d_2-w_2)-d_2=0,\qquad
 v+(p+1)(d_2-w_2)-d_2=0 .
$$

Higher shifts cannot enter degree $p+2$ of the off-diagonal because
it already contains $t^p$ for every detuning. The second implementation
eliminates $H$ first via
$(KP-\omega)A^{-1}(PK-\omega)-F(K)$ on formal coefficients.
Both calculations cover all modes reachable by that degree, including
downward excursions. They share the wave coefficients. The two columns
also agree by symmetry.

| $p$ | $u,v$ | $d_2,w_2$ | centered $[t^{p+2}]b_p$ | without shifts |
|---|---|---|---|---|
| 2 | $-1/16,-27/8$ | $-57/64,-55/32$ | $111/512$ | $303/256$ |
| 4 | $27/8,-125/8$ | $-15/4,-49/8$ | $5/32$ | $2848955/8192$ |

Both leading deep entries vanish. For the order-two control,
$111/(512\sqrt3)=37\sqrt3/512$ agrees with the centered growth
coefficient in [Berti, Maspero and Ventura](https://arxiv.org/pdf/2401.14689),
(2.23) and Proposition 5.1, p. 24. The divisor is the square root of
the absolute product of the two flat frequency slopes in $S$.
At order four the unshifted calculation would give a very different
amplitude scale.

For finite depth Part B gives
$\Theta_4=-(25/8)\rho+O(\rho^2)$, since $2\sqrt{\Omega_0\Omega_4} \to\sqrt{15}$. The script also recomputes the slope with only upward
harmonics, assigning degree two and shift zero to $\rho$. To first
order $c=1-\rho$, $\phi=9/4-15\rho/2$,
$\omega_*=15/4-49\rho/4$ by the square-root collision equation.
Only the first wave harmonic has a linear coth correction $2\rho$.
The Bloch reflections on this upward path are $o(\rho)$.
The mixed degree-six, shift-four residual is exactly $-25/8$.
The script passed all assertions on 30 Dec IST, including this slope,
the two centered values and the distinct uncentered controls.

### Why the zero closes the band

Uniform analyticity and parity now give for $x=t^2$

$$
 b_4/t^4=-(25/8)\rho+O(\rho^2)+(5/32+o(1))x+O(x^2).
$$

The $x$-derivative tends to $5/32$ as $x,\rho\to0$ by the same
uniform disk. Thus there is a simple zero in $x$ between $19\rho$
and $21\rho$ for every sufficiently large finite depth, with
$x/\rho\to20$. This proves the claimed scale. By continuity in
depth, every sufficiently small fixed positive amplitude also meets
such a closing depth (apply the sign test on either side of the scale).
The ordered endpoints can meet and separate again. The argument does
not say the band stays shut at larger amplitudes.

At this zero all of $S$ vanishes. At the limiting flat collision the
$\omega$-derivatives of its diagonals are $3,-5$, its off-diagonal
vanishes identically, and along $\omega=\omega_*+\delta$ both
diagonal derivatives are $-1$. These strict inequalities persist
locally. More explicitly, through the exact closing point take
$\omega=\omega_c+(\mu-\mu_c)$. With $u=\mu-\mu_c$ each diagonal
is $(-1+o(1))u$ and the off-diagonal is $o(1)u$ as the neighborhood
shrinks and depth increases. Hence the determinant is positive there
for $u\ne0$. On two small fixed frequency boundaries on either side
it is negative by the opposite flat slopes. There are two real
frequency roots for each such $\mu$, exhausting the two local roots
by Rouché on a small frequency circle. At $u=0$ there is a double
root with a two-dimensional kernel. For $\mu$ near $\mu_c$, the original spectrum near
$i\omega_c$ is therefore purely imaginary.
The neighborhood can be chosen uniformly for all sufficiently large
depths. This last argument is essential since a zero at a prescribed
Floquet point alone would not rule out a displaced unstable interval.

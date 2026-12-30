# An explicit common depth for the Stokes coefficients

**Result (proof with interval-certified inequalities, 30 December 2026, reviewed).**
For every real $h\ge H_1=23/2$, the sign of $\beta_1^{(p)}(h)$
is positive for $p=2$ and $(-1)^{p-1}$ for every integer $p\ge3$.
This is a sufficient depth. No optimality or common amplitude is asserted.
Run `python -B checks/check_explicit.py` from the note folder for the finite inequalities (Arb, 160 bits).
There is no sampling in depth or truncation of the order range.

Use the notation and exact identities (2)–(9) of Part A of the accompanying
proof. This replaces the whole eventual-sign argument, including the appeal
to finitely many fixed-order asymptotics. The main idea is to multiply a
signed denominator by a positive geometric series before testing its coefficients.

## 1. The wave series

Write $d=c^2,\ d_*=0.99999,\ r=e^{-23},\ \kappa=\rho/(1+\rho)$.
Thus $0<\rho\le r,\ d\ge d_*$. Use $\preceq$ for coefficientwise order
and $|f|$ for the series of absolute coefficients. Let $B=1/A$,
$P_0(z)=A(z)A(\rho z)$ (subscript here names a series), $C=1.00003$.
Set $w=x e^w,\ w(0)=0,\ \sum_{n\ge1} a_n^* x^n=w/(1-w)=x w'$.
By formal inversion $a_n^*=n^n/n!$. These coefficients are increasing.
We claim, for $n\ge1$,

$$
 0\le A_n\le [z^n]P_0\le C^{2n-1}a_n^*,\qquad
 n|B_n|\le C^{2n}a_n^* .                                      \tag{1}
$$


Indeed $q_n=-\lambda_n A_n,\ \lambda_n=(1-\rho^n)/(nd)$ by (2)–(3),
and $qP_0=1$. Write $P_n=[z^n]P_0$. Then

$$
 (1+\rho^n-\lambda_n)A_n
 =\sum_{i=1}^{n-1} A_i(\lambda_i P_{n-i}-\rho^{n-i}A_{n-i}).
$$

For positivity, pair the subtracted products by reversing their indices,
so the subtraction in the parentheses becomes $\rho^i A_{n-i}$.
Now $\lambda_i\ge1/i\ge\rho^i$, and the left factor is positive for
$n\ge2$. Start with $A_1=1/(1-\rho), P_1=1/d$.
Also $(1-1/(nd_*))P_n\le d_*^{-1}\sum_{i<n}P_i P_{n-i}/i$
with sums starting at 1. At $d_*=1$ equality holds for $a_n^*$
by $(1-w)(1+xw')=1$. The extra factor
$(n-1)/(nd_*-1)\le1/(2d_*-1)<C$ proves the bound by induction.
Finally $B=q A(\rho z)$. In the convolution use
$a_i^*a_j^*\le a_{i+j}^*$ (the corresponding binomial probability is
at most one) and $n/(n-j)\le j+1$ for $j<n$. Relative to
$C^{2n-1}a_n^*$, the bound for $n|B_n|$ is at most
$d_*^{-1}\sum_{j\ge0}(j+1)r^j+r<C$, using $nr^n\le r$.

## 2. A finite coefficient comparison

Use $s=-\tau/d,\ Q=s\,d/ds,\ X=\kappa s e^s,\ E=QX=(1+s)X$.
Here $E$ without a subscript denotes a series, distinct from the dispersion
factors $E_j$. Define

$$
 a_0=0.56,\quad L=(1-a_0E)^{-1},\quad W=EL .
$$

Say a series has bound $m$ if $|f| W\preceq mW$. Bounds add and
multiply, and the same rules hold through any fixed degree. A nonnegative
power series in bounded inputs can thus be estimated by scalar substitution
when the scalar sum converges.

Define $U_n=X_n/(\max(n,2)d_*-1),\ F_n=(n+1)U_n$ for $n\ge1$,
both with zero constant term. Use $J=Q^{-1}$ on series vanishing at zero.
For $f,g$ taken from $X,E,F,U,JF,JU$ the following number
$M(f,g)$ satisfies $fgL\preceq M(f,g)W$. In particular
$M(f,E)$ is a bound for $f$. In the formula only, remove the common
factor $\kappa$ from each input and from $E$, using bars for the results.
With $N=30$, put

$$
 u=\frac{[\bar f\bar g]_N}{[\bar E^2]_N},\quad
 v=r\max\left(0,\max_{2\le n<N}
 \frac{[\bar f\bar g]_n-u[\bar E^2]_n}{\bar E_n}\right),
 \qquad M(f,g)=u/a_0+v .                                      \tag{2}
$$

Here brackets denote coefficients. To see why the cutoff is rigorous,
$f_i/E_i^{\rm series}$ and $g_j/E_j^{\rm series}$ decrease weakly
with index, where $E_i^{\rm series}=i\kappa/(i-1)!$.
Their product averaged over $i+j=n$ with weights proportional to
$E_i^{\rm series} E_j^{\rm series}$ is the convolution ratio.
When the sum increases by one, both indices can be coupled to increase weakly.
Indeed the successive ratios $(i+1)/i^2$ of the weights of one index
decrease. Thus the new marginal mass of $i$ divided by its old mass
increases with $i$, with an extra point at the right. The masses cross
at most once, giving stochastic increase. By symmetry $j$ also increases
stochastically, so the new $i$ is stochastically at most the old $i+1$.
Using the same uniform quantile for the two $i$'s realizes the claimed
coupling. Hence the ratio is nonincreasing. This proves
$fg\preceq u E^2+v E$ at all degrees. Multiply by $L$ and use
$a_0 E^2 L=W-E$. The checker uses upper interval enclosures for the
maximum in (2).

## 3. The positive multiplier

In the variable $s$, write $q=1+s+T,\ I=JT,\ Y=X e^I$.
Equation (7) gives $z=-d s\exp(s+I)$ and $T=O(s^2)$.
Put $b=B(-(1-\rho)Y),\ \eta=1-A(-(1-\rho)Y)$.
Both $b-1$ and $\eta$ have leading term $Y$ as functions of $Y$.
By (7),

$$
 (dQ-1)T=-(b-1)-(1+s+T)\eta+2\kappa s .
$$

The series

$$
 Z_0=e^{|I|}\left(1+\sum_{n\ge2} C^{2n}a_n^*
                  (X e^{|I|})^{n-1}\right)
$$

majorizes the absolute series of $(b-1)/X,\eta/X$ and
$R=e^I\,dB(-(1-\rho)Y)/dY$ by (1). Each has constant term one,
so the same holds after subtracting one from each series and the majorant.
For degrees at least two, dividing by $nd-1$ costs at most
$1/(\max(i,2)d_*-1)$ for any contributing factor of degree $1\le i\le n$.
Applying this to $E+X$ and $X$ respectively gives

$$
 |T|\preceq (F+U|T|)Z_0,\qquad
 |I|\preceq (JF+(JU)|T|)Z_0 .                                \tag{3}
$$

The additional $1/n$ in the second inequality is at most $1/i$.

Take $t=0.22,\ \ell=0.017,\ Z=1.403,\ x=M(X,E)$.
If $T,I$ have bounds $t,\ell$, then $Z_0$ has bound $Z$.
Indeed $x<0.1295,\ z_*=C^2 x e^\ell,\ z_*e^{0.154}<0.154$,
so iteration from zero bounds the tree series $w(z_*)$ by $0.154$.
The resulting bound for $Z_0$ is at most $C^2 e^{\ell+0.154}/(1-0.154)<Z$.
Arb checks

$$
 Z(M(F,E)+tM(U,E))<t,\qquad Z(M(JF,E)+tM(JU,E))<\ell .
$$

These close (3) by induction on the degree in the products with $W$.
For clarity, to bound degree $n$ of $|T|W, |I|W$, the right sides
contain a factor $F,U,JF$ or $JU$ of positive order, so the scalar
substitutions for $|T|,|I|$ against $W$ need only degrees through
$n-1$. The induction starts with zero. This argument uses formal series
and needs no assumption of convergence in $s$.

Let $D=dQb=d(E+TX)R$. Using (3) once more gives

$$
 |D-dE|L\preceq d\,\epsilon W,\qquad
 \epsilon=Z-1+Z^2(M(F,X)+tM(U,X))<1-a_0/d_* .
$$

In particular $K=(D-a_0 E)L\succeq0$. Also $DL\succeq0$.
For $0\le y\le1$, $L(s)/L(ys)=1+a_0(E(s)-E(ys))L(s)\succeq0$.
Thus $D(ys)L(s)\succeq0$, and integration in $dy/y$ gives
$(b-1)L\succeq0$. By (7) the coupling series satisfies

$$
 \gamma=\frac{bL}{1-K}\succeq L,\qquad
 G_n=[s^n]\gamma\ \ge\
 \max\{0.55\rho\, n/(n-1)!,\ (0.5\rho)^{\lceil n/2\rceil}\}\quad(n\ge1).
                                                                    \tag{4}
$$

Use the linear term of the geometric series and then a composition into parts of size two
and at most one part of size one, since $a_0\kappa>0.55\rho$.

Write $\|f\|=\sum |f_n|$. Since $a_0 E(1)<1$, summing inequalities
against $W$ and cancelling $W(1)>0$ is legitimate by nonnegativity.
By (3), $F\preceq3.01X,\ U\preceq1.01X$ give
$\|I\|\le\|T\|\le(3.01+1.01t)e Z\rho<13\rho$.
Similarly $\|D\|\le (1+\epsilon)2e\rho,\ \|b-1\|\le\|D\|/d_*$.
Consequently

$$
 \|q\|\le2.01,\quad \|P\|\le1.01\ (P=s+I),\quad \|\gamma-1\|<20\rho .
                                                                    \tag{5}
$$


## 4. Bounding the reflected terms

Keep the common factor $\tau^\phi$ outside the series, so changing
variables multiplies the coefficients at level $j$ by $(-d)^j$.
Let $v_j$ be the new coefficients of the unknown called $g$ in Part A,
with $v_0=1,v_p=0$, and $H_j$ those of $q\rho_g$.
Set $\delta_i=k_i(1-E_i)=2k_i\rho^{k_i}/(1+\rho^{k_i})$.
The two equations preceding (8), solved together, give for $0<j<p$

$$
 v_j=\frac{S_j\sum_{i<j}G_{j-i}S_i v_i+H_j}{d_j},\qquad
 \Theta_s=(-d)^p\Theta
   =\Omega_p\sum_{i<p}G_{p-i} S_i v_i+H_p .                         \tag{6}
$$

Here $d_j\ge d j(p-j)$ and $|S_j|\le p$. No division by $S_j$
is needed. In the variable $z/(-d)=s e^P$, write the corresponding
coefficients as $v_i^z$, again removing the leading power in that
variable with the same normalization. Precisely,
$v(s)=\sum_i v_i^z s^i e^{k_iP}$. Formal residue substitution
$d\log(s e^P)=q\,d\log s$ gives

$$
 v_i^z=[s^i]v(s)q e^{-k_iP},\qquad
 H_j=\sum_{i\le j}\delta_i v_i^z [s^{j-i}]q e^{k_iP}.               \tag{7}
$$


Put $b_*=0.2499,\ m=b_*(p-1)^2$. Since
$pc=\Omega_0+\Omega_p\le\sqrt{\phi}+\sqrt{\phi+p}$,
$\phi\ge(pc-1/c)^2/4\ge m$ (use $pd-1\ge(p-1)(2d_*-1)$).
On this range $k\rho^k$ and $k\rho^k/(1+\rho^k)$ decrease
since $23b_*>2$. Thus $\delta_p\le\delta_0<0.01$. Subtraction of
squares gives

$$
 \Omega_0=\tfrac12(pc-1/c-(\delta_0-\delta_p)/(pc)),\qquad
 \phi=\Omega_0^2+\delta_0\le(p-1)^2/4+0.01 .
$$

In particular $k_i\le p^2$ through level $p$.
For $V_j=\max_{i\le j}|v_i|$, (5) and (7) give

$$
 |H_j|\le e_p V_j,\qquad e_p=10p^2 e^{2.02\phi}\rho^\phi .
$$

Indeed each summand costs at most
$2(2.01)^2p^2 V_j e^{2.02\phi}\rho^\phi(\rho e^{2.02})^i$.
Keeping the zeroth term separate also gives

$$
 |H_p-\delta_0[s^p]q e^{\phi P}|
 \le62p^2 V_p e^{2.02\phi}\rho^\phi\rho .                           \tag{8}
$$


## 5. Orders at least four

For all $p\ge3$, $e_p\le10p^2 e^{-20m}<10^{-6}$, decreasing
in this upper bound from $p=3$. With $M=50p\rho$, (6) gives
$|v_j|\le M V_{j-1}+2 e_p V_j$. Put $V=V_p$. Since $2e_p<1/2$, we have $V_j\le(1+2M)V_{j-1}$ by absorbing at the current
maximum. Hence $V\le e^{100p^2\rho}$.
Let $v^0,\Theta_s^0$ solve (6) without the $H$'s.
The maximum difference of the $v$'s through level $j$ is at most
$2e_p V(1+M)^j$, by induction from zero. Consequently

$$
 |\Theta_s-\Theta_s^0|
 \le e_p V(1+40p^2\rho(1+M)^p)
 \le 40p^2 e^{0.01p^2+2.02\phi}\rho^\phi .                         \tag{9}
$$

Here use $1+u\le e^u$ and $190r<0.01$.

By (4) and (6), $S_i v_i^0\le0$ by induction from $-\Omega_0$.
Thus $\Theta_s^0\le-\Omega_0\Omega_p G_p$. For $p\ge4$,
$\Omega_p\ge\Omega_0>1$ since $m-0.01>1$.
At $p=4$, (9) is less than $0.3\rho$, below (4).
For $p\ge5$, $\lceil p/2\rceil\le 3p/5<m$. Divide the logarithm
of the right side of (9) relative to $(\rho/2)^{\lceil p/2\rceil}$
by $p^2$. It is at most

$$
 \log(40p^2)/p^2+0.01-(23-2.02)b_*(1-1/p)^2+(23+\log2)3/(5p).
$$

Each term is nonincreasing and the value at five is negative.
Thus $\Theta_s<0$ throughout this range.

## 6. Orders two and three

For $0<\phi\le y$, (5) gives

$$
 \|q e^{\phi P}-(1+s)e^{\phi s}\|
 \le 13r(1+2y)e^{1.01y}=:J_y
$$

by integrating the exponential along the segment between $s$ and $P$.
For $V\le2$, the error in (8) is bounded by
$\rho^\phi R_{p,y}$ with $R_{p,y}=124p^2 e^{2.02y} r$.

At $p=3$, $1-6\rho\le(3d-1)^2/4\le\phi\le1+2m r^m< f=1.001$.
It follows that $\rho^\phi/\rho\le e^{6\cdot23r}< f$ by monotonicity
of $x e^{-x}$ for $x\ge23$. In particular $\delta_0\le2 f^2\rho$,
$\Omega_0>0.99$ and $\Omega_p>1.99$ (use $\Omega_p\ge(pc+1/c)/2$).
The current-maximum bound in Section 5 gives $V\le2$ and
$|v_1|,|v_2|<5\cdot10^{-6}$ by (6). Hence

$$
 |H_3|/\rho\le2 f^2(f^3/6+f^2/2+J_f)+f R_{3,f}<1.35 .
$$

The terms with $i=1,2$ in the final convolution cost less than
$0.001\rho$ by (5). The negative term at $i=0$ has magnitude at least
$0.99\cdot1.99\cdot0.55\cdot(3/2)\rho>1.62\rho$ by (4).

At $p=2$, $b_*\le\phi\le y=0.26$. Equation (6) gives
$|v_1|\le(80r+e_2)V/d_*<V/2$, hence $V=1$.
Here the reflection has the opposite effect. Its leading coefficient
in (8) uses $[s^2] (1+s)e^{\phi s}=\phi+\phi^2/2$, so

$$
 H_2/\rho^\phi\ge 2b_*(b_*-J_y)/(1+r^{b_*})-R_{2,y}>0.12 .
$$

All convolution terms together cost at most $160\rho<0.12\rho^\phi$.
Thus $\Theta_s>0$ for order two and $\Theta_s<0$ for order three.
Undoing $(-d)^p$ and using the positive divisor in Part A (6)
proves the stated signs. The band implication is the one in the original
claim, separately for each depth and order.

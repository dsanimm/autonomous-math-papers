# Instability-band coefficients of small Stokes waves in deep water

[BCMV] = arXiv:2405.05854, [BCMV2] = arXiv:2501.01390. Notation: rho = e^{-2h}, c = sqrt(tanh h), so c^2 = (1-rho)/(1+rho); phi = phi(p,h) > 0 the collision wavenumber, k_j = phi + j, E_j = tanh(h k_j), Omega_j = sqrt(k_j E_j), t_j = sqrt(k_j/E_j), omega_j^s = c k_j - s Omega_j, omega* = omega_0^- = omega_p^+. a_l, p_l are the top coefficients a_l^[l], p_l^[l]. phi_inf = (p-1)^2/4.

**Theorem 1 (fixed p).** For every integer p >= 2, as h -> infinity,

    beta_1^(p)(h) = C_p e^{-2h} + D_p e^{-(p-1)^2 h/2} + R_p(h),
    C_p = (-1)^(p-1) (p+1) sqrt(p^2-1) / (4 (p-1)!),
    D_p = 2 (-1)^p phi_inf^p (phi_inf + p) / (p! sqrt(p^2-1)),

with R_2 = O(h e^{-h}), R_3 = O(h e^{-4h}), R_p = O(e^{-4h}) for p >= 4. The leading terms are (3 sqrt3/64) e^{-h/2} for p=2, (2 sqrt2/3) e^{-2h} for p=3 and C_p e^{-2h} for p>=4; none vanishes.

**Theorem 2 (uniform in p).** With H = 1.9854, for all h >= H and all p >= 2, beta_1^(p)(h) != 0. Its sign is + for p = 2 and (-1)^(p-1) for p >= 3.

**Corollaries.** (a) For h >= H every band p >= 2 is open: by [BCMV], Theorem 1.2, beta_1^(p)(h) != 0 implies that the p-th isola exists for all sufficiently small amplitudes (how small may depend on p and h). (b) For each p the zeros of beta_1^(p) are finite in number (Conjecture 2.2 of [BCMV2]) and lie in (0,H), the same interval for all p. (c) Counted with multiplicity their number is odd if p = 2 or p is odd, and even if p >= 4 is even.

*Proof of (b), (c).* beta_1^(p) is real analytic on (0,infinity) and tends to -infinity as h -> 0+ ([BCMV], Theorem 6.1), so its zeros in (0,H) stay away from 0 and are finite in number. The sign is negative near 0 and is given by Theorem 2 for h >= H; the parity is odd exactly when these signs differ. QED

Theorem 2 combines Part C and the half-line proof with Part D below. The original Part C certificate covers the compact range from 2 plus orders through 32 down to 1.99. Its ranges and receipt remain unchanged. For current scope see [review.md](review.md).

# Part A. Exact reduction

## Step 0. The formula used
[BCMV] (5.11)-(5.12): with j_0=0, s_0=-1, j_{q+1}=p, s_{q+1}=+1, and
X_i = a_{l_i} - p_{l_i}(s_i t_{j_i} + s_{i+1} t_{j_{i+1}}), l_i = j_{i+1}-j_i,

    beta_1^(p) = sum_{q=0}^{p-1} sum_{0<j_1<..<j_q<p} sum_{s_1..s_q=+-1}
       4^{-(q+1)} sqrt(Omega_0 Omega_p) prod_{i=1}^q [ s_i Omega_{j_i} / (omega_{j_i}^{s_i} - omega*) ] prod_{i=0}^q X_i.     (1)

(The factors sqrt(s) conj(sqrt(s')) telescope to sqrt(-1)=i, cancelling the 1/i.)

## Step 1. The top Stokes coefficients come from one scalar equation
For f = sum eps^l f_l(x) with f_l a trigonometric polynomial of degree <= l, let f^(z) = sum_l f^_l z^l, where f^_l is the coefficient of e^{ilx} in f_l. This top part is multiplicative, (fg)^ = f^ g^, because l_1+l_2 = l = m_1+m_2 with m_i <= l_i forces m_i = l_i. Hence it commutes with composition and with quotients. A Fourier multiplier m(D) acts on it as m(k) on z^k, d/dx acts as i theta with theta = z d/dz, and constants keep only their order-0 value: c_eps^ = c, and the depth correction f_eps (order eps^2, mode 0) disappears.

Use the variable u of [BCMV] (Levi-Civita), x(u) = u + P(u), y(u) = eta(x(u)), P = H coth((h+f)|D|) y; Z = x+iy is the boundary value of the conformal map from a strip. In the wave frame the flow has a complex potential which is constant in imaginary part on bottom and surface and has period increment -2 pi c_eps. In the strip it is therefore -c_eps (u+iv) up to a constant, so the velocity (V-c_eps, B) satisfies V - c_eps - iB = -c_eps/Z_u. With J = x_u^2+y_u^2:

    V - c_eps = -c_eps x_u/J,   B = -c_eps y_u/J.

*Bernoulli.* Put v = psi_x. By [BCMV] (espVB), V-c_eps = (v-c_eps)/(1+eta_x^2) and B = eta_x (V-c_eps). The second equation of the travelling-wave system is c_eps v - eta - v^2/2 + B^2(1+eta_x^2)/2 = 0. Since B^2(1+eta_x^2) = (v-c_eps)^2 - |(V-c_eps,B)|^2, it reads |(V-c_eps,B)|^2 = c_eps^2 - 2 eta. Thus c_eps^2/J = c_eps^2 - 2y.

*The coefficients.* By the definition (def:pa) of [BCMV], c + p_eps(u) = (c_eps - V)/x_u = c_eps/J and 1 + a_eps(u) = (1 + (V-c_eps) B_u/x_u)/x_u = (1 - (c_eps/J) B_u)/x_u.

Take top parts, writing y = sum_{k>=1} y_k z^k, (Ky)_k = k coth(hk) y_k, q = (1/J)^, and note P_u^ = Ky, y_u^ = i theta y:

    (c^2 - 2y) [ (1+Ky)^2 - (theta y)^2 ] = c^2,   y_1 = 1/2,            (2)
    q = 1 - 2y/c^2,   1 + p^/c = q,   A_hat := 1 + a^ = (1 - c^2 q theta(q theta y))/(1+Ky),    (3)

with p_l = 2 c q_l, a_l = 2 (A_hat)_l for l >= 1. The coefficient of y_k in the order-k part of (2) is 2(c^2 k coth(hk) - 1), nonzero for k >= 2 and tending to 2(k-1); so (2) determines y, with every y_k a smooth function of rho near rho = 0.                         (4)

## Step 2. beta as an obstruction
Let D act on z^{phi+j} as multiplication by k_j, and T as k_j E_j. For pairs (H,g) of formal series z^phi sum_{j>=0}(.)_j z^j define

    N1 = c D(qH) - omega* H - T g,     N2 = c q D g - omega* g - A_hat H.

Write N = M + sum_{l>=1} P_l (P_l raises the mode by l). On mode j,
M_j = [[c k_j-omega*, -Omega_j^2],[-1, c k_j-omega*]]. Put e_j^s = (s Omega_j, 1)^T and l_j^s = (1, s Omega_j). Then M_j e_j^s = (omega_j^s-omega*) e_j^s, l_j^s M_j = (omega_j^s-omega*) l_j^s, l_j^s e_j^{s'} = 2 s Omega_j if s=s' and 0 otherwise. Since P_l(H,g) from mode j is (p_l k_{j+l} H/2, p_l k_j g/2 - a_l H/2) and k_j = Omega_j t_j,

    l_{j+l}^{s'} P_l e_j^s = -(1/2) s s' Omega_j Omega_{j+l} [ a_l - p_l (s t_j + s' t_{j+l}) ].     (5)

Let v_0 = e_0^- (so M_0 v_0 = 0), and for 0<j<p let v_j solve (Nv)_j = 0; M_j is invertible since omega_j^{+-} != omega* for these j. For any choice of v_p put (Nv)_p = r and Theta = l_p^+ r. As l_p^+ M_p = 0, Theta does not depend on v_p. Expanding, M_j^{-1} = sum_s e_j^s l_j^s /(2 s Omega_j (omega_j^s-omega*)), and (5) give

    Theta = sum (-1)^q prod_{i=0}^q [ -(1/2) s_i s_{i+1} Omega_{j_i} Omega_{j_{i+1}} X_i ] / prod_{i=1}^q [ 2 s_i Omega_{j_i}(omega_{j_i}^{s_i}-omega*) ].

The product of all s_i s_{i+1} is s_0 s_{q+1} = -1, so each term equals (1/2) 4^{-q} Omega_0 Omega_p prod[ s_i Omega_{j_i}/(omega_{j_i}^{s_i}-omega*) ] prod X_i. Comparing with (1),

    beta_1^(p) = Theta / (2 sqrt(Omega_0 Omega_p)).                        (6)

## Step 3. A closed form for the coupling
Put A = 1 + Ky + theta y and a = 1 + Ky - theta y. Since coth x - 1 = e^{-2x}(coth x + 1), the coefficients satisfy a_k = rho^k A_k, i.e. **a(z) = A(rho z)**. Equation (2) says q A a = 1. Let tau = z + O(z^2) be the formal variable with q theta = tau d/dtau =: Q (it exists because q(0)=1), and alpha := A_hat/q. Claim:

    alpha = a + c^2 (Qa)/a,      c^2 Q q = -(1/a - a q),      Q z = q z.        (7)

Proof. theta y = (A-a)/2 and q = 1-2y/c^2 give c^2 theta q = -(A-a); multiply by q and use qA = 1/a for the second formula. Next q(1+Ky) = q(A+a)/2 = (1/a+aq)/2 and q theta(q theta y) = Q^2 y = -(c^2/2)Q^2 q, so alpha = [1+(c^4/2)Q^2 q]/[(1/a+aq)/2]. By the second formula, c^2 Q^2 q = Qa/a^2 + a Qq + q Qa = Qa(1+a^2 q)/a^2 - (1-a^2 q)/c^2. Hence the numerator is (1/2)(1+a^2 q)(1+c^2 Qa/a^2), the denominator is (1+a^2 q)/(2a), and the quotient is a + c^2 Qa/a. QED

With b := 1/a and gamma := 1/alpha this reads gamma = b/(1 - c^2 Qb).

## Step 4. An exact recursion for Theta
Let R = qH, rho_g := Dg - Tg = z^phi sum_j k_j(1-E_j) g_j z^j (g_j the z-coefficients). Then q N1 = 0 and N2 = 0 (below order p) read

    (cQ - omega*) R - Q g + q rho_g = 0,    (cQ - omega*) g = alpha R =: u.

Expand in tau^{phi+j}; from now on g_j, u_j, R_j, (q rho_g)_j are tau-coefficients. Let S_j = c k_j - omega* = cj - Omega_0; S_0 = -Omega_0, S_p = Omega_p. Order 0: g_0 = 1, u_0 = -Omega_0. For 0<j<p: u_j = S_j g_j and S_j R_j - k_j g_j + (q rho_g)_j = 0. Multiply the latter by S_j and use R = gamma u:

    d_j u_j = S_j^2 sum_{i<j} gamma_{j-i} u_i + S_j (q rho_g)_j,     d_j := k_j - S_j^2.       (8)

At order p use the freedom in v_p to take g_p = 0 and u_p = 0. Then the residual of N2 vanishes and

    Theta = S_p sum_{i<p} gamma_{p-i} u_i + (q rho_g)_p.                      (9)

d_j + c^2 j^2 is affine in j, d_0 = k_0(1-E_0) >= 0 and d_p = k_p(1-E_p) >= 0, so d_j >= c^2 j(p-j) > 0 for 0<j<p.

# Part B. Proof of Theorem 1
Let delta = rho, kappa_0 = e^{-2h phi}. As h -> infinity, phi = phi_inf + O(delta+kappa_0) ([BCMV], Lemma 2.7), Omega_0 -> (p-1)/2, Omega_p -> (p+1)/2, 1-E_0 = 2 kappa_0 + O(kappa_0^2), 1-E_j = O(kappa_0 delta^j).

*Limit data.* At rho=0: a=1, c=1, so Qq = q-1, q = 1-tau, and Qz = (1-tau)z gives z = tau e^{-tau}.

*gamma.* a = 1 + F_1 rho z + O(rho^2) with F_1 = 2y_1/(1-rho) = 1+O(rho). By (7), alpha = 1 + delta(z+Qz) + O(delta^2) = 1 + delta tau(2-tau)e^{-tau} + O(delta^2). Hence gamma_p = -delta alpha'_p + O(delta^2) with
alpha'_p = 2(-1)^{p-1}/(p-1)! - (-1)^{p-2}/(p-2)! = (-1)^{p-1}(p+1)/(p-1)!  (p >= 2).

*Theta.* In (8), gamma_k = O(delta) (k>=1), (q rho_g)_j = O(kappa_0) and d_j -> j(p-j) != 0, so u_j = O(delta+kappa_0) for 0<j<p. By (9), Theta = -Omega_0 Omega_p gamma_p + (q rho_g)_p + O((delta+kappa_0)^2). In (q rho_g)_p only the mode 0 of rho_g matters at first order: it equals 2 kappa_0 phi_inf [tau^p] (1-tau)e^{-phi_inf tau} = 2 kappa_0 (-1)^p phi_inf^p (phi_inf+p)/p!, up to O((delta+kappa_0)^2).

*Conclusion.* By (6) and sqrt(Omega_0 Omega_p) = sqrt(p^2-1)/2 + O(delta+kappa_0),
beta_1^(p) = (sqrt(p^2-1)/4) delta alpha'_p + D_p kappa_0 + O((delta+kappa_0)^2) = C_p delta + D_p kappa_0 + O((delta+kappa_0)^2).
Finally kappa_0 = e^{-2h phi_inf}(1+O(h(delta+kappa_0))). For p=2, kappa_0 ~ e^{-h/2} dominates and D_2 = 3 sqrt3/64. For p=3, kappa_0 ~ delta and C_3+D_3 = sqrt2 - sqrt2/3 = 2 sqrt2/3. For p>=4, phi_inf >= 9/4 and kappa_0 = O(e^{-4.5h}). These agree with the three cases in [BCMV2], Theorem 2.1. QED

# Part C. Explicit depth and interval certificate

**Proof with computer-assisted inequalities, 30 December 2026. See review.md for the independent assessment.** Use `explicit.md` for the entire half-line $h\ge23/2$.
Its Sections 1–6 give a separate all-order proof there. We use its exact
identities below, but none of its small-$\rho$ estimates without a new bound.
Use the manuscript verifier for a temporary replay of check_explicit.py
and certify.py. The latter generates certificate.json using Arb
at 96 bits. The intervals in the output are closed. The initial partition
and every bisection use exact dyadic endpoints in thousandths before Arb
division by 1000. Midpoints used to choose scales do not replace intervals.

## C1. Direct certificate for orders 2 through 12

Take $1.99\le h\le 11.5$. Write $d=c^2,\ \kappa=\rho/(1+\rho)$,
$s=-\tau/d,\ Q_s=s\partial_s,\ b=1/A(\rho z)$.
Then $Q_s z=qz,\ dQ_s q=q/b-b,\ z=-ds+O(s^2),\ q=1+s+O(s^2)$.
The function **initial** computes $A$ by the triangular identity in
Section 1 of the deep-water proof. Its formula for $P_n$ follows from
$qP_0=1$ in that section's notation. **low** computes the displayed
series and $\gamma=b/(1-dQ_s b)$ to degree 12.

Use (6)–(7) of that proof with $P=Q_s^{-1}(q-1)$ of constant term zero.
For the collision root, **collision** brackets the increasing function
$\sqrt{x\tanh(hx)}+\sqrt{(x+p)\tanh(h(x+p))}-pc$ on $[0,p^2]$.
Larger $h$ and smaller independent $c$ give a lower root, and vice versa.
Bisection only discards an interval on a strict sign. Write
$a_j=\sum_{i<j}v_i^z[s^{j-i}]e^{k_iP}$. Then $v_j^z=v_j-a_j$.
In $H_j$ the last summand is $\delta_j(v_j-a_j)$, so the denominator
for $v_j$ is $d_j-\delta_j$, checked positive for $0<j<p$.
Here $d_j=dj(p-j)+(1-j/p)\delta_0+(j/p)\delta_p$ by affine interpolation.
Set $v_p=0$. The final right side is $\Theta_s=(-d)^p\Theta$.
Arb certifies it positive at order two and negative at orders 3–12.

## C2. Scalar equation for the reference problem

For $p\ge13$ first set all dispersion defects $\delta_i$ to zero,
including in the collision. Keep the actual wave series and speed.
Use bars for these reference quantities:

$$
 \bar\Omega_0=(pc-1/c)/2,\quad \bar\Omega_p=(pc+1/c)/2,\quad
 \bar\phi=\bar\Omega_0^2,\quad
 \lambda=\bar\omega_*/c^3=(p^2-d^{-2})/4 .
$$

We will bound the entire change back to the exact problem in C5.

Choose a scale $3\le R_0\le19$, called R in the code. With
$Q=x\partial_x,\ l=1-\kappa R_0 x/10$, define $s=R_0 x+O(x^2)$
by $Q\log s=b l$. Thus $Q=b l Q_s$. Put $Z=\rho^2 z,\ Y=A(Z)$,
$T=(\theta A)(Z)$, where $\theta$ acts before composition. Then

$$
 QZ=b l q Z,\qquad dQq=l(q-b^2),\qquad
 dQb=l q\{bY^2-Y+d b^2 T/Y\}.                                  \tag{10}
$$

Indeed $1/A(w)=q(w)A(\rho w)$ and $d\theta q(w)=A(\rho w)-A(w)$.
Differentiate at $w=\rho z$ and use $Q\log z=b l q$.
The linear coefficients of $Z,b,q$ are $-\rho^2 d R_0,\kappa R_0,R_0$.
**wave** computes coefficients successively in this order. At degree
$n\ge2$ the divisors are $n-1,nd-1,nd-1$, respectively.

Take the two equations before (8) in Part A, with residual $F=qN_1$
in the first equation and zero in the second through level $p$.
Use leading power $s^{\bar\phi}$ with $g_0=1$. Divide $R,g,F$
by $s^{\bar\omega_*/c}$, retaining their names. The new exponent is
$\nu=-\bar\Omega_0/c=-p/2+1/(2d)$, and
$F=s^\nu(\bar\Theta_s s^p+O(s^{p+1}))$. Set $r=bR$. The equations become

$$
 dQr=l r+b^2l\bar\omega_* g+c b^2 l F,\qquad
 cQg=l\alpha r,\quad \alpha=(1-dQ_s b)/b.
$$

Let

$$
 L=Q\log(b\sqrt l),\quad V=1-bl^2+d l Qb,\qquad
 W=QL-L^2+lL/d-(Ql)/(2d)+(1-l^2)/(4d^2).
$$

Apply $Q-2L$ to the first equation after moving $lr$ to the left.
The right side becomes $b^2l^2\alpha\bar\omega_*r/c+c b^2l QF$,
where $b^2l^2\alpha=1-V$. Substitute

$$
 r=-\bar\Omega_0 R_0^\nu b\sqrt l\,x^{1/(2d)}
       \exp\{Q^{-1}(l-1)/(2d)\}\,x^{-p/2}w,\qquad w_0=1 .
$$

This removes the first derivative before the factor $x^{-p/2}$.
After division by the prefactor and $d$, the left side on $w$ is
$Q(Q-p)w+(\lambda V+W)w$. In particular, writing
$U=V+(4W-V/d^2)/p^2$, we have

$$
 j(p-j)w_j=(p^2/4)[Uw]_j\quad(0<j<p),\qquad
 -R_0^p\bar\Theta_s=\frac{c\bar\Omega_0}{\nu+p}\frac{p^2}4[Uw]_p.   \tag{11}
$$

The last identity uses the first nonzero possible level of $QF$.
The factor $c\bar\Omega_0/(\nu+p)$ exceeds 0.75 for $d\ge0.96,p\ge13$.
**finite** checks $p^2[Uw]_p>1$ for 13–47 over $[2,11.5]$,
and 13–32 over $[1.99,2]$. This proves $-R_0^p\bar\Theta_s>0.1$
in those finite ranges.

## C3. One multiplier for all orders from 48 on each box

On $[2,11.5]$, **positive** constructs $M_0=1,\ 10^{-12}<M_j\le3/8$
for $j>0$ with $(1-U)M\preceq1$ coefficientwise for *all* $p\ge48$.
For each $j$, it computes a lower bound on $[UM]_j$ using the known
coefficients through $N$ and subtracting the absolute tail bound from C4
when $j>N$. It minimizes the convolution over the two endpoints of
$0\le1/p^2\le1/48^2$, valid by affinity. It uses that lower bound capped
at $3/8$ for $M_j$. Once $N$ consecutive values equal the cap, the
test $(3/8)(\sum_{i=1}^N U_i-1)>\mathrm{err}$ at both endpoints
allows the same cap forever.

To see why this suffices, write $D_j=j(p-j)$, $B=p^2/4$.
Multiply $B Uw-Dw$ by $M$, where $D$ acts diagonally.
Below level $p$ the result is zero. At each $1\le j\le p$,
assuming $w_i\ge0$ for $i<j$, its coefficient is at least

$$
 -D_j w_j+\sum_{i<j} M_{j-i}(B-D_i)w_i\ \ge\ -D_j w_j+B M_j .
$$

This proves positivity inductively through $p-1$. At $p$ the
coefficient is $B[Uw]_p$, hence $-R_0^p\bar\Theta_s>10^{-11}$.
No assertion of positivity of the original coupling at these depths is needed.

## C4. Why the series tail bound is rigorous

Use $N=52$ or 64 as recorded in **check_large** and the norm
$\|f\|=\sum_{i\ge0}(1+i/N)|f_i|$. Its weights are submultiplicative.
In **tail**, each Jet holds the prefix through $N$, a polynomial of
upper bounds for the weighted absolute prefix and a scalar bound on
the weighted tail. Products charge degrees above $N$ of the product of
the two bounding polynomials, plus every pair involving at least one tail.
For reciprocals take the degree-$N$ inverse polynomial $g$.
The product tail bounds $\|1-fg\|$ by some $e<1$, so the inverse
tail is bounded by $\|g\|e/(1-e)$ by geometric summation.

Throughout $h\ge1.99$, $\rho<0.019,\ d>0.96$. Section 1 of
the deep-water proof through its estimate for $P_n$ applies with
$d_*=0.96,\ C=1.09$ since $1/(2d_*-1)<C$ and $n\rho^n<1$.
Thus $A_n\le4^n$ by $n^n/n!\le e^n,\ C^2e<4$.
For $Y,T$ use the exact prefixes by composition. For their tails use
Horner products through power 13 and add $\sum_{i\ge14}i(4\|Z\|)^i$,
checking $4\|Z\|<1$.

Assume tail bounds $2\cdot10^{-6},2\cdot10^{-6},2\cdot10^{-7}$
for $b,q,Z$ respectively. Hold their exact prefixes fixed, and replace
all higher coefficients simultaneously by the integrated right sides of
(10), dividing degree $n$ by $dn,dn,n$, respectively. **tail** checks
that all three bounds map strictly inside themselves, using $n\ge N+1$.
For the first equation in the code use $bY^2-Y=(b-1)Y^2+(Y-1)Y$.
Starting with zero tails, these iterations converge coefficient by coefficient.
Indeed at each new degree in the order $Z,b,q$, the diagonal factors are
$1/n,1/(dn),1/(dn)$, all below one in modulus. The other inputs at that
degree or earlier converge by induction, so the scalar affine iterations
converge to the unique formal solution. The bounds survive on every finite
partial sum, hence on the whole tail.

Now use (10) to bound the weighted tail of $Qb$, then form $L$.
The unweighted tail of $QL$ costs at most $N$ times the weighted
tail of $L$. Products as above give unweighted tail bounds $V_e,W_e$
for $V,W$, since the remaining pure polynomials in $l$ have degree
at most two. Thus $\mathrm{err}=V_e+4W_e/48^2$ bounds
$\sum_{i>N}|U_i|$, using $0<1-1/(dp)^2<1$.

## C5. Returning to the exact collision and reflection

Here $p\ge13,\ h\ge1.99$. Return to $s$, with norm
$\sum |f_i|2^{-i}$ instead. We first show

$$
 \|q\|\le1.8,\quad \|P\|\le0.65,\quad \|\gamma-1\|\le0.4 .
$$

Write $q=1+s+T_0,\ P=s+Q_s^{-1}T_0$. If $\|T_0\|\le0.3$,
then $\|P\|\le0.65$ and $\|\rho z\|\le0.019 e^{0.65}/2<0.019$.
With $a=A(\rho z)$, the preceding $4^n$ bound gives
$\|a-1\|\le0.076/0.924<0.083,\ \|b-1\|<0.091$.
At degrees at least two $(dQ_s-1)T_0=q(a-1)-(b-1)$, so
$\|T_0\|\le(1.8\cdot0.083+0.091)/0.92<0.3$.
This closes by induction on the partial sums since $a-1,b-1$ start
in degree one, and $z=-ds e^P$. Also
$\|dQ_s b\|\le1.8(1.091)^2\,0.076/(0.924)^2<0.2$.
Now use $\gamma=b/(1-dQ_s b)$.

Put $m=0.23(p-1)^2$. As in Section 4 of the deep-water proof,
$\phi\ge(pd-1)^2/(4d)\ge m$ (minimize at $d=0.96,p=13$
after division by $(p-1)^2$). Since $k\rho^k/(1+\rho^k)$
decreases for $k\ge m$, subtraction of squares gives
$\Omega_0=\bar\Omega_0-(\delta_0-\delta_p)/(2pc)$.
Hence $\phi\le(p-1)^2/4+\delta_0,\ k_i\le p^2$ through $p$
and $|S_j|,|\bar S_j|\le0.6p$. Define

$$
 e_p=10p^2 e^{-0.60(p-1)^2},\qquad A_*=p/4,\qquad
 V_j^*=\max_{i\le j}2^{-i}|v_i|.
$$

Then $\delta_0, |S_j-\bar S_j|,|d_j-\bar d_j|\le e_p$
by the formulas above and affine interpolation. Equation (7) of the
deep-water proof gives

$$
 2^{-j}|H_j|\le
 2(1.8)^2p^2 V_j^*\sum_{i\ge0}e^{-(3.98-1.30)(\phi+i)}
 \le e_p V_j^* .
$$

Indeed the two coefficient extractions each cost at most
$1.8 e^{0.65 k_i}$ in weighted units, and $2.68\cdot0.23>0.60$.

In (6) of that proof the weighted row sum below level $p$ excluding
reflection is bounded by
$M=0.4(0.6p)^2/[0.96(p-1)]\le0.17p$.
Since $e_p<10^{-6}$, absorption at the current maximum yields
$V_j^*\le A_*^j$, also for the reference solution. The two rows
differ in weighted sum by at most

$$
 e_p\,\frac{0.4(1.2p)+M}{0.96(p-1)}<e_p .
$$

This uses the product difference for $S_jS_i$ and the reciprocal
difference for the denominator. Thus the maximum weighted solution
difference through $j<p$ is at most $3e_p A_*^j$. Indeed it starts
at zero, and at level $j$ the bound is
$e_p A_*^{j-1}(3M+1+A_*/[0.96(p-1)])\le3e_p A_*^j$.
Finally the last row has no divisor, so

$$
 2^{-p}|\Theta_s-\bar\Theta_s|
 \le e_p A_*^{p-1}\{0.4(0.6p)^2\,3+0.4(1.2p)+A_*\}
 \le 2p^2 e_p A_*^p .
$$

Multiplying by $(2R_0)^p$ costs at most $38^p$.
The resulting upper bound $20p^4(9.5p)^p e^{-0.60(p-1)^2}$
is below $0.1$ at 13 and $10^{-11}$ at 48. Its logarithmic
derivative $4/p+\log(9.5p)+1-1.2(p-1)$ is negative and decreasing
from 13. This preserves the strict negative reference sign in every
range of C2–C3. Undoing $(-d)^p$ and using Part A (6) proves the
stated signs. The separate proof at $h\ge11.5$ completes the half-line.

# Part D. Lower strip and obstruction

The proof continues in [depth.md](depth.md), using the [second implementation](independent.md). In C5 the decay constants become 3.964 and 2.664 for h ≥ 1.982. Ten direct boxes join the low-order cover at 1.99. The reference recursion for 13–47 and two multipliers for 48–240 and ≥240 join the all-order cover at 2. Beyond row 50 the second multiplier is linear, with positive residual slope after the full prefix fits. This supplies the missing strip and completes Theorem 2.

For the opposite sign use the signed residual in depth.md, including its absolute error charge. At p = 98,304 the reference row is below −1 at 1.985346 and the transfer error cannot reverse the sign. Continuity and Theorem 2 force an intervening zero. Hence the common ray infimum satisfies 1.985346 < H∗ ≤ 1.9854. The separate stationary zero calculation gives no identification of H∗.

# Part E. Amplitude quantifiers

See [amplitude.md](amplitude.md) for the centered Schur reduction, uniform disk for the fourth pair and the two-root argument. Theorem 2 supplies the nonzero coefficients for finite prefixes. The quantitative radius there uses Part C on [2,11.5] only. The fourth-pair closing amplitudes tend to zero as depth increases. No sequence closing at a single fixed depth is obtained.

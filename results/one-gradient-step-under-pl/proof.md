# Setting
L = 1 throughout (rescale f otherwise). For 0<mu<1, P(mu) is the class of f: R^d -> R with 1-Lipschitz gradient, inf f > -oo and
f - inf f <= |grad f|^2/(2mu). For a step gamma, x+ = x - gamma grad f(x), and
R_mu(gamma) = sup { (f(x+)-inf f)/(f(x)-inf f) : d>=1, f in P(mu), f(x)>inf f }.
S_mu(gamma) = max{(1-gamma mu)^2,(gamma-1)^2} is the exact factor for 1-smooth mu-strongly convex functions (Taylor-Hendrickx-Glineur 2018).
Cortild-Ketels (arXiv 2612.26582v1, "CK") Thm 3.1: R_mu(gamma)=S_mu(gamma) for gamma in (0,1] and [2-mu,2); for gamma in [1,2-mu],
R_mu(gamma) <= 1-gamma mu(3-gamma-mu), tightness "left open".

# Theorem 1 (dimension one). For d=1 and all gamma in (0,2) the exact factor is S_mu(gamma).
Lower bound: mu x^2/2 and x^2/2. Upper bound for gamma<=1: CK. Let 1<gamma<2, inf f=0, F=f(x)>0, g=f'(x)>0 (reflect if needed).
While f>0, PL forbids f'=0, so f' keeps its sign to the left of x and (sqrt f)' = f'/(2 sqrt f) >= sqrt(mu/2). Hence f vanishes at a
first point x0<x, with f'(x0)=0. Also 2 mu F <= g^2 <= 2F.

*Case x+ >= x0.* Then p=x-g lies in [x0,x]. CK at step 1 gives sqrt f(p) <= (1-mu) sqrt F. From p to x+ the distance is (gamma-1)g, so
sqrt f(x+) <= (1-mu) sqrt F - (gamma-1) g sqrt(mu/2) <= (1-mu-(gamma-1)mu) sqrt F = (1-gamma mu) sqrt F.

*Case x+ < x0.* Put l=x-x0. For A in [0,l] and m=x-A, smoothness gives F - gA - A^2/2 <= f(m) <= (l-A)^2/2. If l<g, A=0 gives F<=l^2/2<g^2/2<=F,
a contradiction. So l>=g, and A=(l-g)/2 gives F <= (l+g)^2/4 - g^2/2, i.e. l >= 2 sqrt(F+g^2/2) - g. Therefore
x0-x+ = gamma g - l <= (gamma+1)g - 2 sqrt(F+g^2/2). The right side has g-derivative gamma+1-g/sqrt(F+g^2/2) >= gamma > 0 (as g^2<=2F),
so it is at most its value (gamma-1)sqrt(2F) at g=sqrt(2F). Smoothness at x0 gives f(x+) <= (x0-x+)^2/2 <= (gamma-1)^2 F. QED

# Lemma 2 (local problem => PL functions)
Coordinates (u,w) in R^2. Call phi *admissible* if it is C^{1,1} (C^1 alone is not enough: see referee_report.md), phi(0)=0, and for some eps>0:
(a) |grad phi| >= 1+eps everywhere; (b) |D^2 phi| <= 1-eps a.e. (operator norm); (c) outside a bounded box phi = c u + rho(w), c>=1+eps, where
rho is C^{1,1}, affine with slope -q1<0 for w<=-W and with slope q2>0 for w>=W. Let y=-gamma grad phi(0).
**Then R_mu(gamma) >= (1+mu phi(y))^2 - O(mu^2) as mu->0, already for d=2.**

Proof. Let xi0=1/c, hat phi = phi - c u (so hat phi = rho(w) outside the box). For xi>0 define
Phi(xi,zeta) = c xi + mu (xi/xi0) hat phi(u,w),  u=(xi-xi0)/mu,  w = xi0 zeta/(mu xi).
For |w|>=W outside the box, Phi = (c+mu k_i/xi0) xi + q2 zeta (zeta>0, i=2) or ... - q1 zeta (zeta<0, i=1), k_i being the intercepts of rho. These are linear;
extend them to {xi<=0}, using the first for zeta>0 and the second for zeta<=0. On the half-line xi<0, zeta=0 both are negative (mu small). Put
**f = (mu/2) max(Phi,0)^2.** Then inf f=0 and f is C^1: the only possible discontinuity of Phi or grad Phi is on that half-line, near which f=0; at the origin f=O(|z|^2).

*PL.* Where Phi>0, |grad f|^2 = mu^2 Phi^2 |grad Phi|^2 = 2 mu f |grad Phi|^2, so PL is exactly |grad Phi|>=1 there. For xi>0,
d_zeta Phi = hat phi_w,  d_xi Phi = c + (xi/xi0) hat phi_u + (mu/xi0)(hat phi - w hat phi_w).
In the box xi/xi0 = 1+O(mu) and hat phi, w are bounded, so grad Phi = grad phi + O(mu), norm >= 1 for small mu. Outside, hat phi_u=0 and rho - w rho' is bounded
(constant for |w|>=W), so |grad Phi| >= d_xi Phi = c+O(mu) > 1; the same holds for the linear extensions.

*Smoothness.* D^2 f = mu grad Phi grad Phi^T + mu Phi D^2 Phi where Phi>0. The first term is O(mu) (grad Phi is bounded). In the box, differentiating the formulas above gives
Phi_zz = (xi0/(mu xi)) hat phi_ww, Phi_xz = hat phi_uw/mu + O(1), Phi_xx = hat phi_uu/mu + O(1), and Phi=1+O(mu); hence mu Phi D^2 Phi = D^2 phi + O(mu).
Outside, Phi is 1-homogeneous, with D^2 Phi = rho''(w) (xi0/(mu xi)) t t^T, t=(-mu w/xi0,1), zero for |w|>=W. As Phi/xi = c+O(mu) for |w|<=W and c xi0=1,
|mu Phi D^2 Phi| = |rho''|(1+O(mu)). So |D^2 f| <= 1-eps+O(mu) <= 1 a.e.; grad f is continuous and locally Lipschitz off the origin, hence 1-Lipschitz.

*The step.* Let x=(xi0,0), i.e. u=w=0. Phi(x)=1, and since hat phi(0)=0, grad Phi(x) = grad phi(0) =: G exactly. So grad f(x)=mu G and x+ = x - gamma mu G,
which has u = y_u and w = y_w(1+O(mu)). Thus Phi(x+) = 1 + mu c y_u + mu hat phi(y) + O(mu^2) = 1+mu phi(y)+O(mu^2), and f(x+)/f(x)=max(Phi(x+),0)^2. QED

Write V(gamma) for the supremum of gamma+phi(y) over admissible phi. Then R_mu(gamma) >= 1 - 2(gamma-v)mu - o(mu) for each v<V(gamma), while S_mu(gamma) = 1-2gamma mu+O(mu^2)
for fixed gamma in (1,2). **So V(gamma)>0 implies R_mu(gamma) > S_mu(gamma) for all small mu.**

Two scalings. (i) For s>=1, s phi(z/s) is admissible and gives V(s gamma) >= s V(gamma). (ii) If (a),(c) only hold as |grad phi|>=lam, c>=lam, then for lam'<lam,
phi(lam' z)/lam'^2 is admissible: gradient grad phi/lam', same Hessian bound, new y equal to y/lam', new value phi(y)/lam'^2. Letting lam'->lam, V(gamma) >= gamma + phi(y)/lam^2.

# Theorem 3. V(gamma)>0 for every gamma in (1,2). Hence for every such gamma there is mu0(gamma)>0 with R_mu(gamma) > S_mu(gamma) for all mu<mu0(gamma), in every dimension d>=2.
(For d>2 use f(z1,z2).) Let beta=(gamma-1)/8, m=1-(gamma-1)/50, Rb=sqrt(1+beta^2), a=1+beta^2/2, e=beta^2/2. In orthonormal coordinates (s,t) let
n=(-beta,1)/Rb, d=(1,beta)/Rb, v=beta(-beta,1)=beta Rb n. Let H be the C^{1,1} function with H=0 for r<=0, H''=m for 0<r<beta Rb/m, H'=beta Rb afterwards. So H(r) >= beta Rb r - beta^2 Rb^2/(2m) for all r.
Let r0=6e/m, B(z)=s(1-|z|^2)^3 for |z|<1, 0 otherwise, and
phi(z) = a s + H(n.z - r0) - e r0 B(z/r0).
*Value and gradient at 0*: the ball |z|<r0 does not meet {n.z>r0}, so phi(0)=0 and grad phi(0)=(a-e,0)=(1,0); y=(-gamma,0).
*Gradient.* In the ball d_s B = (1-q)^3-6 s^2(1-q)^2 <= 1 (q=|z|^2), so d_s phi >= a-e = 1. Outside, grad phi = (a,0)+h n with 0<=h<=beta Rb, whose d-component is a/Rb = (1+beta^2/2)/sqrt(1+beta^2) >= 1.
*Hessian.* Outside the ball it is H'' n n^T, norm <= m. In the ball it is -(e/r0) D^2B, and |D^2 B|<=6: with r=sqrt q,
D^2B = -6(1-q)^2 (e1 z^T+z e1^T + s I) + 24(1-q) s z z^T; for s>=0 (s<0 is symmetric) the first part has eigenvalues -6(1-q)^2(2s +- r), so all eigenvalues of D^2B lie between -18 r(1-q)^2 >= -5.16
and 6r(1-q)^2+24 r^3(1-q) = 6r(1-q)(1+3q) <= 5.33. So the norm is <= 6e/r0 = m < 1.
*Exterior form.* In coordinates (u,w)=(d.z,n.z): c=a/Rb, and slopes a(e1.n) = -a beta/Rb < 0 and -a beta/Rb+beta Rb = beta^3/(2Rb) > 0.
*Gain.* At y, -e r0 B(y/r0) >= 0 since y has s<0, and n.y=gamma beta/Rb. So
gamma+phi(y) >= gamma - a gamma + beta Rb(gamma beta/Rb - r0) - beta^2Rb^2/(2m) = beta^2 [ (gamma - Rb^2/m)/2 - 3 beta Rb/m ].
With t=gamma-1 in (0,1): Rb^2/m <= (1+t^2/64)(1+t/49) <= 1+0.037t and Rb/m <= 1.03, so the bracket is >= 0.481t-0.387t > 0. The slack eps comes from scaling (ii) with lam'<1 close to 1. QED

# Theorem 4 (certified size). V(1.5) >= 0.0871, V(1.7) >= 0.1914, V(1.9) >= 0.3243.
Hence R_mu(gamma) >= 1-kappa mu-o(mu) with kappa = 2.826, 3.018, 3.152, against 3, 3.4, 3.8 for S_mu; CK's upper bound corresponds to 2.25, 2.21, 2.09.
Proof (computer-assisted, exact rationals). `cert_*.json` give biquadratic B-spline phi with form (c) outside a box. On each grid cell the entries of D^2 phi and grad phi are polynomials of degree <=2 in each variable,
so they lie in the convex hull of their 3x3 Bernstein control points. `verify.py` checks |D^2 phi|<1 at every control matrix and, for one fixed unit direction per cell, d.grad phi >= lam at every control vector; then it evaluates
gamma+phi(y)/lam^2. Convexity of the norm and Lemma 2 with scaling (ii) finish the proof.

# Corollary 5 (best constant step). inf over all gamma>0 of R_mu(gamma) >= 1-3.373 mu - o(mu); for strongly convex functions the best constant step gives ((1-mu)/(1+mu))^2 = 1-4mu+O(mu^2).
CK at gamma=(3-mu)/2 gives <= 1-2.25mu+O(mu^2).
Proof. gamma>=2: f=|x|^2/2 has ratio >=1. gamma<=1.25: S_mu >= (1-gamma mu)^2 >= 1-2.5mu. Otherwise let gamma_k in {1.25,1.5,1.7,1.9} be the largest certified value <=gamma (V(1.25)>=0.0031 is also in the files) and use s phi_k(./s),
s=gamma/gamma_k<2. The error terms in Lemma 2 depend only on bounds for phi, its derivatives and box, so they are uniform over these finitely many phi_k and s in [1,2]. The coefficient is
2(gamma-V(gamma)) <= 2 gamma(1-V(gamma_k)/gamma_k), at most 2.993, 3.203, 3.373, 3.318 on the four intervals. QED

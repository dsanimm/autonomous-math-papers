# Proof

## 1. Setting

A is symmetric positive definite, lam = ||A||_2, kappa = kappa_2(A), u is the unit roundoff. ||.|| is the 2-norm. Hestenes–Stiefel CG, r_0 = p_0 given, for k = 0, 1, ...:

    q_k = fl(A p_k),  d_k = fl(p_k' q_k),  a_k = fl(rho_k/d_k),
    r_{k+1} = fl(r_k - a_k q_k),  rho_{k+1} = fl(r_{k+1}' r_{k+1}),
    beta_k = fl(rho_{k+1}/rho_k),  p_{k+1} = fl(r_{k+1} + beta_k p_k),      rho_0 = fl(r_0' r_0).

The recurrence for x_k is irrelevant: x_k never enters. All symbols denote computed (stored) quantities. Overflow and underflow are assumed absent. If r_0 = 0 stop at once (k = 0); stop if r_{k+1} = 0. Let omega >= u be any number with

* ||fl(Ap) - Ap|| <= omega ||A|| ||p||,
* |fl(x'y) - x'y| <= omega ||x|| ||y||.

With gamma_m = mu/(1-mu), at most s nonzeros per row and dot products summed in any order, omega = max(sqrt(s) gamma_s, gamma_n) works, because || |A| ||_2 <= max_i ||A(i,:)||_1 <= sqrt(s) ||A||_2. With pairwise summation gamma_n becomes gamma_{ceil(log2 n)+1}.

**Theorem.** Let J >= 1 be an integer and 15000 omega kappa J <= 1. Then every computed d_k is positive until, after at most 8.1 kappa J steps, some r_k satisfies
||r_k||_{A^-1} <= 2^{-J} ||r_0||_{A^-1}. Consequently ||r_k||_2 <= 2^{-J} sqrt(kappa) ||r_0||_2.

*Corollary.* For 0 < tau < 1 put J = ceil(log2(sqrt(kappa)/tau)). If 15000 omega kappa J <= 1, some k <= 8.1 kappa J has ||r_k|| <= tau ||r_0||.

**Normalisation.** Replace A, q, d, a by A/lam, q/lam, d/lam, a lam. All error relations below are homogeneous, r, p, rho, beta do not change, and ||r||_{A^-1} is multiplied by a constant. So assume **||A|| = 1**, hence ||v||^2 <= kappa v'Av, ||Av||^2 <= v'Av, and v'A^{-1}v <= kappa ||v||^2, ||A^{-1}v||^2 <= kappa v'A^{-1}v.

## 2. Notation

Index k is dropped, a superscript + means k+1, a subscript - means k-1. xi = omega kappa, so xi <= 1/15000, omega <= xi.

    R = ||r||^2,  P = ||p||^2,  D = p'Ap,  t = aR,  chi = aP/R,  X_k = sum_{j<k} chi_j,
    r'p = R(1+E),   e = (r+)'p / R,   sigma+ = p'A p+ / R   (sigma_0 := 0),
    z = A^{-1} r,  nu^2 = r'z,  y = p/R,  Y = ||y||^2 = P/R^2,  m = z'y - nu^2 Y,  G = 2E/(1+2E).

Note a p = t y and chi = tY. In exact arithmetic E = e = sigma = m = 0; m = 0 is a local form of a Hestenes–Stiefel identity that implies ||z|| decreases.

Rounding relations (theta's and delta's are at most omega in modulus):

    q = Ap + f, ||f|| <= omega ||p||;   d = p'q + s, |s| <= omega ||p|| ||q||;   rho = R(1+theta);
    a = (rho/d)(1+delta);   r+ = r - aq + g, ||g|| <= omega(||r+|| + a||q||);
    beta = (rho+/rho)(1+delta');   p+ = r+ + beta p + w, ||w|| <= omega(||p+|| + beta||p||).

(For g: fl(c-c') = (c-c')/(1+eps) with |eps| <= u, componentwise; same for w.)
Put varpi = beta R/R+ - 1; then |varpi| <= 3.1 omega.

**Induction hypothesis H(k):** D <= 2R, |E| <= 1/60, |sigma| <= 1/4, |m| <= kappa/5, |E| <= 15.1 omega X_k, |sigma| <= 154 omega X_k. H(0) holds: p_0 = r_0 gives D <= R, E = sigma = 0, m = nu^2/R - nu^2/R = 0.

## 3. One-step size bounds (use D <= 2R)

* ||p|| <= sqrt(kappa D), ||q|| <= 1.001 sqrt(D). p'q = D + p'f with |p'f| <= omega P <= xi D, and |s| <= 1.01 xi D. So d >= (1-2.01 xi) D > 0 and **a = (R/D)(1+alpha), |alpha| <= 4.1 xi**. In particular a >= 0.49 and 1/a <= 2.05, 1/sqrt(a) <= 1.43.
* chi = aP/R = (1+alpha)P/D, so 0.995 <= chi <= 1.005 kappa, sqrt(chi) <= 1.003 chi, and P/D <= 1.005 chi.
* a||q|| <= 1.02 sqrt(t); sqrt(R) = sqrt(t/a) <= 1.43 sqrt(t); hence **||r+|| <= 2.5 sqrt(t)**, ||g|| <= 3.6 omega sqrt(t).
* a||p|| = sqrt(t chi). With **h := g - a f**, r+ = r - aAp + h and **||h|| <= 4.7 omega sqrt(t chi)**.
* beta ||p||/sqrt(R+) <= 1.01 sqrt(R+ P)/R <= 1.01*2.5 sqrt(tP)/R = 2.53 sqrt(chi). Therefore **||w|| <= 2.1 omega(||r+|| + beta||p||) <= 7.5 omega sqrt(chi) sqrt(R+)** and ||p+|| <= 3.6 sqrt(chi) sqrt(R+).

## 4. The defects E and e

r+'p = r'p - a p'q + g'p. Here a p'q = R(1+theta)(1+delta) p'q/(p'q+s) = R(1+varsigma), |varsigma| <= 2.01 omega + 1.04 omega sqrt(chi) <= 3.1 omega sqrt(chi), and |g'p|/R <= 3.6 omega sqrt(tP)/R = 3.6 omega sqrt(chi). So

    |e - E| <= 6.7 omega sqrt(chi).                                              (4.1)

r+'p+ = R+ + beta r+'p + r+'w gives E+ = (1+varpi)e + eps, |eps| <= 7.5 omega sqrt(chi). (4.2)
Hence |E+ - E| <= (6.7 + 7.5 + 3.1/50) omega sqrt(chi) <= **15 omega sqrt(chi)** <= 15.1 omega chi, and |E+| <= 15.1 omega X_{k+1}.

## 5. The conjugacy defect sigma and D+ <= 2R+

From a q = r - r+ + g and p+ = r+ + beta p + w,

    a q'p+ = r'r+ - R+ + g'r+ + beta a p'q + a q'w,   beta a p'q = R+(1+varpi)(1+varsigma).

For k >= 1 insert r = p - beta_- p_- - w_- in r'r+:

    r'r+ = R e - beta_- p_-'r+ - w_-'r+,
    p_-'r+ = R_- e_- - a R_- sigma - a p_-'f + p_-'g,   beta_- R_- = R(1+varpi_-).

By (4.1),(4.2), e - (1+varpi_-)e_- = (e-E) + eps_-. Divide by aR and use sigma+ = q'p+/R - f'p+/R:

    sigma+ = (1+varpi_-) sigma + [T1..T8],

| term | bound / omega |
|---|---|
| [(e-E)+eps_-]/a | 13.8 sqrt(chi) + 15.4 sqrt(chi_-) |
| beta_- p_-'f/R | 3.7 sqrt(chi chi_-) <= 1.85(chi+chi_-) |
| beta_- p_-'g/(aR) | 13.1 sqrt(chi_-) |
| w_-'r+/(aR) | 27 sqrt(chi_-) |
| R+[(1+varpi)(1+varsigma)-1]/(aR) | 6.25*6.3 sqrt(chi) <= 40 sqrt(chi) |
| g'r+/(aR) | 9 |
| q'w/R | 19.1 sqrt(chi) |
| f'p+/R | 9 chi |

using ||p_-|| = sqrt(chi_- R_-/a_-), sqrt(R) <= 2.5 sqrt(a_- R_-), ||p|| = sqrt(chi R/a), R+ <= 6.25 t. With |sigma| <= 1/4 and sqrt(chi) <= 1.003 chi the sum gives

    |sigma+| <= |sigma| + omega(96 chi + 58 chi_-),  so  |sigma+| <= 154 omega X_{k+1}.

For k = 0, r = p, r'r+ = Re, the terms with subscript - are absent, and the bound still holds.

Let v = r+ + w = p+ - beta p. Then v'Av = D+ - 2 beta p'Ap+ + beta^2 D, so D+ <= ||v||^2 + 2 beta R |sigma+| <= R+[(1+7.6 xi)^2 + 2.01|sigma+|] <= 2R+ whenever |sigma+| <= 1/4.

## 6. Energy

nu+^2 = ||r - aAp||^2_{A^-1} + 2 z+'h - ||h||^2_{A^-1} = nu^2 - t(1+2E-alpha) + 2 z+'h - ||h||^2_{A^-1}.   (6.1)

* 2 z+'h <= nu+^2 + ||h||^2_{A^-1}, so t(1+2E-alpha) <= nu^2 and **t <= 1.05 nu^2**.
* |z+'h| <= nu+ sqrt(kappa)||h|| <= 4.72 xi nu+ sqrt(t) <= 2.36 xi (nu+^2 + t), so **nu+ <= 1.003 nu**.

**Windows.** For i = 0,...,J-1 window i consists of the steps k from the first k with nu_k^2 <= V := 4^{-i} nu_0^2 up to the last k before the first index with nu^2 <= V/4 (possibly empty). In the window V/4 < nu_k^2. Fix a step k of window i, suppose H(j) for j <= k, and let sums run over the steps j <= k of the window: Xi = sum chi_j, T = sum t_j, V' = max of nu_j^2 over the window indices up to k+1.
Assume first Xi <= 9.1 kappa. Summing (6.1) and Cauchy–Schwarz,

    nu_{l+1}^2 + 0.96 T_l <= V + 9.4 omega sqrt(kappa V' T_l Xi) <= V + 0.001(V' + T_l)   for each l <= k,

so V' <= 1.05 V and T <= 1.3 V.

## 7. Sum of chi over a window is at most 8 kappa

z+ = z - ty + A^{-1}h, so ||z+||^2 <= ||z||^2 - 2t z'y + t^2 Y + 2||z+|| kappa ||h||. As z'y = m + nu^2 Y and t <= 1.05 nu^2,

    ||z+||^2 <= ||z||^2 - 0.85 nu^2 chi + 2t|m| + 2 kappa ||z+|| ||h||.          (7.1)

Sum over the window steps up to k, with ||z_first||^2 <= kappa V, ||z+|| <= sqrt(kappa V'), sum ||h|| <= 4.7 omega sqrt(T Xi), |m| <= kappa/5:

    0.85 (V/4) Xi <= kappa V + 2(1.3V)(kappa/5) + 11 xi V sqrt(kappa Xi),

i.e. 0.2125 Xi <= 1.52 kappa + 5.5 xi(kappa+Xi), so **Xi <= 7.2 kappa <= 8 kappa**.
The assumption Xi <= 9.1 kappa is justified by induction on k: previous steps of the window give at most 8 kappa and chi_k <= 1.005 kappa. Hence X_{k+1} <= 9.1 kappa J throughout, and X <= 8 kappa J when the last window ends.

Also, from nu^2 Y = z'y - m <= sqrt(kappa) nu sqrt(Y) + |m| we get nu sqrt(Y) <= sqrt(kappa) + sqrt|m|, hence

    nu^2 Y <= 2 kappa + 2|m| always,  and  nu sqrt(Y) <= 1.45 sqrt(kappa), nu^2 Y <= 2.1 kappa  if |m| <= kappa/5.   (7.2)

## 8. The defect m

y+ = r+/R+ + y + j with j = w/R+ + varpi y, ||j|| <= 7.5 omega sqrt(chi)/sqrt(R+) + 3.1 omega sqrt(Y). Since r+'y = e,

    Y+ - Y = (1+2e)/R+ + dY,   dY = 2y'j + 2r+'j/R+ + ||j||^2,
    z+'y+  = nu+^2/R+ + z+'y + z+'j,     z+'y = z'y - tY + y'A^{-1}h,
    nu^2 - nu+^2 = t(1+2E) + dD,         dD = -alpha t - 2z+'h + ||h||^2_{A^-1},

so  m+ = m + 2E chi - 2e nu+^2/R+ + Y dD + y'A^{-1}h + z+'j - nu+^2 dY.   (8.1)

With nu+^2 <= kappa R+, (7.2) and nu+ <= 1.003 nu:

* Y|dD| <= 4.1 xi chi + 9.4 omega sqrt(kappa) nu+ sqrt(Y) chi + 22.3 xi^2 chi <= 18 xi chi;
* |y'A^{-1}h| <= kappa sqrt(Y) 4.7 omega sqrt(t chi) = 4.7 xi chi;   |z+'j| <= sqrt(kappa) nu+ ||j|| <= 12.2 xi chi;
* nu+^2|dY| <= (21.9 sqrt(chi) + 13.3 + 15 sqrt(chi) + 9.1) xi + 0.2 xi chi <= 60 xi chi.

The first-order terms telescope. From the two displayed differences,
2E chi = G[(nu^2-nu+^2)Y - Y dD] and 2e nu+^2/R+ = G(e)[nu+^2(Y+-Y) - nu+^2 dY], G(e) = 2e/(1+2e). Hence

    2E chi - 2e nu+^2/R+ = G[nu^2 Y - nu+^2 Y+] + (G-G(e)) nu+^2(Y+-Y) - G Y dD + G(e) nu+^2 dY.

|G|, |G(e)| <= 0.036 (as |E| <= 1/60), |G-G(e)| <= 14.4 omega sqrt(chi) by (4.1), nu+^2|Y+-Y| <= 1.035 kappa + 60 xi chi. So the last three terms are at most (15.1 + 2.8) xi chi. Altogether

    | (m+ + G nu+^2 Y+) - (m + G nu^2 Y) | <= 130 xi chi.                         (8.2)

Let N_k = m_k + G_k nu_k^2 Y_k, N_0 = 0. |G+ - G| <= 32.3 omega chi by Section 4. Using nu_{j+1}^2 Y_{j+1} <= 2.1 kappa for j < k and <= 2 kappa + 2|m+| for j = k,

    |N+| <= 198 xi X_{k+1} + 65 xi |m+|,   |m+| <= |N+| + |G+|(2 kappa + 2|m+|),   |G+| <= 31.3 omega X_{k+1}.

With X_{k+1} <= 9.1 kappa J and xi J <= 1/15000: |m+| (1 - 0.0044 - 0.038) <= 2372 xi J kappa <= 0.159 kappa, so |m+| <= 0.17 kappa <= kappa/5.

(G+ needs |E+| <= 1/60, shown next independently of m+.)

## 9. Closing the induction

At step k, H(k) gives d > 0 and X_{k+1} <= 9.1 kappa J (Sections 3, 6, 7). Then omega X_{k+1} <= 9.1/15000, so |E+| <= 0.0092 <= 1/60, |sigma+| <= 0.094 <= 1/4, D+ <= 2R+, and |m+| <= kappa/5: H(k+1) holds, unless r+ = 0, in which case the run ends with nu+ = 0 (Sections 6 and 7 use only r+, not p+, so their bounds include this last step). Since each chi_j >= 0.995 and X <= 8 kappa J until all J windows are left, at most 8 kappa J/0.995 <= 8.1 kappa J steps are made before nu^2 <= 4^{-J} nu_0^2. Finally ||r_k|| <= ||r_k||_{A^-1} and ||r_0||_{A^-1} <= sqrt(kappa)||r_0|| in the normalisation ||A|| = 1. QED

## 10. Breakdown examples

Let A = (y+x)I - x E with E the all-ones matrix, b = r_0 = (1,...,1)'. The eigenvalues are y-(n-1)x (eigenvector b) and y+x (multiplicity n-1), so A is SPD iff y > (n-1)x, and kappa = (y+x)/(y-(n-1)x). For the binary64 pairs (x,y) in breakdowns.json (n = 16, 32, 64, 128, 256), left-to-right IEEE evaluation without fused operations gives d_0 = fl(b' fl(Ab)) < 0 although b'Ab = n(y-(n-1)x) > 0. This is checked in exact rational arithmetic and in hardware by verify.py. The values of kappa u are 0.457, 0.224, 0.111, 0.053, 0.027; kappa n u lies between 6.7 and 7.4. So a sufficient condition of the form gamma_n kappa <= C needs C < 7.4. In the units of the theorem (dense products, omega = sqrt(n) gamma_n) these runs have omega kappa between 29 and 112. They are five certificates, not a proof for all n. For n = 2 and every precision, a zero first denominator with kappa u < 81/8 is due to Sinha (arXiv:2609.08066, Proposition 5); hence the linear power of kappa in the theorem cannot be lowered. Whether the factor J is needed is open.

# Error rate of x*(1/y) with the reciprocal rounded first: limit and second-order term

Notation. p >= 2, N = 2^(p-1), e(t) = exp(2 pi i t), ||t|| = distance from t to the nearest integer, ln = natural log. RN is rounding to nearest; the tie rule is arbitrary. No overflow or underflow. Scaling by powers of 2 and taking absolute values turns ties into ties, where the choice made may depend on the sign or exponent. All bounds below hold for every choice at every tie, even one that varies from pair to pair, so we may take x = X/N, y = Y/N with integers X, Y in [N, 2N). Let M be the number of the N^2 pairs (X,Y) with RN(x RN(1/y)) != RN(x/y), and P_p = M/N^2.

**Theorem.** As p -> infinity,

  P_p = 13/48 + c_p 2^(-p/2) + O(p^2 2^(-p)),  |c_p| <= 0.53,

  c_p = -(2 sqrt2/pi^2) sum_{k odd >= 1} k^(-2) sum*_{k/2 < v <= 2k} (1/2 + k/(2v)) (2k/v)^(1/4) (2v)^(-1/2) cos(2 pi (2^p sqrt(2kv) + 1/8)),

where k, v are integers and sum* gives the term v = 2k weight 1/2. In particular P_p -> 13/48.

The proof reduces the two-variable problem exactly to a one-variable sum (Steps 1-5, explicit constants), then evaluates that sum (Steps 6-9).

## Step 1. Exact reduction to counting crossed half-integers

T = 2N^2, K = nearest integer to T/Y, d = K - T/Y (d depends on Y).

* 1/y = (T/Y)/(2N) lies in (1/2, 1], where p-bit numbers have spacing 1/(2N). So RN(1/y) = K/(2N). T/Y is never a half-integer: 4N^2 = mY with m odd would force Y to be a multiple of 4N^2. So |d| < 1/2.
* T/Y >= 2N^2/(2N-1) > N + 1/2, so N+1 <= K <= 2N.
* **At most two Y share a value of K**: T/Y - T/(Y+1) = 2N^2/(Y(Y+1)) > 1/2 for Y+1 <= 2N-1, while all T/Y with the same K lie in an open interval of length 1.

Case I (X >= Y): q = NX/Y, q' = XK/(2N), c = X/(2N). Case II (X < Y): q = 2NX/Y, q' = XK/N, c = X/N.
In both cases q is x/y in units of the spacing of p-bit numbers near x/y, q' is x RN(1/y) in the same units, and q' = q + c d. Also 0 < c < 2, so |q' - q| < 1.

*The integer grid is the right one for q' unless X = Y.* Case I, X >= Y+1: q >= N + N/Y > N + 1/2, and |cd| < 1/2, so q' > N; and q <= 2N-1, so q' < 2N. Case II: q' = XK/N >= K > N; q <= 2N - 2N/Y < 2N-1, so q' < 2N. (The value 2N, if reached by rounding, is a p-bit number on both grids.) So for X != Y the two results differ exactly when RN(q) != RN(q'), RN now being rounding to integers. The N pairs X = Y change M by at most N.

*q is never a half-integer.* Case I: 2NX = mY, m odd, forces 2N | Y. Case II: 4NX = mY forces 4N | Y. Both are impossible as Y < 2N.

A closed interval of length < 1 contains at most one half-integer, so RN(q') - RN(q) is 0 or sgn(d), and the indicator of a wrong result is sgn(d)(RN(q') - RN(q)).

Let ((u)) = u - floor(u) - 1/2 for non-integer u, ((u)) = 0 for integer u, and psi(t) = ((t + 1/2)). Then psi(t) = t - RN(t) off half-integers and psi = 0 at half-integers. So RN(q') = q' - psi(q') + eps, |eps| <= 1/2, eps = 0 unless q' is a half-integer ("tie"). Summing,

 M = M0 - S' + S + E0,  M0 = sum c|d|, S' = sum sgn(d) psi(q'), S = sum sgn(d) psi(q),  |E0| <= N + (number of ties)/2.  (1)

## Step 2. Ties

If K = 2N, q' is an integer. Otherwise let 2^j be the exact power of 2 dividing K; 0 <= j <= p-2 since N < K < 2N. Case I tie: XK = N mod 2N, which forces 2^(p-1-j) | X: at most 2^j values of X in [N,2N). Case II tie: XK = N/2 mod N, which forces 2^(p-2-j) | X: at most 2^(j+1) values. There are 2^(p-2-j) integers in (N,2N) exactly divisible by 2^j, each used by at most two Y. So

 number of ties <= sum_{j=0}^{p-2} 2 * 2^(p-2-j) * 3 * 2^j = 3(p-1)N.  (2)

## Step 3. Two standard tools

(a) For even B and integer m, ((m/B)) = (i/(2B)) sum_{k=1}^{B-1} cot(pi k/B) e(km/B) (finite Fourier expansion). With k' = min(k, B-k), |cot(pi k/B)| <= B/(pi k'), so the k-th coefficient is at most 1/(2 pi k'). Replacing m by m + B/2 multiplies coefficients by +-1, so psi(m/B) obeys the same bounds.

(b) |sum over J consecutive integers j of e(j a)| <= min(J, 1/(2||a||)).

(c) Let B = 2^r, r >= 1, J > 0, g = gcd(k,B). As m runs over residues mod B, km/B mod 1 runs over multiples of g/B, each g times. So
 U_k(B,J) := sum_{m mod B} min(J, 1/(2||km/B||)) <= g [J + 2 sum_{1<=s<=B/(2g)} B/(2gs)] <= gJ + B(1 + ln B).
Writing k = 2^a j, j odd: sum_{k=1}^{B/2} gcd(k,B)/k <= r(1 + ln B) and sum_{k=1}^{B} gcd(k,B)/k <= (r+1)(1 + ln B).

Put L = 1 + ln(2N) = 1 + p ln 2.

## Step 4. S' is small

Case I: q' = XK/B with B = 2N, X running over an interval of at most N integers. By (a), (b), then summing over Y (the K are distinct residues mod 2N, each used at most twice, as N < K <= 2N) and by (c),

 sum_Y |sum_X psi(q')| <= sum_{k=1}^{2N-1} (1/(2 pi k')) * 2 U_k(2N,N) <= (2/pi) sum_{k=1}^{N} U_k(2N,N)/k <= (2/pi)(NpL + 2NL^2).

Case II is the same with B = N (K in (N,2N] are distinct residues mod N): <= (2/pi)(N(p-1)L + NL^2). So

 |S'| <= (2/pi) N [(2p-1)L + 3L^2].  (3)

## Step 5. S is small (reciprocity turns a varying denominator into a power of 2)

**Lemma.** Let A in {N, 2N}, Y in [N,2N), n >= 0, J = RN(nA/Y), h = nA/Y - J. Then
 sum_{X=1}^n psi(XA/Y) = h/2 + h^2 Y/(2A) - sum_{j=1}^J (( (2j-1)Y/(2A) )).

Proof. No XA/Y is a half-integer (Step 1). RN(XA/Y) is the number of j >= 1 with j - 1/2 <= XA/Y, that is, with X >= u_j := (2j-1)Y/(2A); only j <= J can occur for X <= n, and for those u_j <= n. u_j is not an integer, since 2A is a power of 2 larger than Y. So the number of X <= n with X >= u_j is n - floor(u_j) = n + 1/2 - u_j + ((u_j)). Since sum_{j<=J}(2j-1) = J^2,
 sum_X RN(XA/Y) = J(n+1/2) - J^2 Y/(2A) + sum_j ((u_j)).
Insert J = nA/Y - h: the first two terms equal n(n+1)A/(2Y) - h/2 - h^2 Y/(2A). Subtract from sum_X XA/Y = n(n+1)A/(2Y). QED

Here |h| <= 1/2 and Y/A < 2, so |h/2 + h^2 Y/(2A)| <= 1/2. With B = 2A the k-th Fourier term of the last sum contains sum_j e(2jkY/B), 2kY/B = kY/A. So the last sum is at most sum_{k=1}^{2A-1} (1/(2 pi k')) min(J, 1/(2||kY/A||)). Every n used below has J <= 2N, and the N consecutive Y are distinct residues mod A. By (c),

 sum_Y |sum_{X<=n(Y)} psi(XA/Y)| <= N/2 + (1/pi) sum_{k=1}^{A} (1/k)(gcd(k,A) 2N + A L) <= N/2 + (1/pi)(2N(log2(A)+1)L + A L^2).

Case I (A = N) is the difference of n = 2N-1 and n = Y-1 (J <= 2N-1 in both); Case II (A = 2N) is the difference of n = Y-1 and n = N-1 (J <= 2N-1). For fixed Y, sgn(d) is constant, so

 |S| <= 2N + (2/pi) N [(4p+2)L + 3L^2].  (4)

By (1)-(4), **for every p >= 2 and every tie rule,**

 |M - M0| <= N { 3p/2 + 3/2 + (2/pi)[(6p+1)L + 6L^2] },  L = 1 + p ln 2.  (5)

## Step 6. M0 is a one-variable sum

For fixed Y, sum_X c = (1/(2N)) [ sum_{X=Y}^{2N-1} X + 2 sum_{X=N}^{Y-1} X ] = (1/(2N)) [ N^2 + Y(Y-1)/2 ] = N w(Y/N) - Y/(4N), with w(s) = 1/2 + s^2/4.
Also |d| = ||T/Y||. So M0 = N Sigma - rho with 0 <= rho <= N/4 and Sigma = sum_{Y=N}^{2N-1} w(Y/N) ||2N^2/Y||.  (6)

||2N^2/Y|| vanishes at Y = N and Y = 2N, so we may sum over N <= Y <= 2N with both endpoints halved (written sum'). Use ||t|| = 1/4 - (2/pi^2) sum_{k odd} cos(2 pi k t)/k^2 (absolutely convergent). The trapezoid sum of the quadratic w is sum' w(Y/N) = 13N/12 + 1/(24N), because the integral of w over [1,2] is 1/2 + 7/12 = 13/12. So

 Sigma = 13N/48 + 1/(96N) - (2/pi^2) sum_{k odd} k^(-2) Re G_k,  G_k = sum'_{N<=Y<=2N} w(Y/N) e(2kN^2/Y).  (7)

## Step 7. Claim: for odd k, G_k = sqrt(N) H_k + O(1 + k/N), constant absolute, where

 H_k = sum*_{k/2<v<=2k} w(s_v) s_v^(1/2) (2v)^(-1/2) e(2N sqrt(2kv) + 1/8),  s_v = sqrt(2k/v).

Poisson summation for a C^1 function on [N,2N] gives G_k = lim_{V->inf} sum_{|v|<=V} I_v, I_v = int_N^{2N} w(t/N) e(phi(t)) dt, phi(t) = 2kN^2/t + vt.
phi'(t) = v - 2kN^2/t^2 increases from phi'(N) = v - 2k to phi'(2N) = v - k/2. As k is odd, v - k/2 is never 0. phi(N) and phi(2N) are integers. Define the boundary terms

 R_v = w(2)/(2 pi i (v - k/2)),  Q_v = -w(1)/(2 pi i (v - 2k)) (v != 2k),  Q_{2k} = 0.

**7a. v > 2k or v < k/2.** phi' has no zero. Integrate by parts once: I_v = R_v + Q_v - (1/(2 pi i)) int (w/phi')' e(phi) dt. Integrate by parts again. With t = Ns and D(s) = v - 2k/s^2, the remainder is at most
 (1/(4 pi^2 N)) { |F(1)| + |F(2)| + int_1^2 |F'| ds },  F = (w/D)'/D = w'/D^2 - wD'/D^3.
On [1,2]: |w| <= 3/2, 0 <= w' <= 1, w'' = 1/2, 0 < D' = 4k/s^3 <= 4k, |D''| = 3D'/s <= 3D'. D is monotone without zero, |D| >= δ := v - 2k (if v > 2k) or k/2 - v (if v < k/2). F' = w''/D^2 - 3w'D'/D^3 - wD''/D^3 + 3wD'^2/D^4. Using int D'/|D|^3 ds <= 1/(2δ^2) and int D'/D^4 ds <= 1/(3δ^3), the bracket is O(1/δ^2 + k/δ^3). δ runs over 1,2,3,... and over 1/2,3/2,..., so these remainders add up to O(k/N).

**7b. k/2 < v < 2k.** t_v = N s_v is the zero of phi', 1 < s_v < 2. Exactly, phi(t) - phi(t_v) = v(t - t_v)^2/t, since 2kN^2 = v t_v^2; and phi(t_v) = 2v t_v = 2N sqrt(2kv). Substitute z = (s - s_v)/sqrt(s), s = t/N; dz/ds = (s + s_v)/(2 s^(3/2)) > 0. With λ = vN, z0 = 1 - s_v < 0, z1 = (2 - s_v)/sqrt2 > 0,

 I_v = N e(phi(t_v)) int_{z0}^{z1} h(z) e(λ z^2) dz,  h(z) = w(s) 2 s^(3/2)/(s + s_v),  h(0) = w(s_v) sqrt(s_v).

h is a smooth function of (s, s_v) on the compact square [1,2]^2, and ds/dz is smooth there, so |h'|, |h''| <= C absolutely. Write h(z) = h(0) + z q(z), with q(z) = int_0^1 h'(az) da, |q'| <= C/2. Then:
 * int z q e(λz^2) dz = [q e(λz^2)/(4 pi i λ)] - (1/(4 pi i λ)) int q' e(λz^2) dz, and the last term is O(1/λ).
 * int_{-inf}^{inf} e(λz^2) dz = e(1/8)/sqrt(2λ), and for a > 0, int_a^inf e(λz^2) dz = -e(λa^2)/(4 pi i λ a) + O(1/(λ^2 a^3)) (two integrations by parts).
As h(0)/z + q(z) = h(z)/z, adding gives
 I_v = N e(phi(t_v)) [ h(0) e(1/8)/sqrt(2λ) + [h(z) e(λz^2)/(4 pi i λ z)]_{z0}^{z1} + O(1/λ) + O(λ^(-2)(z1^(-3) + |z0|^(-3))) ].
Because phi'(t) = 2vz dz/ds and h = w/(dz/ds), the boundary bracket times N e(phi(t_v)) is w e(phi)/(2 pi i phi') at the two ends, that is R_v + Q_v. The main term is sqrt(N) w(s_v) s_v^(1/2) (2v)^(-1/2) e(2N sqrt(2kv) + 1/8).
Errors: N O(1/λ) = O(1/v); summed over k/2 < v < 2k this is O(1). Next, v - k/2 = k(4 - s_v^2)/(2 s_v^2) <= (3k/2)(2 - s_v), and 2k - v = 2k(s_v^2 - 1)/s_v^2 <= 4k(s_v - 1); so N λ^(-2)(z1^(-3) + |z0|^(-3)) = O( (k/N) ((v-k/2)^(-3) + (2k-v)^(-3)) ), since v >= k/2. Summed over v this is O(k/N).

**7c. v = 2k.** Now s_v = 1, z0 = 0. The same computation with int_0^inf e(λz^2) dz = e(1/8)/(2 sqrt(2λ)) gives half of the main term, plus R_v, plus the end z = 0 of the q-term, N O(|q(0)|/λ) = O(1/k), plus errors as before.

**7d. Boundary terms cancel.** lim_{V} sum_{|v|<=V} 1/(v - k/2) = 0 for odd k: pair v with k - v (at most k unpaired terms, each O(1/V)). Likewise lim sum_{|v|<=V, v != 2k} 1/(v - 2k) = 0 by pairing v with 4k - v. So sum R_v = sum Q_v = 0. This proves the claim.

## Step 8. Assembly

For k <= N the error in the claim is O(1), and sum k^(-2) converges. For k > N use |G_k| <= 3N/2 and |H_k| = O(sqrt k) (O(k) terms, each O(k^(-1/2))): sum_{k>N} k^(-2)(N + sqrt(Nk)) = O(1). So by (7)

 Sigma = 13N/48 - (2/pi^2) sqrt(N) sum_{k odd} k^(-2) Re H_k + O(1).

By (5), (6), P_p = M/N^2 = Sigma/N + O(p^2/N). Since N^(-1/2) = sqrt2 * 2^(-p/2), 2N = 2^p, w(s_v) = 1/2 + k/(2v) and s_v^(1/2) = (2k/v)^(1/4), this is the theorem's formula.

## Step 9. The bound |c_p| <= 0.53

Let A_k be the sum of the absolute coefficients in Re H_k. A term (without the half weight) is k^(-1/2) g(v/k), g(x) = (1/2 + 1/(2x)) 2^(-1/4) x^(-3/4), decreasing, with integral over [1/2,2] equal to 1.1953... and g(1/2) = 2.1213... So A_k <= 1.2 sqrt(k) + 2.2/sqrt(k). More precisely, g is decreasing and convex, and for odd k the interior points v/k are the midpoints of adjacent intervals of length 1/k that start at 1/2, with half an interval left at v = 2k. So midpoint values are at most cell averages, the half-weighted end is at most the integral over its half cell, and A_k <= sqrt(k) times the integral of g over [1/2,2], which is 5/3 - sqrt2/3 < 1.2.

Sum over odd k <= 127 (finitely many terms, each a fourth root of a rational number; upward rounding with integer square roots): sum A_k/k^2 < 1.740. For odd k > 127, convexity of x^(-3/2) gives sum 1.2 k^(-3/2) < 1.2/sqrt(128) < 0.107. As 2 sqrt2/pi^2 < 0.2866, |c_p| < 0.2866 * 1.847 < 0.53. QED

## What is not proved

* Not shown: that c_p stays away from 0 along infinitely many p. So 2^(-p/2) is an upper bound for the order of the error and is what is seen numerically, but its optimality is not a theorem here. (A sufficient condition: "11" occurs infinitely often in the binary expansion of sqrt2, by numerical evaluation of the amplitudes.)
* The constant in the final O(p^2 2^(-p)) is not made explicit; (5) and (6) are explicit.

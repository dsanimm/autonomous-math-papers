# Proofs

## Setting

A population is a real vector y = (y_1,...,y_N), not constant. A design is any probability law P on the n-subsets of {1,...,N}, 1 <= n <= N-1. P_0 is SRSWOR. "P matches to order r" means P(I ⊂ S) = P_0(I ⊂ S) for every set I with |I| <= r. Write f = n/N, g = f(1-f). Shifting and scaling y, assume

    Σ y_i = 0,   Var_0(T) = n(N-n)/(N(N-1)) Σ y_i² = 1,   T = Σ_{i in S} y_i.          (1)

So g Σ y_i² = (N-1)/N. For P matching to order r, E_P T^k = E_0 T^k for k <= r, since T^k is a combination of indicators 1{I ⊂ S}, |I| <= k. The same holds with y replaced by any other vector.

**Condition (L).** Along a sequence of (y, n, N), for every ε > 0, g Σ_{|y_i|>ε} y_i² -> 0.
Erdős–Rényi (1959) and Hájek (1960): (L) implies T -> N(0,1) under P_0; Hájek: when n and N-n tend to infinity (L) is also necessary. (L) forces gN -> ∞, since g Σ_{|y_i|<=ε} y_i² <= gNε²; so n, N-n -> ∞.

γ is the N(0,1) law, γ_k = ∫x^k dγ, sgn(0) = 0.

---

## Theorem 1 (no fixed order suffices, for any population)

*Let r >= 2 be fixed and let (y,n,N) satisfy (L). There are designs P, for each N, matching to order r exactly, under which T is tight and no subsequence of its laws tends to N(0,1).* (For r = 1 use the design for r = 2.)

### Construction
If N is odd set aside a unit u with the smallest |y_i|. Pair up the remaining units so that, with pairs j = (a_j,b_j) and d_j = y_{a_j} - y_{b_j}, the sum Σ d_j² is as large as possible. (Pairing the largest with the smallest, the second largest with the second smallest, and so on, does this.) Divide the pairs into r+1 blocks B_0,...,B_r. For a sample S let ε_j = 1{a_j in S} - 1{b_j in S} and

    X_k = ½ Σ_{j in B_k} ε_j d_j,   φ(S) = Π_{k=0}^{r} sgn(X_k),   P(S) = (1 + φ(S)) / C(N,n).

To draw from P: draw S by SRSWOR; if φ(S) = -1, exchange a_j and b_j in S for all pairs of B_0. (This maps {φ=-1} one-to-one onto {φ=+1}, which therefore get probability 2/C(N,n) each.)

### Exact matching, for all N, n, y
Let π_k be the permutation of the units that swaps a_j and b_j for every j in B_k. It preserves P_0, changes the sign of X_k and leaves the other X_l unchanged, so φ∘π_k = -φ. Let |I| <= r. Among the r+1 blocks at least one, B_k, has no unit of I, so π_k fixes every element of I. Hence E_0[1{I⊂S}φ] = E_0[1{I⊂S}φ∘π_k] = -E_0[1{I⊂S}φ] = 0. With I empty this says P is a probability; otherwise it says P(I⊂S) = P_0(I⊂S). ∎ (matching)

### The pairing carries a fixed share of the variance
Let N' be the number of paired units. For a uniformly random pairing, E Σ d_j² = N'/(N'-1) · Σ'(y_i - ȳ')² >= Σ'(y_i - ȳ')², the sums being over paired units. For N even this is Σy_i². For N odd, ȳ' = -y_u/(N-1) and y_u² <= Σy_i²/N, so it is Σy_i² - y_u²(1+1/(N-1)) >= Σ y_i² (1 - 1/(N-1)). The maximum is at least the average, so g Σ d_j² >= 1 - o(1). Also Σd_j² <= 2Σy_i², so g Σ d_j² <= 2.

If |d_j| > 2ε then max(|y_{a_j}|,|y_{b_j}|) > ε and d_j² <= 4 max(...)². Hence by (L)

    g Σ_{|d_j|>2ε} d_j² <= 4 g Σ_{|y_i|>ε} y_i² -> 0   for every ε.                      (2)

**Choice of blocks.** Let w_k = g Σ_{B_k} d_j². The pairs with |d_j| <= 2ε each contribute g d_j² <= ε² (as g <= 1/4) and in total at least 1 - o(1). Put such pairs into B_0 until w_0 >= 1/(2(r+1)), then into B_1, and so on; for small ε this uses at most 1/2 + (r+1)ε² < 1-o(1). Put all other pairs into B_r. So for large N, 1/(2(r+1)) <= w_k <= 2 for every k.

### Conditional structure
Let 𝒢 record, for every pair, how many of its units are in S (0, 1 or 2), and whether u is in S. Let J be the set of pairs with exactly one unit in S. P_0 is invariant under each single-pair swap, so given 𝒢 the ε_j, j in J, are independent fair signs. Also T = R + Σ_k X_k with R measurable with respect to 𝒢, because a split pair contributes (y_a+y_b)/2 + ε_j d_j/2 and any other pair contributes 0 or y_a+y_b.

**Conditional variances.** V_k = Var(X_k|𝒢) = Σ_{j in B_k} a_j 1{j in J}, a_j = d_j²/4. Here p = P_0(j in J) = 2n(N-n)/(N(N-1)) = 2gN/(N-1), so E V_k = (N/(N-1)) w_k/2. For i ≠ j,

    P_0(i,j in J)/p² = [(n-1)(N-n-1)/(n(N-n))]·[N(N-1)/((N-2)(N-3))].

The first bracket is 1 - (N-1)/(n(N-n)) <= 1 - 4(N-1)/N² = (N-2)²/N². So the ratio is at most (N-1)(N-2)/(N(N-3)) = 1 + 2/(N(N-3)). Let V_k^ε be the part of V_k from pairs with |d_j| <= 2ε, for which a_j <= ε². Then Var(V_k^ε) <= ε² p Σa_j + (2/(N(N-3))) (pΣa_j)², and pΣ a_j <= 2 for N >= 2. The rest of V_k has mean tending to 0 by (2). Letting N -> ∞ and then ε -> 0, V_k - w_k/2 -> 0 in P_0-probability.

Take any subsequence; along a further one w_k/2 -> v_k with v_k in [1/(4(r+1)), 1] for all k. Given 𝒢, X_k is a sum of independent centred terms with variance V_k -> v_k in probability, and by (2) its conditional Lindeberg sum tends to 0 in probability. By the Lindeberg theorem (along almost surely convergent sub-subsequences) the conditional law of X_k tends weakly in probability to N(0,v_k). Hence for each bounded h whose discontinuities form a Lebesgue-null set, E_0[h(X_k)|𝒢] -> E h(√v_k Z) in probability, Z ~ N(0,1).

### The limit
Apply this to h(x) = e^{itx} and to h(x) = sgn(x)e^{itx}. For the second, E sgn(Z)e^{isZ} = i D(s) with

    D(s) = E sin(s|Z|) = √(2/π) ∫_0^∞ sin(sz) e^{-z²/2} dz = √(2/π) e^{-s²/2} ∫_0^s e^{u²/2} du.

(Integrating by parts, D' = √(2/π) - sD, D(0) = 0.) So D(s) > 0 for s > 0. With v = Σv_k, conditional independence gives

    E_0 e^{itT} = E_0[e^{itR}] e^{-t²v/2} + o(1),
    E_0[φ e^{itT}] = E_0[e^{itR}] · i^{r+1} Π_k D(t√v_k) + o(1).

The first left side tends to e^{-t²/2} by the CLT under P_0, so E_0 e^{itR} -> e^{-t²(1-v)/2}. Therefore along the subsequence

    E_P e^{itT} -> e^{-t²/2} + i^{r+1} e^{-t²(1-v)/2} Π_{k=0}^{r} D(t√v_k),                 (3)

and the second term is non-zero for every t > 0. T is tight under P because P <= 2P_0. So every subsequence has a further one with a limit that is not N(0,1). For r >= 2 the limits have mean 0 and variance 1 (T² is uniformly integrable under P_0, since T² converges in law to Z² with E_0T² = 1, hence also under P <= 2P_0), so they are not normal at all. ∎

**Remark (small sizes).** If min(n,N-n) <= r, matching to order r forces P = P_0: for n <= r take |I| = n; for N-n <= r pass to complements. The smallest case with P ≠ P_0 is N = 2r+2, n = r+1, one pair per block: if all d_j ≠ 0, then φ = ±1 on every sample containing one unit of each pair. This remark is not used elsewhere.

**Remark (size of the effect).** Let half the values be +1 and half -1, n = N/2, and pair opposite values. Then R = 0 and v = 1. If the pairs are divided equally (up to rounding) among the r+1 blocks, instead of by the rule above, every v_k = 1/(r+1), and all steps hold. For even r the second term of (3) is i^{r+1}e^{0}Π D(t/√(r+1)); inverting it gives the largest distance at 0, equal to 0.0877 for r = 2 and 0.0243 for r = 4. Pruss (1998) found this balanced limit for r-wise independent variables.

---

## Theorem 2 (growing order suffices, uniformly in the population)

*Let P match to order r >= 4 and put m = ⌊r/2⌋. For every N, every n, every non-constant y and every real t,*

    |E_P e^{itT} - E_0 e^{itT}| <= 2e^{-2m} + 8e⁴ t²/(log m)².                              (4)

*Consequently, if r_N -> ∞ at any rate, T under P_N and T under P_0 have the same weak limits along every subsequence; in particular T -> N(0,1) under P_N whenever it does under P_0.*

**Proof.** *Reduction to n <= N/2.* The complement of S under P has inclusion probabilities, up to order r, given by inclusion–exclusion from those of S, so it matches SRSWOR of size N-n to order r. Since Σy_i = 0, its total is -T. So assume n <= N/2. Then fΣy_i² = (N-1)/(N-n) < 2.

*Truncation.* The case t = 0 is trivial. Let K > 0, U = {i: |y_i| > K}, y'_i = y_i 1{i not in U}, T' = Σ_S y'_i. First-order matching gives, under both P and P_0,

    P(S∩U ≠ ∅) <= f|U| <= fΣy_i²/K² <= 2/K²,

so |E e^{itT} - E e^{itT'}| <= 4/K² under each.

*Moments.* E_P T'^k = E_0 T'^k for k <= 2m <= r. As |e^{ix} - Σ_{k<2m}(ix)^k/k!| <= x^{2m}/(2m)!,

    |E_P e^{itT'} - E_0 e^{itT'}| <= 2 t^{2m} E_0 T'^{2m}/(2m)!.

By Hoeffding (1963, Theorem 4), E_0 ψ(T') <= E ψ(W) for convex ψ, where W is the sum of n independent uniform draws from y'_1,...,y'_N. For s > 0, x^{2m}/(2m)! <= s^{-2m}cosh(sx), so

    E_0T'^{2m}/(2m)! <= s^{-2m} max_± (E e^{±sW}) <= s^{-2m} max_± exp( fΣ_i (e^{±s y'_i} - 1) ),

using (1+x)^n <= e^{nx}. Put L = sK. For |x| <= L, e^x - 1 - x <= x²(e^L-1-L)/L². Also |fΣy'_i| = |fΣ_U y_i| <= fΣ_U y_i²/K. Hence the exponent is at most

    (1/K²)[ L fΣ_U y_i² + (e^L-1-L) fΣ_{U^c} y_i² ] <= (2/K²) max(L, e^L-1-L) <= 2(e^L-1)/K².

Take L = log m > 0. In total

    |E_P e^{itT} - E_0 e^{itT}| <= 8/K² + 2(|t|K/log m)^{2m} e^{2m/K²}.

Take K = log m/(e²|t|). If K >= 1 the last term is at most 2e^{-4m+2m} = 2e^{-2m}, and 8/K² = 8e⁴t²/(log m)². If K < 1 the right side of (4) exceeds 8 > 2, so (4) is trivial. ∎

For the consequence: for r_N -> ∞ the characteristic functions differ by o(1) at every t; apply Lévy's continuity theorem.

Theorems 1 and 2 together: for every population sequence obeying (L), a fixed matched order never forces normality, and any unbounded r_N -> ∞ always does.

---

## Theorem 3 (which limits occur at a fixed order)

For m >= 1 let A_m be the set of laws μ with ∫x^k dμ = γ_k for k < 2m and ∫x^{2m}dμ <= γ_{2m}. Let r in {2m, 2m+1}.

*(a) Under (L), if P matches to order r, every weak subsequential limit of T lies in A_m.*
*(b) Let y take two values and Var_0 |S∩A| -> ∞, A being the set of units with the larger value. Then every μ in A_m is the limit of T under some designs matching to order r.*

*So for such populations the set of possible limits is exactly A_m; matching an odd order 2m+1 gives asymptotically nothing beyond order 2m.*

**Proof of (a).** As in Theorem 2 assume n <= N/2. By (L) choose ε_N -> 0 with gΣ_{|y_i|>ε_N}y_i² -> 0. Let T'' = Σ_S y_i1{|y_i|>ε_N}. Its variance, equal under P and P_0 (order 2), is at most (N/(N-1)) gΣ_{|y_i|>ε_N}y_i² -> 0. Let T' = T - (T'' - E T''). Then T' has the same weak limits as T, and T' = Σ_S z_i with Σz_i = 0, |z_i| <= 2ε_N, fΣz_i² <= 2. By Hoeffding's theorem as above, E_0 cosh(T') <= max_± exp(fΣ(e^{±z_i}-1∓z_i)) is bounded. So all moments of T' under P_0 converge to those of γ. Under P, E_P T'^k = E_0T'^k -> γ_k for k <= r. Bounded 2m-th moments give convergence of moments of order k < 2m along a weakly convergent subsequence, and Fatou gives the inequality at 2m. ∎

**Why the count and not the total.** Growing variance of the unstandardised total is not enough: with N even, n = N/2, one value N and all others 0, that variance is N²/4, but first-order matching already makes the standardised total ±1 with probability 1/2 each. The condition concerns Var_0|S∩A|.

**Proof of (b).** Let M = |A|, H = |S∩A|, σ² = Var_0 H = nM(N-M)(N-n)/(N²(N-1)) -> ∞. T = (H - nM/N)/σ (up to the sign convention, T is increasing in H).

*Designs from laws of H.* Draw H from a law q on the possible values, then SRSWOR of size H from A and n-H from the rest. For I with a units in A and b outside, a+b <= r,

    P(I⊂S) = E_q[(H)_a (n-H)_b] / ((M)_a (N-M)_b)

((x)_a the falling factorial), which is the mean of a polynomial in H of degree <= r. (If a > M or b > N-M there is no such I.) So the design matches to order r as soon as q has the same first r moments as the hypergeometric law. Let p_N be the hypergeometric law of T; p_N -> γ with all moments (condition (L) holds because |y_i| <= 2/σ; use the argument in (a)). The lattice of values of T has mesh 1/σ -> 0. Its range extends at least σ(N-1)/N on each side of 0: the distances of nM/N from the ends of the support are min(nM/N,(N-n)(N-M)/N) below and min(n(N-M)/N, M(N-n)/N) above, and σ² is at most N/(N-1) times each of the four.

*Repair step.* Let ν_N be laws on this lattice with ∫x^k dν_N -> γ_k for k = 0,...,r. Fix δ in (0,1) and disjoint compact intervals I_1 < ... < I_{r+1}. The matrix G_{kj} = ∫_{I_j}x^k dγ, 0 <= k <= r, has determinant ∫_{I_1}...∫_{I_{r+1}} Π_{i<j}(x_j-x_i) dγ...dγ > 0. The analogous matrices G^N for p_N converge to G. Let a^N solve G^N a = -((1-δ)/δ)(∫x^k dν_N - ∫x^k dp_N)_k. The right side tends to 0, so a^N -> 0. For large N, all |a^N_j| <= 1 and

    q_N = (1-δ)ν_N + δ(1 + Σ_j a^N_j 1_{I_j}) p_N

is non-negative and has exactly the moments of p_N for k = 0,...,r. If ν_N -> ν weakly, q_N -> (1-δ)ν + δγ.

*Approximating μ in A_m.* For ρ > 0 let e_k = ∫_{[-ρ,ρ]}x^k dμ. For large a, b > 0 put ν = (1-2η-η')[μ restricted to [-ρ,ρ] + μ(|x|>ρ)δ_0] + η(δ_a + δ_{-a}) + η'δ_{±b}, where 2ηa^{2m} = γ_{2m} - e_{2m} >= 0, and η' = 0 if r = 2m; if r = 2m+1, η'b^{2m+1} = |e_{2m+1}| and the sign of ±b is opposite to that of e_{2m+1}. Let a, b -> ∞ for fixed ρ. Then η, η' -> 0, and the moments of ν tend to: e_k for 1 <= k < 2m; γ_{2m} for k = 2m; 0 = γ_{2m+1} for k = 2m+1 when r is odd (the points ±a cancel). As ρ -> ∞, e_k -> γ_k for k < 2m, because μ has a finite 2m-th moment. Choosing ρ, then a, b, we get compactly supported ν arbitrarily close to μ weakly with moments of orders 0,...,r arbitrarily close to those of γ. For each such ν, rounding to the lattice changes it by o(1) as N -> ∞. Take ρ, a, b -> ∞ slowly with N to obtain ν_N -> μ satisfying the hypothesis of the repair step; then let δ -> 0 slowly. This gives designs with T -> μ. ∎

### Corollary (size of the possible error)
Let q = ⌊r/4⌋ and κ_q = (2q+1)C(2q,q)/4^q. *Under (L) and order-r matching, r >= 2 fixed, limsup_N sup_x|P(T<=x) - Φ(x)| <= 1/κ_q. For the populations in (b), designs exist for which the liminf is at least 1/(2κ_q). As r -> ∞, 1/κ_q ~ √(π/r).*

**Proof.** Let h_k be the orthonormal Hermite polynomials and K_m(x) = Σ_{k<=m}h_k(x)².

*Classical bound (Chebyshev–Markov–Stieltjes).* For μ in A_m, |μ(-∞,x] - Φ(x)| <= 1/K_m(x). Indeed for each x with h_m(x) ≠ 0 the polynomial (y-x)Σ_{k<=m}h_k(x)h_k(y) has m+1 real simple zeros, one of them x. Let P have degree <= 2m, value 1 at zeros <= x, 0 at zeros > x, and derivative 0 at all zeros except x; let Q be the same but with value 0 at x. If x is the largest zero then P = 1, and if x is the smallest then Q = 0; for these constants the inequality below is immediate. Otherwise, counting zeros of P' (and likewise Q') by Rolle (m prescribed ones and one in each of the m-1 gaps where P takes equal end values, 2m-1 in all) shows there are no others, whence P >= 1_{(-∞,x]} >= Q everywhere. P-Q has degree <= 2m, value 1 at x and double zeros at the m others, so P-Q = (Σ_k h_k(x)h_k(·)/K_m(x))² and ∫(P-Q)dγ = 1/K_m(x). P >= 0 has non-negative x^{2m}-coefficient, and Q <= 1 non-positive, so ∫P dμ <= ∫P dγ and ∫Q dμ >= ∫Q dγ. Both μ(-∞,x] and Φ(x) therefore lie in [∫Q dγ, ∫P dγ]. If h_m(x) = 0 use m-1; then K_{m-1}(x) = K_m(x), and all moments used agree. (For m = 0, trivial.)

*Minimum at 0.* By Mehler's formula Σ_m K_m(x)ρ^m = (1-ρ)^{-1}(1-ρ²)^{-1/2}exp(x²ρ/(1+ρ)). Differentiating in x multiplies by 2xρ/(1+ρ), so K_m'(x) = 2x[(K_{m-1}-K_{m-2}) + (K_{m-3}-K_{m-4}) + ...] = 2x[h_{m-1}² + h_{m-3}² + ...], which has the sign of x (K_j = 0 for j < 0). So K_m(x) >= K_m(0) = Σ_{j<=m/2} C(2j,j)/4^j = (2q'+1)C(2q',q')/4^{q'}, q' = ⌊m/2⌋ = ⌊r/4⌋ = q.

*Upper bound.* By (a) every subsequence has a further one along which T -> μ in A_m. If x_N -> x in [-∞,∞], then limsup P(T<=x_N) <= μ(-∞,x] and liminf >= μ(-∞,x). Both μ(-∞,x] and its left limit μ(-∞,x) are within 1/κ_q of Φ(x), the second by continuity of Φ and taking limits from the left. So the limsup of the supremum is at most 1/κ_q.

*Lower bound.* Let m' = m if m is even and m-1 if odd. Gauss–Hermite quadrature with m'+1 nodes has node 0 with weight 1/K_{m'}(0) = 1/κ_q and agrees with γ on polynomials of degree <= 2m'+1. For m even it lies in A_m. For m odd it agrees through degree 2m-1, and its 2m-th moment is smaller than γ_{2m}, because the quadrature error for x^{2m} is ∫(monic Hermite polynomial of degree m)²dγ > 0; so it lies in A_m. By (b) it is a limit of T. A limit with an atom of mass w at 0 is at Kolmogorov distance >= w/2 from the continuous Φ, and liminf of the distances is at least w/2 (compare P(T<=η) - P(T<=-η) with Φ(η)-Φ(-η), η -> 0).

*Asymptotics.* C(2q,q)/4^q ~ 1/√(πq), so 1/κ_q ~ √(πq)/(2q) = ½√(π/q) ~ √(π/r). ∎

## External results used
Erdős–Rényi/Hájek CLT; Hoeffding 1963, Theorem 4 (section 6); Lindeberg's theorem; Lévy continuity; real simple zeros of quasi-orthogonal polynomials, Gauss quadrature and Mehler's formula.

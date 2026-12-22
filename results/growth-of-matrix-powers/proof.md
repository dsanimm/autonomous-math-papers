# Peak growth of powers when eigenvalues and singular values are shared

## Conventions
‖·‖ is the spectral norm, ‖·‖_F the Frobenius norm. For a square complex matrix M with spectral radius ρ < 1 put

P(M) = sup_{k≥0} ‖M^k‖ (so P(M) ≥ ‖I‖ = 1), δ = 1−ρ, H = 1/δ.

Two matrices "share data" if they have the same characteristic polynomial and the same singular values (with multiplicity). E_ij are matrix units.

**Fact 0.** For integers 0 ≤ j ≤ k: C(k,j) ρ^{k−j} ≤ H^j, because C(k,j)(1−ρ)^j ρ^{k−j} is a binomial probability.

**Fact 1 (n ≤ 2).** If 2×2 matrices share data they are unitarily similar, so P is equal. Schur form is [[λ1,a],[0,λ2]] with a ≥ 0 after a diagonal unitary similarity, with the eigenvalues in any chosen order, and a² = ‖M‖_F² − |λ1|² − |λ2|². (Known.)

## Theorem 1 (3×3, upper bound)
Let A, B be complex 3×3 matrices that share data, with spectral radius ρ < 1. Then

P(B) ≤ min{ 11/(1−ρ)², 267/(1−ρ) } · P(A).

### Step 1. Normal form
Let λ1, λ2, λ3 be the eigenvalues, numbered so that |λ1−λ3| = Δ := max |λi−λj|. By Schur's theorem with this order, and a diagonal unitary similarity, each of A, B can be taken as

M = [[λ1, a, c],[0, λ2, b],[0,0,λ3]], a, b ≥ 0, c complex,

without changing any ‖M^k‖. Put S² = a²+b²+|c|², p = ab, m = ab − λ2 c. Subscripts A, B denote the two matrices.

(1a) ‖M‖_F² = Σ|λi|² + S² is the sum of squared singular values. So S_A = S_B = S.

(1b) The second compound (matrix of 2×2 minors) has as singular values the products σiσj, i<j, so its Frobenius norm is shared. Its nonzero entries are λ1λ2, λ1λ3, λ2λ3, λ1 b (rows 12, columns 13), λ3 a (rows 13, columns 23) and m (rows 12, columns 23). Hence

|m_B|² = |m_A|² + |λ1|²(b_A² − b_B²) + |λ3|²(a_A² − a_B²) ≤ |m_A|² + a_A² + b_A² ≤ |m_A|² + S²,

so |m_B| ≤ |m_A| + S. Since p_B ≤ |m_B| + |λ2||c_B| ≤ |m_B| + S and |m_A| ≤ p_A + |λ2||c_A| ≤ p_A + S,

**p_B ≤ p_A + 3S.** (1)

### Step 2. Upper bound for P(B)
For k ≥ 1, direct multiplication gives the strictly upper entries of M^k:

- (1,2): a·h(λ1,λ2), (2,3): b·h(λ2,λ3), (1,3): c·h(λ1,λ3) + p·t_k,

where h(λ,μ) = Σ_{i+j=k−1} λ^i μ^j and t_k = Σ_{i+j+l=k−2} λ1^i λ2^j λ3^l (t_1 = 0). By Fact 0, |h| ≤ kρ^{k−1} ≤ H and |t_k| ≤ C(k,2)ρ^{k−2} ≤ H². The diagonal part has norm ≤ 1. So

P(M) ≤ 1 + H S + T p, T := sup_k |t_k| ≤ H². (2)

If λ1 ≠ λ3 then t_k = [h(λ1,λ2) − h(λ2,λ3)]/(λ1−λ3) (divided differences of z^k), so |t_k| ≤ 2H/Δ. With

η := max(δ, Δ), 0 < η < 2 (as δ ≤ 1 and Δ ≤ 2ρ < 2),

we get **T ≤ 2H/η** (3): if η = Δ it is the last bound, if η = δ use T ≤ H² = H/η.

### Step 3. Lower bounds for P(A), first form
Write P = P(A) and drop the subscript A. From k = 1: S² ≤ ‖M‖_F² ≤ 3P², so S ≤ √3 P. Also |c| ≤ P, and the (1,3) entry of M² is c(λ1+λ3) + p, so p ≤ P + 2P = 3P.

Insert these and (1) in (2), with T ≤ H²:

P(B) ≤ 1 + √3 H P + H²(3 + 3√3) P ≤ (1 + √3 + 3 + 3√3) H² P < 11 H² P.

This is the first half of the theorem.

### Step 4. Lower bounds for P(A), second form
For |z| > 1, (z−M)^{-1} = Σ_k M^k z^{−k−1}, so ‖(z−M)^{-1}‖ ≤ P/(|z|−1). Its entries are

(1,2): a/((z−λ1)(z−λ2)), (2,3): b/((z−λ2)(z−λ3)), (1,3): X(z)/((z−λ1)(z−λ3)), X(z) = c + p/(z−λ2).

Pick an eigenvalue μ with |μ| = ρ, e = μ/|μ| (e = 1 if ρ = 0), and z_t = (1+tη)e for t > 0. Then |z_t|−1 = tη, |z_t−μ| = δ + tη ≤ (1+t)η, and since |μ−λi| ≤ Δ ≤ η,

tη ≤ |z_t| − ρ ≤ |z_t − λi| ≤ (2+t)η for every i.

Therefore a, b and |X(z_t)| are each ≤ ((2+t)²/t) η P.

- t = 2: a, b ≤ 8ηP.
- t = 1 and t = 4: |X(z_1)|, |X(z_4)| ≤ 9ηP.

Subtracting, X(z_1) − X(z_4) = p (z_4−z_1)/((z_1−λ2)(z_4−λ2)), whose modulus is ≥ p·3η/(3η·6η) = p/(6η). So p ≤ 6η·18ηP = 108 η²P. Then |c| ≤ |X(z_4)| + p/|z_4−λ2| ≤ 9ηP + 108η²P/(4η) = 36ηP. Finally S ≤ √(64+64+1296) ηP < 38ηP.

Combine with Step 3:

p/η ≤ min(3/η, 108η) P ≤ √324 P = 18P, and S/η ≤ 38P. (4)

### Step 5. Conclusion
By (2) for B, (3), (1), S ≤ √3P, and (4),

P(B) ≤ 1 + HS + (2H/η)(p_A + 3S) ≤ P[1 + √3 H + 2H(18 + 114)] ≤ (1 + √3 + 264) H P < 267 H P. ∎

Only the spectrum, ‖M‖_F and the Frobenius norm of the second compound were used.

## Theorem 2 (the factor 1/(1−ρ) is necessary, already with one eigenvalue)
For 0 < r < 1 let

A = r(I + (3/2)E13), B = r[[1,1,1/2],[0,1,1],[0,0,1]].

They share data, and for r ≥ 1/2, P(B) ≥ P(A)/(42(1−r)).

*Shared data.* Both have characteristic polynomial (x−r)³. For U = A/r and V = B/r: ‖U‖_F² = 3 + 9/4 = 21/4 and ‖V‖_F² = 3 + 1 + 1 + 1/4 = 21/4. U^{-1} = I − (3/2)E13 has Frobenius square 21/4; V^{-1} = [[1,−1,1/2],[0,1,−1],[0,0,1]] has 21/4. Both determinants are 1. For a 3×3 matrix of determinant 1, tr G, tr G^{-1} and det G = 1 fix the characteristic polynomial of G = V^T V, here x³ − (21/4)x² + (21/4)x − 1 = (x−4)(x−1)(x−1/4). The singular values of A and B are 2r, r, r/2.

*Growth.* U^k = I + (3k/2)E13. V = exp(E12+E23), so V^k has (1,3) entry k²/2. Let y = r/(1−r) ≥ 1 and m = ⌊1/(1−r)⌋ ≥ 2, so 1−1/m ≤ r and 1−r > 1/(m+1). Then

m r^m / y = m(1−r) r^{m−1} ≥ (m/(m+1)) (1−1/m)^{m−1} ≥ (2/3)(1/e),

using (1−1/m)^{m−1} ≥ 1/e. Taking k = 2m, P(B) ≥ r^{2m}·2m² ≥ 2y²·4/(9e²) = 8y²/(9e²). By Fact 0, P(A) ≤ 1 + (3/2)y ≤ (5/2)y. So P(B)/P(A) ≥ 16y/(45e²), and y = r/(1−r) ≥ 1/(2(1−r)) gives P(B)/P(A) ≥ 8/(45e²(1−r)) > 1/(42(1−r)). ∎

## Theorem 3 (n ≥ 4: no bound)
Let n ≥ 4 and 0 < r < 1. There are real n×n matrices A_a, B_a (a > 0), rational if r and a are, that share data, have r as only eigenvalue, and satisfy P(B_a)/P(A_a) → ∞ as a → ∞.

Let b = 3/4 and

V = [[1,a,ab,0],[0,1,b,0],[0,0,1,a],[0,0,0,1]], U = [[I2, W],[0, I2]], W = [[5a/4, 3/4],[0, a]], B = rV, A = rU.

*Shared data.* Both characteristic polynomials are (x−r)^4. Let F = 2a² + b² + a²b².

- ‖V‖_F² = 4 + F. As V = (I + aE12 + aE34)(I + bE23), V^{-1} = (I − bE23)(I − aE12 − aE34) = I − aE12 − aE34 − bE23 + abE24, so ‖V^{-1}‖_F² = 4 + F. det V = 1.
- The squared 2×2 minors of V sum, by row pair, to: 12: 1 + b²; 13: 1 + 2a² + a⁴ + a⁴b²; 14: 1 + a² + a²b²; 23: 1 + a² + a²b²; 24: 1 + b²; 34: 1. Total 6 + 2F + a⁴(1+b²).

So det(x − V^TV) = x⁴ − (4+F)x³ + (6+2F+a⁴(1+b²))x² − (4+F)x + 1, since det V^TV = 1 makes the coefficient of x equal to −tr (V^TV)^{-1}.

- By the singular value decomposition of W (singular values x1, x2), U is orthogonally equivalent, up to simultaneous permutation, to [[1,x1],[0,1]] ⊕ [[1,x2],[0,1]]. So det(x − U^TU) = Π_i (x² − (x_i²+2)x + 1). Its coefficients are 1, −(4 + x1²+x2²), 6 + 2(x1²+x2²) + x1²x2², −(4 + x1²+x2²), 1. Here x1²+x2² = ‖W‖_F² = (25a²+9+16a²)/16 = 2a² + 9/16 + 9a²/16 = F, and x1x2 = |det W| = 5a²/4 = a²√(1+b²).

The two polynomials agree.

*Growth.* U^k = [[I, kW],[0, I]], so by Fact 0, P(A) ≤ 1 + ‖W‖_F r/(1−r), which is O(a). The (1,4) entry of V² is ab·a = 3a²/4, so P(B) ≥ ‖B²‖ ≥ (3/4)r²a². The ratio tends to infinity.

*n > 4.* Use A ⊕ rI and B ⊕ rI; P is unchanged because P ≥ 1. ∎

(For r = 0 the same conclusion is immediate from A = x(E13+E24), B = x(E12+E23) in dimension 4: singular values x, x, 0, 0, A² = 0, ‖B²‖ = x².)

## Proposition 4 (Theorem 1 is about the peak, not about each power)
In dimension 3, for each 0 < r < 1, ‖B²‖/‖A²‖ is unbounded over pairs that share data. For α ≥ 2 let A = r(I + αE12 + αE23 − (α²/2)E13), and B = r(I + a'E12 + b'E23) with a'b' = √2 α² and a'² + b'² = 2α² + α⁴/4; such a', b' > 0 exist as 2√2α² ≤ 2α² + α⁴/4 when α² ≥ 8(√2−1) ≈ 3.32. For I + aE12 + bE23 + cE13 the squared Frobenius norms of the matrix and its inverse are 3+a²+b²+c² and 3+a²+b²+(ab−c)². The first is 3+2α²+α⁴/4 for both. For the second, (ab−c)² − c² = p² − 2pc equals α⁴+α⁴ = 2α⁴ for A and 2α⁴ for B. So they share data as in Theorem 2. But A²/r² = I + 2α(E12+E23) has norm ≤ 1+2α, while the (1,3) entry of B²/r² is √2α². ∎

## Proposition 5 (the originally supplied pair)
With N entries (N12,N23,N34,N13,N24,N14), M = (3/4)(I+N), X = (2,1,2,−3,−2,0), Y = (2,3,2,−1,0,−2):

I+N_X = [[1,2,−3,0],[0,1,1,−2],[0,0,1,2],[0,0,0,1]], I+N_Y = [[1,2,−1,−2],[0,1,3,0],[0,0,1,2],[0,0,0,1]].

Gram matrices G = (I+N)^T(I+N):

G_X = [[1,2,−3,0],[2,5,−5,−2],[−3,−5,11,0],[0,−2,0,9]], G_Y = [[1,2,−1,−2],[2,5,1,−4],[−1,1,11,4],[−2,−4,4,9]].

tr G = 26 for both. tr G² is the sum of squared entries. X: diagonal 1+25+121+81 = 228, off-diagonal 2(4+9+0+25+4+0) = 84, total 312. Y: diagonal 228, off-diagonal 2(4+1+4+1+16+16) = 84, total 312. det G = 1. With K = N − N² + N³ and (I+N)^{-1} = I − K:

- X: N² has (1,3) entry 2, (2,4) entry 2, (1,4) entry 2·(−2)+(−3)·2 = −10; N³ has (1,4) entry 4. K entries: K12=2, K23=1, K34=2, K13=−5, K24=−4, K14=0+10+4=14. Sum of squares 4+1+4+25+16+196 = 246.
- Y: N² has (1,3) entry 6, (2,4) entry 6, (1,4) entry 2·0+(−1)·2 = −2; N³ has (1,4) entry 12. K12=2, K23=3, K34=2, K13=−7, K24=−6, K14=−2+2+12=12. Sum 4+9+4+49+36+144 = 246.

So tr G^{-1} = 250 for both, and e2 = (26²−312)/2 = 182. The common polynomial is x⁴−26x³+182x²−250x+1, so M_X and M_Y share data. ∎

## Corollary 6 (Kreiss constants)
Let K(M) = sup_{|z|>1} (|z|−1)‖(z−M)^{-1}‖. By the Kreiss matrix theorem (Spijker's form), K ≤ P ≤ e n K. Hence in dimension 3, sharing data implies K(B) ≤ P(B) ≤ 267H·P(A) ≤ 267·3e·H·K(A). In Theorem 3, K(B) ≥ P(B)/(en) and K(A) ≤ P(A), so K(B)/K(A) → ∞ for every n ≥ 4. ∎

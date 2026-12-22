# Proofs

Notation: rows a_j. G_S = Σ_{j∈S} a_j a_jᵀ, G = G_[m], S' = complement of S. λmin of an empty sum is 0.

**Lipschitz constants.** U² = λmax(G). With u=x+y, v=x−y, ‖|Ax|−|Ay|‖² = Σ_j min(|a_j·u|²,|a_j·v|²) = min_S(uᵀG_S u + vᵀG_S' v), and dist(x,y)=min(|u|,|v|). Hence
L² = min_S [λmin(G_S)+λmin(G_S')].  (1)
S is *active* if it attains (1). For a tight frame with G=I: λmin(G_S') = 1−λmax(G_S), and a unit min-eigenvector of G_S' is a max-eigenvector of G_S. For m≥2d−1 the optimal L²/U² is positive.

## Lemma 1 (equality in whitening)
Let A be optimal with λmax(G)=1, V the eigenspace of G for eigenvalue 1, and B=AG^{-1/2}, so BᵀB=I. Then B is optimal with L_B²=L_A²=t. For every S active for B, each unit min-eigenvector of B_SᵀB_S or B_S'ᵀB_S' **with nonzero eigenvalue** lies in V.

Proof. Let x,z be unit min-eigenvectors for S,S', eigenvalues α,β. With p=G^{-1/2}x, q=G^{-1/2}z we have |p|,|q|≥1, with equality iff x∈V, resp. z∈V. Also ‖A_S p‖²=α and ‖A_S' q‖²=β. So L_A² ≤ α/|p|²+β/|q|² ≤ α+β = L_B². This holds for the active S of B, so L_A² ≤ L_B²; optimality of A forces equality throughout, so α=0 or x∈V, and β=0 or z∈V. ∎

Consequence: if the min-eigenvectors with nonzero eigenvalue, over active S, span R^d for every optimal tight frame, then every optimal frame is tight.

## Theorem 1: d=2, all m≥3
Suppose A is optimal, not tight, λmax(G)=1. Then V is a line, say V=Re1. Take B, t as in Lemma 1; t>0, and t<1 because a partition {j} with a nonzero row has value 1−|b_j|².

Let S be active, with x a min-eigenvector and z a max-eigenvector of B_SᵀB_S; choose them orthogonal. They are not both in V, so one of the two min-eigenvalues is 0. Swap S and S' if needed so that λmin(B_SᵀB_S)=0. Then the other is t>0, so z=±e1 and x=±e2. Rows in S are therefore multiples of e1, with total squared mass 1−t.

Let E be all rows that are multiples of e1. If E had a nonzero row outside S, its mass e would exceed 1−t, and partition E would have value at most 0+(1−e) < t, a contradiction. So up to zero rows S=E: there is one active partition, {E,E'}, with B_E'ᵀB_E' = diag(t,1).

Multiply the rows in E by 1−η. The Gram matrix becomes diag(1−δ,1), δ=(2η−η²)(1−t). Re-whiten by diag((1−δ)^{-1/2},1). The value of E is now t/(1−δ) > t. All other partitions had values above t and stay above t for small η, by continuity. The new tight frame has L²>t, contradicting optimality. ∎

## Pair bound
Let B be m×d, BᵀB=I, P=BBᵀ, r_i=P_ii. For a pair S={i,j} and d≥3, λmin(G_S)=0, so
t ≤ 1−λmax(P_SS).  (2)

**General bound.** Let μ be the largest λmax(P_SS) over pairs. Then μ≥r_i and (μ−r_i)(μ−r_j) ≥ P_ij². Sum over ordered pairs i≠j, using ΣP_ij²=d−Σr_i² and Σr_i=d:
(mμ−d)² − mμ² + 2dμ ≥ d, and since μ≥d/m, μ ≥ d/m + √(d(m−d)/(m²(m−1))).  (3)
Equality requires (μ−r_i)(μ−r_j)=P_ij² for every pair.

## Theorem 2: d=3, m=6
(3) gives μ ≥ 1/2+1/(2√5), so t ≤ t6 = 1/2−1/(2√5). The icosahedral frame P=I/2+C/(2√5), C the order-6 conference matrix, attains t6 (all partitions checked exactly). So t6 is optimal and β²=1/t6=(5+√5)/2.

Let B be any optimal tight frame. Equality holds in (2),(3) for all pairs, so all 15 pairs are active, μ=1−t6 and P_ij=σ_ij√(q_i q_j), q_i=μ−r_i. If q_i=0, row i of P is zero off the diagonal, and P²=P gives μ∈{0,1}, false. So q_i>0. The top eigenvector of G_{ij}, which is the min-eigenvector of G_S' with eigenvalue t6>0, is proportional to σ_ij e_i+e_j, with e_i=b_i/√q_i.
Suppose all of these lie in a proper subspace V, and work modulo V: e_j=−σ_ij e_i. For a triple, (σ_ijσ_jk+σ_ik)e_i=0. If some triple has σ_ijσ_jkσ_ik=+1, then e_i=0 mod V, hence every e_j=0 mod V, contradicting rank 3. If every triple has product −1, changing row signs makes every σ_ij=−1, so P=μI−vvᵀ with v_i=√q_i. That has eigenvalue μ∉{0,1}, impossible for a projection. So the eigenvectors span R³, and Lemma 1 finishes the proof of tightness.

**Uniqueness.** Put Q=Σq_j. The diagonal of P²=P reads r_i = r_i² + q_i(Q−q_i). With r_i=μ−q_i this becomes q_i(Q−2μ+1)=μ(1−μ)>0, so all q_i are equal. Hence r_i=1/2, |P_ij|=1/(2√5), and P=I/2+C/(2√5) with C symmetric, zero diagonal, ±1 elsewhere, C²=5I. Change row signs so that row 0 of C is +1 off the diagonal. Orthogonality of row 0 to the other rows makes each of them contain two +1 and two −1 among the remaining columns, so the +1 entries form a 2-regular graph on 5 vertices, which is a 5-cycle. So C, and the frame up to scaling, rotation, order and row signs, is unique. ∎

## Planar pair lemma (contains the bound used in Theorem 3)
For any m≥3 vectors c_i in R² with Σ|c_i|²=E, some pair has λmin of its 2×2 Gram matrix ≤ (E/m)(1−cos(π/m)). Equality holds iff, up to rotation, order and signs, the c_i are m adjacent vertices of a regular 2m-gon. (Equality statement for E>0; if E=0 all vectors vanish. If the minimum over pairs is 0 and E>0 the inequality is strict, so the argument below may assume it positive.)
Proof: the argument in Theorem 3 with 5 replaced by m and 2 by E. Σw_i=0 is not needed: if a gap θ_i>π then θ_i/2 ≥ arccos(·) holds trivially.
Liu (Oper. Matrices 18 (2024) 273–293, Theorem 2.7) proves the case |c_i|≤1 for n≥4, with σ_min ≤ √2 sin(π/2n), i.e. σ_min² ≤ 1−cos(π/n), and the same equality case. That follows from this lemma because then E≤n. Here only the total E is fixed.

## Theorem 3: d=3, m=5
Let B be an optimal tight frame, t=L². Let P^c=I−P, a rank-2 projection, P^c=(c_i·c_j) with c_i∈R². For a pair S, 1−λmax(P_SS)=λmin(P^c_SS), so t≤λmin(P^c_SS). Write c_i=√r_i(cos φ_i, sin φ_i) and let w_i be the planar vector of length r_i and angle 2φ_i. Then Σr_i=2, Σw_i=0 and λmin(P^c_SS)=½(r_i+r_j−|w_i+w_j|).

Every r_i≥t>0. Order the w_i by angle, with consecutive gaps θ_i, Σθ_i=2π. Since Σw_i=0, each θ_i≤π. Put p_i=1−t/r_i∈[0,1). The condition t≤½(r_i+r_{i+1}−|w_i+w_{i+1}|) is equivalent to cos²(θ_i/2) ≤ p_i p_{i+1}, so θ_i/2 ≥ arccos√(p_i p_{i+1}).

g(u)=arccos(e^u) is concave on u≤0, so arccos√(p_i p_{i+1}) ≥ ½(arccos p_i+arccos p_{i+1}) (p=0 by continuity). h(r)=arccos(1−t/r) has h'(r)=−t/(r√(2tr−t²)), which increases, so h is strictly convex on r≥t. Hence
π = Σθ_i/2 ≥ Σh(r_i) ≥ 5h(2/5) = 5 arccos(1−5t/2),
so t ≤ (2/5)(1−cos 36°) = (3−√5)/10 = t5.

Equality forces all r_i=2/5 and all θ_i=72°, so P is determined up to order and row signs, and B up to rotation. This frame attains t5 (all partitions checked exactly), so it is the unique optimal tight frame, and β=1/√t5=(5+√5)/2.

Its five adjacent pairs are active. With φ_i=36°i, their eigenvectors are b_i−b_{i+1} for i=0..3 and b_4+b_0. A vector w orthogonal to all of them has b_0·w=…=b_4·w=−b_0·w, so w=0. They span R³, and Lemma 1 finishes the proof. ∎


## What is a short corollary of published results
- **m=6, equal-norm tight frames.** Holmes and Paulsen, as quoted in Bodmann and Paulsen (arXiv:math/0406134, Section on erasures): if an equiangular (n,k) frame exists, the smallest possible max ‖V*DV‖ over two erasures *among uniform frames* is k/n+√(k(n−k)/(n²(n−1))). At (6,3) this is 1/2+1/(2√5), so by (2) t≤t6. Bound (3) removes the equal-norm restriction.
- **m=5, equal-norm tight frames.** The complement I−P has 5 rows in R² of squared norm 2/5. Liu's Theorem 2.7 scaled by 2/5 gives t≤(2/5)(1−cos 36°)=t5. The planar pair lemma removes the equal-norm restriction.
- **d=2.** Lemma lowerBound of arXiv:2510.04099 with U²=λmax gives L²/U² ≤ c_m·(1+λmin/λmax)/2, c_m=1−1/(m sin(π/2m)). It excludes non-tight optima only where the minimum equals c_m^(-1/2), i.e. where m has an odd factor.


# Part II. Bounds for every design

Convention: d≥2 and β=+∞ when L=0 (including A=0).

β² = U²/L². Write ‖A‖ for the operator norm (so U=‖A‖, real and complex) and ‖A‖_F²=Σ|a_j|² ≤ d‖A‖². For unit u,v with x=(u+v)/2, y=(u−v)/2, the first paragraph of this file gives, in the real case,
L² ≤ Σ_j min(|a_j·u|²,|a_j·v|²).  (4)
All results below choose u orthogonal to one set of rows and v to another.

## Lemma 2 (low-energy plane)
Let d≥2 and rank A ≥ d−2. Some set R of d−2 rows spans d−2 dimensions and its orthogonal plane K has Σ_j|Π_K a_j|² ≤ 2‖A‖_F²/d.
Proof. Let vol²(R)=det(A_R A_Rᵀ). For j∉R, vol²(R)|Π_K a_j|²=vol²(R∪j), and for j∈R the projection is 0. Each (d−1)-set arises d−1 times, so by Cauchy–Binet
Σ_R vol²(R) Σ_j|Π_K a_j|² = (d−1)e_{d−1}(λ), Σ_R vol²(R)=e_{d−2}(λ), λ the eigenvalues of AᵀA.
Put p_k=e_k/C(d,k). Newton's inequalities make p_{k+1}/p_k nonincreasing, so (d−1)e_{d−1}/e_{d−2}=2p_{d−1}/p_{d−2} ≤ 2p_1=2‖A‖_F²/d. The vol²-weighted mean is at most this, hence some R is. ∎

## Theorem 4 (all d≥2, m≥2d−1, every real A)
L² ≤ (π²/2)·(m−2d+2)²(m−2d+3)/(m−d+2)³ · ‖A‖_F²/d, hence
**β² ≥ (2/π²)(m−d+2)³ / [(m−2d+2)²(m−2d+3)].**
Proof. If rank A<d−2 then L=0. Otherwise take R, K from Lemma 2, n=m−d+2, e=m−2d+1. The n rows outside R project to K as planar vectors y_j with Σ|y_j|² ≤ E=2‖A‖_F²/d. Order their directions mod π (any direction for zero vectors); the n cyclic gaps sum to π. For each of the n windows W of e+2 consecutive vectors (e+2 ≤ n since d≥1) let E_W be its energy and θ_W its angular width. Each vector lies in e+2 windows and each gap in e+1, so the average energy is at most (e+2)E/n and the average width is (e+1)π/n. By AM–GM, min_W E_Wθ_W² ≤ (ΠE_W)^{1/n}(Πθ_W)^{2/n} ≤ ((e+2)E/n)((e+1)π/n)². For that W take the unit u∈K orthogonal to the middle direction. Then Σ_{j∈W}|y_j·u|² ≤ E_W sin²(θ_W/2) ≤ E_Wθ_W²/4. The rows outside R∪W number n−(e+2)=d−1, so a unit v is orthogonal to them all. In (4), rows in R give 0 through u, rows outside R∪W give 0 through v, rows in W give at most |a_j·u|². So L² ≤ π²(e+1)²(e+2)E/(4n³). ∎

**Corollary (extra rows must grow in proportion to d).** β ≤ B forces m−2d+3 ≥ (2/(π²B²))^{1/3}(m−d+2). So along any designs with m=2d+o(d), β→∞. Conversely Gaussian designs with m/d fixed above 2 have β bounded independently of d with probability tending to 1 (Bandeira, Cahill, Mixon, Nelson, arXiv:1302.4618, strong complement property for R=N/M>2).

## Theorem 5 (m=2d−1)
For full-spark A, L=ω(A)=min_{|T|=d}σ_min(A_T) (known). For every M×d matrix, M≥d≥2,
min_{|T|=d}σ_min²(A_T) ≤ (2‖A‖_F²/(d·n))(1−cos(π/n)), n=M−d+2.  (5)
Proof. With R,K as above, apply the planar pair lemma to the n≥2 projected vectors (n=2: λmin ≤ half the trace). For the pair {i,j} found, T=R∪{i,j} and unit x∈K, |A_T x|² is the value of the pair's form, so λmin(A_TᵀA_T) is at most the pair's. ∎
Two consequences at m=2d−1.
(a) If all rows have length ≤ρ then ‖A‖_F² ≤ (2d−1)ρ² and **ω(A) < √2 π ρ (d+1)^{-3/2}**. Balan and Wang conjectured ω(A) ≤ Cρb^d with b<1 for every full-spark A; this is a power-law bound in their normalisation, not their rate. They already report the order ρd^{-3/2} in Section 5 of the same paper (ACHA 2015); only the explicit constant and the general submatrix bound (5) are added here. (5) is for real matrices; its complex version is false.
(b) For d≥3, **β² ≥ [(2/(d+2))(1−cos(π/(d+2)))]^{-1}**, so β ≥ (d+2)^{3/2}/π, with equality in the first bound at d=3 (Theorem 3). Proof: whitening does not raise β, so let A be Parseval, P=AAᵀ, and let C be an (2d−1)×(d−1) Parseval frame with CCᵀ=I−P. For |T|=d and T' its complement, λmin(P_TT)=1−λmax(C_TᵀC_T)=λmin(C_T'ᵀC_T'). Apply (5) to C with d−1≥2 columns: ‖C‖_F²=d−1, n=d+2. ∎

## Theorem 6 (every size, real)
Let X_k be k times the squared first coordinate of a uniform unit vector in R^k, X_k' an independent copy, κ_k=E min(X_k,X_k'). Then κ_1=1, κ_2=1−4/π², κ_3=1/2, κ_k→1−2/π. For 1≤k≤d with m≥2d−2k,
**1/β² ≤ κ_k (m−2d+2k)/(m−d+k).**
Proof. Scale ‖A‖=1. Let (R1,R2) be a uniformly random ordered pair of disjoint (d−k)-sets of rows, K_i a k-dimensional subspace orthogonal to R_i chosen as a function of R_i only, and u∈K1, v∈K2 independent uniform unit vectors. With ρ_j²=|Π_1a_j|²/k, σ_j²=|Π_2a_j|²/k, the pair (|a_j·u|²,|a_j·v|²) is distributed as (ρ_j²X_k,σ_j²X_k'). The function (a,b)→E min(aX_k,bX_k') is concave, symmetric and homogeneous, so it is at most κ_k(a+b)/2. Rows in R1∪R2 contribute 0 to (4). Σ_jρ_j²=tr(Π_1AᵀA)/k ≤ 1, all carried by the m−d+k rows outside R1; given R1, R2 is uniform among those, so the expected ρ-energy outside R1∪R2 is at most 1−(d−k)/(m−d+k)=(m−2d+2k)/(m−d+k). The same holds for σ by symmetry. ∎
Taking k→∞, k/d→0 with m/d→c>2: **liminf β² ≥ (π/(π−2))·(c−1)/(c−2)**. The first factor is the constant floor of arXiv:2404.07515; the second is the price of finite m/d.

## Theorem 7 (sharper for c below about 9)
Let h~N(0,1), q=(c−2)/(c−1), z=Φ^{-1}((1+q)/2), T=E[h²;|h|≤z]=q−2zφ(z), g(T)=E min(T,h²). For m/d→c>2, uniformly over all real designs, **limsup 1/β² ≤ g(T)**.
Proof. ‖A‖=1, k→∞, k/d→0. Fix any d−k rows R1, a k-dimensional K1 orthogonal to them with projection Π, N=m−d+k. Let g be standard Gaussian in R^d, u=Πg/|Πg|, y_j=|a_j·Πg|²/k, and let R2 be the d−k rows outside R1 with largest y_j. The sum of the N−(d−k) smallest y_j equals max_{τ≥0}[Σmin(y_j,τ)−(d−k)τ]. Put w=Nτ, f_w(g)=Σ_{j∉R1}min(y_j,w/N).
(i) Jensen (concavity in |Πa_j|²/k, whose sum is ≤1): E f_w ≤ E min(h²,w).
(ii) |∇f_w| ≤ 2|Πg|/k because ‖A‖=1, so by the Gaussian Poincaré inequality Var f_w ≤ 4/k.
(iii) f_w is nondecreasing and 1-Lipschitz in w, and f_w ≤ |Πg|²/k → 1, so with (d−k)/N→1−q>0 only a bounded range of w matters. A finite grid and Chebyshev give, with probability →1, leftover sum ≤ max_w[E min(h²,w)−(1−q)w]+o(1)=T+o(1), the maximum being at P(h²>w)=1−q.
(iv) |Πg|²/k→1 in probability, so the same holds for |a_j·u|². Fix such a u.
Now take K2 of dimension k orthogonal to R2 and v uniform on its unit sphere; |a_j·v|²~σ_j²X_k, Σσ_j² ≤ 1. Only rows outside R1∪R2 contribute to (4), and min(a,b)+min(a',b') ≤ min(a+a',b+b'), so E_v Σ_j min(|a_j·u|²,σ_j²X_k) ≤ E min(T+o(1),X_k) → g(T). All error terms depend on k, d, m only. ∎
As c→2, T~(π/6)(c−2)³ and g(T)~T, so the bound gives β ≳ (6/π)^{1/2}(c−2)^{-3/2}, the same power as Theorem 4.

| m/d | 2.25 | 2.5 | 3 | 4 | 5 | 6 | 10 | 50 |
|---|---|---|---|---|---|---|---|---|
| liminf β at least (large d, best of Theorems 6 and 7, rounded down) | 15.6 | 7.33 | 4.04 | 2.65 | 2.22 | 2.02 | 1.75 | 1.67 |

Large-d necessary m/d (limits, approximate; not finite-size requirements): β≤4: 3.01; β≤3: 3.58; β≤2: 6.18; within 1% of the floor 1.659: 51.8.

## Theorem 8 (complex)
Let ζ,ζ' be independent first coordinates of uniform unit vectors in C^k and κ^C_k=1−(k/2)E|ζ²−ζ'²| → 1−π/4. For 1≤k≤d, m≥2d−2k, every complex A:
**1/β² ≤ κ^C_k (m−2d+2k)/(m−d+k) / (1−1/√(2k)).** Hence for m/d→c>2, liminf β² ≥ (4/(4−π))(c−1)/(c−2); at m=4d this is β ≥ 2.64 against the constant floor 2.159.
Proof. Same random choice, x=(u+v)/2, y=(u−v)/2, p=⟨a_j,u⟩, q=⟨a_j,v⟩. Then (|⟨a_j,x⟩|−|⟨a_j,y⟩|)²=(|p|²+|q|²)/2−|p²−q²|/2, which is 0 if p=0 or q=0. With p=ρζ, q=σζ' the mean F(ρ²,σ²) is concave (|ρ²ζ²−σ²ζ'²| is the modulus of a linear function of (ρ²,σ²)), symmetric and homogeneous, so F ≤ (κ^C_k/k)(ρ²+σ²)/2, and the count of Theorem 6 applies. For the distance: min_θ|x−e^{iθ}y|²=|x|²+|y|²−2|⟨x,y⟩|=1−|Im⟨u,v⟩|, and E|⟨u,v⟩|²=tr(Π_1Π_2)/k² ≤ 1/k. Multiplying v by a random phase shows E(Im⟨u,v⟩)² ≤ 1/(2k). If L²·dist² ≤ Σ_j(...)² for all pairs then it holds after taking expectations. ∎
This is weaker than the real result relative to its threshold: it diverges at m=2d, while complex injectivity needs about 4d rows.


# Review of Part II
Referee GPT-6.2 Sol (high): inequality (4), Lemma 2 and Theorems 4-8 PROVED. Its corrections (average energy, rounding, limit wording, Balan-Wang credit, L=0 convention) are entered above. The Gaussian figure is statistical: 37 of 40 draws at (150, 50) had a certified witness of at least 9.98.

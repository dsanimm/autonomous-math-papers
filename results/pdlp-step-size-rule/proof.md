# Setting

min over x, max over y of Φ(x,y) = g(x) − yᵀAx − h(y), with g, h proper closed convex, A ≠ 0, a = ‖A‖₂. For an LP, g(x) = cᵀx + indicator of the variable bounds and h is the usual support-type function of the constraint bounds.
Fix ω > 0, ‖(x,y)‖² := ω|x|² + |y|²/ω (|·| Euclidean). A trial with step η from z = (x,y) computes

x⁺ = prox_{(η/ω)g}(x + (η/ω)Aᵀy),  y⁺ = prox_{ηω h}(y − ηωA(2x⁺ − x)).  (1)

**The rule.** Trials are numbered i = 1,2,… Trial i uses step e_i. With Δ = z⁺ − z and I = −2Δ_yᵀAΔ_x (OR-Tools) or I = 2|Δ_yᵀAΔ_x| (FirstOrderLp.jl, cuPDLP.jl), let ē_i = ‖Δ‖²/I if I > 0 and ē_i = ∞ otherwise. The trial is accepted (z ← z⁺) iff e_i ≤ ē_i. In both cases
e_{i+1} = min{(1 − ε_i) ē_i, (1 + δ_i) e_i}, ε_i = (i+1)^{−p}, δ_i = (i+1)^{−q}.
PDLP uses p = 0.3, q = 0.6. We assume 0 < p ≤ 1, 0 < q < 1, e_1 > 0. (If Δ = 0 then z is a saddle point and the method stops.)
Let η_j (j = 0,…,K−1) be the accepted steps, z_{j+1} the point accepted with η_j, s_j = 1/η_j, and
S = max{1/e_1, a/(1 − 2^{−p})}.

# Theorem

Let w = (u,v), R_K(w) = max_{0≤j≤K} ‖z_j − w‖, and z̄_K = (x̄,ȳ) = (1/K) Σ_{j=1}^K z_j. For all K ≥ 1,

Φ(x̄,v) − Φ(u,ȳ) ≤ (S R_K(w)²/K) · (2 + K^{1−q}/(2(1−q))).  (2)

For p = 0.3, q = 0.6 the bracket is 2 + 1.25K^{0.4}. Hence:
(a) if dom g and dom h are bounded with diameter D in ‖·‖ and z_0 lies in the domain, the gap over the whole domain is at most S D²(2/K + 1.25K^{−0.6});
(b) if the iterates are bounded, every limit point of z̄_K is a saddle point, and the same holds for the η-weighted average that PDLP forms;
(c) if for some w the left side of (2) does not have limsup ≤ 0, then R_K(w) is not o(K^{0.3});
(d) with restarts and changes of ω between restarts, (2) holds for each epoch with K the epoch length, z_0 the epoch's start, R_K taken inside the epoch, and that epoch's ω.

# Proof

**Step 1 (one step).** For η > 0 define the quadratic form W_η(d) = ‖d‖²/η + 2d_yᵀAd_x, with symmetric bilinear form
B_η(d,e) = (ω/η)d_xᵀe_x + d_yᵀe_y/(ηω) + d_yᵀAe_x + e_yᵀAd_x. It may be indefinite. By (1),
(ω/η)(x − x⁺) + Aᵀy ∈ ∂g(x⁺) and (y − y⁺)/(ηω) − A(2x⁺ − x) ∈ ∂h(y⁺). The two subgradient inequalities at u and v give

Φ(x⁺,v) − Φ(u,y⁺) = g(x⁺) − g(u) + h(y⁺) − h(v) − vᵀAx⁺ + y⁺ᵀAu
≤ (ω/η)(x−x⁺)ᵀ(x⁺−u) + (y−y⁺)ᵀ(y⁺−v)/(ηω) + C,
C = yᵀA(x⁺−u) − (y⁺−v)ᵀA(2x⁺−x) − vᵀAx⁺ + y⁺ᵀAu.
Write 2x⁺ − x = x⁺ + (x⁺ − x). Then C = yᵀA(x⁺−u) − y⁺ᵀAx⁺ + y⁺ᵀAu − (y⁺−v)ᵀA(x⁺−x) = (y−y⁺)ᵀA(x⁺−u) + (y⁺−v)ᵀA(x−x⁺).
So the right side is B_η(z − z⁺, z⁺ − w). The identity 2B(r−s, s−t) = B(r−t,r−t) − B(s−t,s−t) − B(r−s,r−s), valid for any symmetric form, gives

2[Φ(x⁺,v) − Φ(u,y⁺)] ≤ W_η(z − w) − W_η(z⁺ − w) − W_η(z⁺ − z).  (3)

**Step 2 (acceptance).** On an accepted trial ‖Δ‖² ≥ ηI when I > 0, and I ≥ −2Δ_yᵀAΔ_x under either convention, so W_η(Δ) = (‖Δ‖² + 2ηΔ_yᵀAΔ_x)/η ≥ 0. This also holds when I ≤ 0. The last term of (3) can be dropped.

**Step 3 (bounds on 1/e_i).** 2|d_yᵀAd_x| ≤ 2a|d_x||d_y| ≤ a‖d‖². Hence 1/ē_i ≤ a. As 1/e_{i+1} = max{(1/ē_i)/(1−ε_i), (1/e_i)/(1+δ_i)} and ε_i ≤ 2^{−p}, induction gives 1/e_i ≤ S for all i. Also a ≤ S.
Every trial with e_i ≤ 1/a is accepted. A rejected trial has e_{i+1} ≤ (1−ε_i)ē_i < (1−ε_i)e_i, and Σε_i = ∞, so each run of rejections is finite.

**Step 4 (decrease of 1/e_i).** By Step 3, 1/e_i increases on rejected trials. On an accepted trial it decreases by at most (1/e_i)·δ_i/(1+δ_i) ≤ Sδ_i. The j-th accepted trial (j = 1,2,…) has index i ≥ j, so its δ_i ≤ (j+1)^{−q}. Therefore the total decrease N of 1/e between the accepted steps η_0 and η_{K−1} satisfies
N ≤ S Σ_{j=1}^{K−1}(j+1)^{−q} ≤ S∫_1^K t^{−q}dt ≤ S K^{1−q}/(1−q).
Increase minus decrease equals s_{K−1} − s_0, so Σ_{j=1}^{K−1}(s_j − s_{j−1})₊ ≤ s_{K−1} − s_0 + N.

**Step 5 (telescoping).** The coupling term 2d_yᵀAd_x of W_η does not depend on η, so W_{η_j}(d) − W_{η_{j−1}}(d) = (s_j − s_{j−1})‖d‖². Sum (3) over j = 0,…,K−1 and write R = R_K(w):
2Σ_j[Φ(x_{j+1},v) − Φ(u,y_{j+1})] ≤ W_{η_0}(z_0−w) − W_{η_{K−1}}(z_K−w) + R²Σ_{j≥1}(s_j − s_{j−1})₊
≤ (s_0 + a)R² + aR² + (s_{K−1} − s_0 + N)R² ≤ (3S + N)R²,
using −W_η(d) ≤ a‖d‖², a ≤ S and s_{K−1} ≤ S. Divide by 2K and use convexity of Φ(·,v) and −Φ(u,·): the gap is at most (SR²/K)(3/2 + K^{1−q}/(2(1−q))), which implies (2). ∎

**(a), (c)** are immediate from (2). **(d)**: Steps 1–5 use only z_0, constant ω within the sum, 1/e ≤ S (Step 3 does not involve ω) and "the j-th accepted trial has index ≥ j", which remains true for trials counted from the start of the whole run.

**(b)** Uniform average: for fixed w the right side of (2) tends to 0. If z̄_K → ẑ along a subsequence, lower semicontinuity of g and h gives Φ(x̂,v) ≤ Φ(u,ŷ) for all u ∈ dom g, v ∈ dom h, i.e. ẑ is a saddle point.
η-weighted average: let V_η = ηW_η, T = Σ_{j<K}η_j. Multiply (3) by η_j and sum. As V_η(d) − V_{η'}(d) = 2(η−η')d_yᵀAd_x,
2Σ_jη_j·gap_j ≤ V_{η_0}(z_0−w) − V_{η_{K−1}}(z_K−w) + aR²Σ_{j≥1}|η_j−η_{j−1}|.
e_i can increase only on accepted trials, by at most δ_ie_i. With U = Σ_{j=1}^{K−1}(j+1)^{−q}η_{j−1} we get η_{K−1} ≤ η_0 + U and total variation ≤ 2U + η_0. The right side is at most R²(1 + 3aη_0 + 3aU). Since η_j ≥ 1/S, T → ∞. For any J, U ≤ Σ_{j≤J}(j+1)^{−q}η_{j−1} + (J+1)^{−q}T, so U/T → 0, and the weighted gap tends to 0 for bounded R. Conclude as before. ∎

(For q > 1 the sum in Step 4 is at most 1/(q−1) and the bound becomes O(1/K).)

# Why boundedness is assumed: a certified example

LP: minimise 0 subject to 3x₂+4x₃ = 0, −90x₁−22x₃ = 0, −20x₁−x₃ = 0, x₁ ≥ 0. ω = 1, e_1 = 1/90 (OR-Tools' initial value 1/max|a_ij|), x_0 = (0,−1,−1), y_0 = (0,−1,1), OR-Tools sign convention.
`verify.py --full` runs the rule in interval arithmetic (5600 bits) and aborts if any projection, acceptance test or minimum cannot be decided. It certifies max(|x|_∞,|y|_∞) ≥ 10³⁰ at the trial recorded in notes.md, while |Ax|_∞ > 0.2 at every accepted iterate up to then.
So R_K in (2) cannot be replaced by a moderate multiple of the initial distance to a solution. For a constant step η < 1/a, W_η is positive definite and non-increasing along the iterates, which gives ‖z_k − z*‖² ≤ ((1+ηa)/(1−ηa))‖z_0 − z*‖². The example is finite-time growth; it does not show divergence as K → ∞.

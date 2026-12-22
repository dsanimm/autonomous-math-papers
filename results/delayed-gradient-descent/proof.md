# Exact stepsize range of gradient descent with a fixed delay

**Setting.** τ ≥ 1 integer, η > 0, f: ℝᵈ → ℝ differentiable, ‖∇f(x)−∇f(y)‖ ≤ L‖x−y‖, L > 0, f* = inf f > −∞. Write g_k = ∇f(x_k), h = ηL,
θ₀ = π/(4τ+2), s₀ = sin θ₀, **h\* = 2s₀**, ω₀ = 2θ₀ = π/(2τ+1), **v = τ/(4s₀) = τ/(2h\*)**, Δ = f(x₀) − f*.

General recursion (R): x₀ and vectors γ_{−τ},…,γ_{−1} are arbitrary, u_j = g_j for j ≥ 0, u_j = γ_j for j < 0, and
x_{k+1} = x_k − ηu_{k−τ}, k ≥ 0. The method in the claim ("idle start") is (R) with γ = 0. Starting instead with repeated steps −η∇f(x₀) is γ_j = ∇f(x₀).

**Theorem.**
(a) If 0 < h < h\*, every trajectory of (R) has Σ‖g_k‖² < ∞. With idle start, r = h/h\*,
Σ_{k≥0}‖g_k‖² ≤ [2(1+τr)/(1+τ+τr)] · Δ/(η(h\*−h)).
(b) If h ≥ h\*, then for f(x) = Lx²/2 on ℝ, idle start and any x₀ ≠ 0, Σ‖g_k‖² = ∞ and x_k does not tend to 0; if h > h\*, x_k is unbounded.
(c) If also ‖∇f(x)‖² ≥ 2μ(f(x)−f\*) with μ > 0, then for 0 < h < h\* both f(x_k)−f\* and ‖x_k − x̄‖ tend to 0 geometrically for some minimiser x̄.

## Lemma 1 (trigonometric inequality)
F(ω) = cos τω − s₀ + (τ/s₀)(sin²(ω/2) − s₀²) ≥ 0 for all real ω, with F(ω₀) = 0. For τ = 1, F ≡ 0.

*Proof.* F is even and 2π-periodic; take ω ∈ [0,π]. Since τω₀ = π/2 − ω₀/2 = π/2 − θ₀, cos τω₀ = sin θ₀ = s₀, so F(ω₀) = 0.
If τ = 1, s₀ = 1/2 and F = cos ω − 1/2 + 2 sin²(ω/2) − 1/2 = 0.
Let τ ≥ 2. For ω ∈ (0,π),
F′(ω) = −τ sin τω + (τ/(2s₀)) sin ω = (τ sin ω/(2s₀)) [1 − 2s₀ q(ω)], q(ω) = sin τω / sin ω.
The sign of q′ is that of p(ω) = τ cos τω sin ω − sin τω cos ω. Here p(0) = 0 and p′(ω) = (1−τ²) sin τω sin ω < 0 on (0,π/τ), so q is strictly decreasing on (0,π/τ). Also sin τω₀ = cos θ₀ and sin ω₀ = 2s₀cos θ₀, so q(ω₀) = 1/(2s₀). As ω₀ < π/τ, F′ ≤ 0 on (0,ω₀] and F′ ≥ 0 on [ω₀,π/τ]. Hence F ≥ F(ω₀) = 0 on [0,π/τ].
On [π/τ,π]: sin(ω/2) ≥ sin(π/(2τ)) ≥ sin 2θ₀ = 2s₀cos θ₀, because 2θ₀ = π/(2τ+1) ≤ π/(2τ) ≤ π/2. So
F ≥ −1 − s₀ + τs₀(4cos²θ₀ − 1).
For τ ≥ 2: θ₀ ≤ π/10, s₀ ≤ 0.3091, cos²θ₀ ≥ 0.9045. Next, κ = τs₀ is increasing in τ: with y = θ₀, τ = π/(4y) − 1/2, κ = (π/4)(sin y)/y − (sin y)/2, and both terms decrease in y ∈ (0,π/2). So κ ≥ 2 sin(π/10) ≥ 0.618 and F ≥ −1.3091 + 0.618·2.618 > 0.3. ∎

Consequence. For 0 < h < h\* define
Φ_h(ω) = cos τω − h/2 − vh² + 4v sin²(ω/2).
Since 4v = τ/s₀ and vh\*² = τs₀, Φ_{h\*} = F. Hence
Φ_h(ω) = F(ω) + (h\*−h)/2 + v(h\*²−h²) ≥ **m(h)** := ((h\*−h)/2)·[1 + τ(1+h/h\*)] > 0. (1)

## Lemma 2 (a priori bound)
Let 0 < h < h\*, m = m(h), and let x_{k+1} = x_k − ηu_{k−τ} + ηε_k for k ≥ 0 with Σ‖ε_k‖² < ∞ and Σ_{k≥0}‖g_k‖² < ∞. Let G_k = g_k for k ≥ 0 and G_k = 0 for k < 0. Let ε̃_k = ε_k − γ_{k−τ} for 0 ≤ k < τ and ε̃_k = ε_k for k ≥ τ. Put a = (Σ‖G_k‖²)^{1/2}, b = (Σ‖ε̃_k‖²)^{1/2}. Then
m a² ≤ Δ/η + v‖g₀‖² + 4ab + 1.3b². (2)
If b = 0, m a² ≤ (1+τh/h\*)Δ/η. (3)

*Proof.* Let a_k = (x_{k+1}−x_k)/η = −G_{k−τ} + ε̃_k (k ≥ 0), a square-summable sequence. The descent inequality f(x_{k+1}) ≤ f(x_k) + η⟨g_k,a_k⟩ + (Lη²/2)‖a_k‖², summed over k < n with f(x_n) ≥ f\* and n → ∞, gives
0 ≤ Δ/η + Σ⟨g_k,a_k⟩ + (h/2)Σ‖a_k‖².
Lipschitz continuity gives ‖g_{k+1}−g_k‖ ≤ h‖a_k‖ for k ≥ 0. Including the jump from G_{−1} = 0 to G₀ = g₀,
0 ≤ ‖g₀‖² + h²Σ‖a_k‖² − Σ_{k∈ℤ}‖G_{k+1}−G_k‖².
Add v times the second to the first and insert a_k = −G_{k−τ}+ε̃_k:
Σ⟨G_k,G_{k−τ}⟩ − (h/2+vh²)a² + vΣ‖G_{k+1}−G_k‖²
≤ Δ/η + v‖g₀‖² + Σ⟨G_k,ε̃_k⟩ − (h+2vh²)Σ⟨G_{k−τ},ε̃_k⟩ + (h/2+vh²)b².
By Parseval the left side is (1/2π)∫_{−π}^{π} Φ_h(ω)‖Ĝ(ω)‖²dω ≥ m a², using (1) and |e^{iω}−1|² = 4 sin²(ω/2).
On the right, h ≤ h\* ≤ 1 (as θ₀ ≤ π/6), and vh² ≤ vh\*² = τ sin(π/(4τ+2)) < π/4. So 1+h+2vh² < 4 and h/2+vh² < 1.3. This is (2).
If b = 0, use ‖g₀‖² ≤ 2LΔ, valid because f\* ≤ f(x₀ − g₀/L) ≤ f(x₀) − ‖g₀‖²/(2L). Then Δ/η + v‖g₀‖² ≤ (Δ/η)(1+2vh) = (Δ/η)(1+τh/h\*). ∎

From 4ab ≤ (m/2)a² + (8/m)b², (2) implies
a² ≤ (2/m)(Δ/η + v‖g₀‖²) + (16/m² + 2.6/m)b². (4)

## Proof of (a)
Lemma 2 assumes summability. We remove that assumption. Call η *good* if Σ‖g_k‖² < ∞ for every x₀ and every γ.

*Step 1: η is good if h ≤ 1/(τ+1).* Then h + τ²h² < 1, since τ+1+τ² < (τ+1)². From descent and ⟨p,q⟩ = (‖p‖²+‖q‖²−‖p−q‖²)/2, for k ≥ τ,
f(x_{k+1}) − f(x_k) ≤ −(η/2)(1−h)‖u_{k−τ}‖² + (η/2)‖g_k − g_{k−τ}‖²,
‖g_k − g_{k−τ}‖² ≤ h²‖Σ_{i=1}^{τ}u_{k−τ−i}‖² ≤ h²τΣ_{i=1}^{τ}‖u_{k−τ−i}‖².
Sum over τ ≤ k < n. Each ‖u_j‖² occurs at most τ times in the double sum, so f\* ≤ f(x_n) ≤ const − (η/2)(1−h−τ²h²)Σ_{j=0}^{n−1−τ}‖g_j‖², the constant depending only on x₀ and γ. Let n → ∞.

*Step 2: continuation.* Fix a target stepsize with h̄ < h\*, and put m̄ = (h\*−h̄)/2, so m(h) ≥ m̄ for all h ≤ h̄. Choose ρ > 0 with 2(16/m̄²+2.6/m̄)ρ² ≤ 1/2. We show: if η is good, η′ = (1+ρ′)η with 0 ≤ ρ′ ≤ ρ, and η′L ≤ h̄, then η′ is good.
Let (x_k) be a trajectory of (R) with stepsize η′ and data x₀, γ. Fix n. Let (y_k) have the same data, stepsize η and perturbation ε_k = −ρ′u_{k−τ} for k < n, ε_k = 0 for k ≥ n, where u is formed from y. Then y_k = x_k for k ≤ n. From time n on, y follows (R) with the good stepsize η, so its gradients are square-summable and Lemma 2 applies to y. Here b ≤ (1+ρ)‖γ‖ + ρa, so b² ≤ 2(1+ρ)²‖γ‖² + 2ρ²a², and (4) gives a²/2 ≤ (2/m̄)(Δ/η+v‖g₀‖²) + 2(16/m̄²+2.6/m̄)(1+ρ)²‖γ‖². The right side does not depend on n, and Σ_{k≤n}‖∇f(x_k)‖² ≤ a². Let n → ∞.
Since ρ depends only on h̄ and τ, finitely many steps lead from 1/((τ+1)L) to h̄/L. So every h̄ < h\* is good.

*Step 3.* For idle start and no perturbation, b = 0, and (3) divided by m(h) is the stated bound. ∎

*Equality for τ = 1.* For f = Lx²/2 the descent and Lipschitz inequalities and ‖g₀‖² = 2LΔ are equalities, and F ≡ 0, so (3) is an equality.

## Proof of (b)
Take L = 1 after scaling (step h). With x_k = x₀ for k ≤ τ, the generating function X(z) = Σx_k z^{−k} is
X(z) = x₀ z^{τ+1}/P(z), P(z) = z^{τ+1} − z^τ + h.
As h ≠ 0, no zero of P is cancelled, so every zero of P is a pole of X. If Σx_k² < ∞, then X would be analytic in |z| > 1 and could not have a pole on |z| = 1 (Cauchy–Schwarz gives |X(z)| = O((|z|−1)^{−1/2}), a pole needs at least (|z|−1)^{−1}). So it suffices that P has a zero with |z| ≥ 1 when h ≥ h\*, and one with |z| > 1 when h > h\*. If x_k → 0, then X(z) = o((|z|−1)^{−1}), so a pole on |z| = 1 also excludes x_k → 0. If x_k is bounded, X is analytic in |z| > 1.
At h = h\*: with z = e^{iω₀}, z^τ(z−1) = 2i sin(ω₀/2)e^{i(τ+1/2)ω₀} = 2s₀·i·i = −h\*. So P(e^{iω₀}) = 0.
At any zero with |z| = 1, z^τ = −h/(z−1), and P′(z) = z^{τ−1}((τ+1)z−τ) ≠ 0. Hence d(log z)/dh = (z−1)/(h((τ+1)z−τ)), whose real part has the sign of Re[(z−1)((τ+1)z̄−τ)] = (2τ+1)(1−Re z) > 0 (z ≠ 1, since P(1) = h > 0). So zeros cross the unit circle only outwards as h grows. The zero e^{iω₀} moves outside for h slightly above h\* and never returns. ∎

## Proof of (c)
Apply (4) with ε = 0 from time n ≥ τ on: R_n := Σ_{k≥n}‖g_k‖² ≤ C(f(x_n)−f\* + Σ_{i=1}^{τ}‖g_{n−i}‖²), using ‖g_n‖² ≤ 2L(f(x_n)−f\*). As f(x_n)−f\* ≤ ‖g_n‖²/(2μ), R_n ≤ C′(R_{n−τ} − R_{n+1}). With R_{n+1} ≤ R_n this gives R_{n+1} ≤ (C′/(1+C′))R_{n−τ}, so R_n decays geometrically. So do ‖g_n‖², f(x_n)−f\* and ‖x_{n+1}−x_n‖. Hence x_n converges geometrically to a point x̄ with ∇f(x̄) = 0, a minimiser by the inequality. ∎

## Variable delay
x_{k+1} = x_k − ηw_k, w_k = ∇f(x_{k−τ_k}), 0 ≤ τ_k ≤ min(k,τ).
*Guarantee.* If h + τ²h² < 1 then Σ‖g_k‖² ≤ 2Δ/η. Indeed f(x_{k+1}) ≤ f(x_k) − (η/2)‖g_k‖² − (η/2)(1−h)‖w_k‖² + (η/2)‖g_k−w_k‖², and ‖g_k−w_k‖² ≤ h²τΣ_{1≤i≤min(τ,k)}‖w_{k−i}‖². Summing, the w terms have total coefficient at most −(η/2)(1−h−τ²h²) ≤ 0.
*The fixed-delay range fails.* Take f = x²/2, τ = 2, delays 0,1,2,2 repeated. From value x at the start of a cycle the iterates are (1−h)x, (1−2h)x, (1−3h)x, (1−3h−h(1−h))x = (1−4h+h²)x. The factor is below −1 for 2−√2 < h < 2+√2. At h = 3/5 it is −26/25, while h\* = 2 sin(π/10) = 0.618….

## Remark: what the simple argument gives
For fixed delay, keeping also −(η/2)‖g_k‖² in Step 1 yields summability for h + τ²h² < 2, i.e. about √2/τ. The published range in arXiv 2308.11984 comes from this type of estimate. The exact constant needs the second (consecutive-gradient) inequality and Lemma 1.

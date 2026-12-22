**Claim.** Gradient descent with a fixed delay τ ≥ 1 keeps x₀ = … = x_τ, then sets x_{k+1} = x_k − η∇f(x_{k−τ}). Let f be any function on ℝᵈ with L-Lipschitz gradient and finite infimum f*, convex or not. Put h = ηL, h* = 2 sin(π/(4τ+2)) ≈ π/(2τ) and r = h/h*.

- If 0 < h < h*, then Σ_{k≥0} ‖∇f(x_k)‖² ≤ C(f(x₀) − f*)/(η(h* − h)), with C = 2(1+τr)/(1+τ+τr) < 2.
- If h ≥ h*, the method fails on f = Lx²/2 whenever x₀ ≠ 0.

The exact stepsize limit for quadratics, classical since Levin and May (1976), holds for all smooth functions; nonconvexity does not reduce it. Under a Polyak–Łojasiewicz inequality, convergence is linear for all h < h*.

**Evidence.** Hand proof in `proof.md`. In 10,750 nonconvex runs, sum/bound never exceeded 1 beyond rounding. For τ = 1 the quadratic attains the bound.

**Closest work.** Choi, Choi and Seok (arXiv 2308.11984, Theorem 1.6) study this iteration under Polyak–Łojasiewicz, allowing h up to about 0.95/τ for large τ, and less when the Polyak–Łojasiewicz constant is close to L. Stich and Karimireddy (1909.05350, Theorem 16) use h ≤ 1/(10τ) or less for nonconvex f, with noise, bounding the gradient at a random iterate of a finite run. Refining the standard argument gives about 1.41/τ; the exact value is about 1.57/τ. Proof tools are standard.

**Main limitation.** The stated bound assumes a constant delay and exact gradients. For delays varying in {0,…,τ}, h + τ²h² < 1 suffices. The fixed-delay limit then fails: for τ = 2, h = 0.6 < h* ≈ 0.618 and delays cycling 0,1,2,2, x²/2 diverges (factor −1.04 per cycle).

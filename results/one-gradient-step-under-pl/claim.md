**Question.** Cortild and Ketels (arXiv 2612.26582, 16 Dec 2026) show that one gradient step on L-smooth functions satisfying the Polyak–Łojasiewicz (PL) inequality has the same exact worst-case factor as on μ-strongly convex functions, max{(1−γμ)²,(γL−1)²}, when γL ≤ 1 or γL ≥ 2−μ/L. For steps in between they leave tightness open, apart from a further range just below 2−μ/L (their Remark 3.3).

**Claim (L=1; smooth means 1-Lipschitz gradient; parts 2–4 need dimension at least two).**
1. In one dimension the strongly convex factor is exact for every step γ∈(0,2).
2. In dimension two or more it is not. For every fixed γ∈(1,2) and all sufficiently small μ, an explicit smooth PL function contracts strictly more slowly.
3. As μ→0 the worst factor is at least 1−κμ−o(μ), with κ = 2.826, 3.018, 3.152 at γ = 1.5, 1.7, 1.9. Strong convexity gives κ = 3, 3.4, 3.8; their Theorem 3.1 allows 2.25, 2.21, 2.09, and their Remark 3.3 can be worked out to 2.50, 2.56, 2.54.
4. Under PL, no constant step has a worst-case one-step factor below 1−3.373μ−o(μ). The best step for strongly convex functions gives 1−4μ+O(μ²).

**Evidence.** Parts 1 and 2 have hand proofs. Parts 3 and 4 also use spline certificates checked in exact rational arithmetic. An explicit function checked at μ=10⁻⁷, γ=1.9 has factor 0.99999967757 against 0.99999962000 for strong convexity.

**Scope.** The exact factor in the rest of the middle range remains open in dimension two or more. Results concern one step in objective gap; repeated steps may do better. No explicit threshold for "small μ" is proved.

**Closest prior work.** The paper above supplies the upper bound and the outer regimes. Hong and Ling (arXiv 2611.06713) solve relaxations, giving upper bounds only.

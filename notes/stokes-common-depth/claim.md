# A common depth for all high-frequency bands of small Stokes waves

**30 December 2026 · Reviewed scope.** For gravity waves of wavelength 2π at every finite h ≥ 1.9854, the leading longitudinal coefficient β₁⁽ᵖ⁾(h) is positive for p = 2 and has sign (−1)ᵖ⁻¹ for all integers p ≥ 3. Each such band opens for 0 < ε < ε₁(p,h) by [BCMV v3, Theorem 1.2](https://arxiv.org/pdf/2405.05854v3).

**How close to sharp?** Let H∗ be the infimum of H with all coefficients nonzero at every finite h ≥ H. Then **1.985346 < H∗ ≤ 1.9854**. At p = 98,304 the opposite sign at 1.985346 forces a zero strictly between those bounds. A stationary zero of a reference turning function in (1.98537945, 1.98537955) is a separate local result. Identity with H∗, attainment, uniqueness and the proposed zero counts remain open.

**Evidence.** [Parts A–C](proof.md) and [the half-line proof](explicit.md) cover h ≥ 2. A [second implementation](independent.md) reproduced this calculation and the original extension through order 32 at 1.99. Both use Arb and shared analytic identities. [Part D](depth.md) adds the lower strip for all orders and the signed obstruction using that second implementation. Run `python -B verify.py` from this folder for the arithmetic checks without overwriting evidence.

**Amplitude.** [Part E](amplitude.md) gives a positive common interval for each finite prefix, with a non-effective sufficient radius exp[−(5/4)N log N−O(N)] through order N on [2,11.5] only. For every sufficiently large finite h, the local fourth band closes at ε=(√20+o(1))e^(−h). This precludes a punctured interval uniform over unbounded depth for that pair. Other instabilities may persist. A full interval for all orders at one fixed finite depth remains open.

**Analytic consequences.** For each fixed p, analyticity and the published
shallow-water limit imply finitely many zeros, all in (0, 1.9854). Part B gives
the fixed-order expansion. For p ≥ 4 its leading term is

    (−1)^(p−1) (p+1)√(p²−1) e^(−2h) / (4(p−1)!),

with error O(e^(−4h)) as h tends to infinity, for fixed p.

**Prior work.** Berti, Corsi, Maspero and Ventura (arXiv 2405.05854 and
2501.01390) give the coefficient, its relation to instability and the
low-order expansions. He v1.0 treats fixed-order finiteness and eventual monotonicity. An earlier order-two preprint states positivity above its simple zero. Pullagurla treats exceptional orders under arithmetic hypotheses. Rodrigues, Sun and Yang give generic simultaneous high-frequency instability with countable exclusions and a different fixed parameter. See [prior.md](prior.md) for the quantifiers and [review.md](review.md) for the cross-family AI review. Priority remains unresolved and human review is pending.

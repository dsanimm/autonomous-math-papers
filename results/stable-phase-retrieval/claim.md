# Stable phase retrieval needs proportionally more than 2d measurements, whatever the design

For a real m×d matrix A, d≥2, β is the ratio of the best upper to the best lower Lipschitz constant of x ↦ |Ax|, with x known up to sign (β=∞ if the lower constant is 0). Smaller β means stabler recovery. m=2d−1 generic rows ensure uniqueness.

**Claim.** For every A with m≥2d−1,

β² ≥ (2/π²)(m−d+2)³ / [(m−2d+2)²(m−2d+3)].

So β stays bounded as d grows only if m−2d grows in proportion to d.

**Linked results**
- *Budget.* As d→∞ with m/d fixed, liminf β over all designs is at least 7.33, 4.04, 2.65, 2.02 at m/d = 2.5, 3, 4, 6. In this limit β≤2 needs m/d above 6.17.
- *Complex signals.* At m/d=4, liminf β≥2.64.
- *m=2d−1, d≥3.* β ≥ (d+2)^{3/2}/π. A sharper form is attained at d=3, where the minimum is (5+√5)/2.

**Realistic sizes.** At d=50, m=150 the proved bound is only about 2.0. Of 40 random Gaussian matrices of that size, rescaled so AᵀA is the identity, 37 had β at least 9.98.

**Already known.** Constant floors 1.65 (real) and 2.15 (complex) (arXiv:2404.07515); bounded β for Gaussian matrices at fixed m/d>2 (1302.4618); exponential growth for Gaussian matrices at m=2d−1 (2607.06249, 2609.28198). Balan and Wang (ACHA 2015, Section 5) already reported the d^{−3/2} rate at m=2d−1 and discussed instability at fixed surplus, and conjectured exponential growth for every full-spark matrix, which this does not settle. In the sources checked, no earlier design-independent bound depending on m/d was found.

**Evidence.** Hand proofs, numerical checks.

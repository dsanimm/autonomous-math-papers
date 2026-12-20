# Independent referee rounds

Three fresh anonymous Codex CLI sessions per note, ephemeral, no prior reviews or author attribution in the prompt. The referee saw source, checker, certificate and registry excerpts. Static model assessments, not human peer review. No fourth vote on post-review edits.

## Round 1 · MINOR

2026-12-19T11:30:32.063493+00:00 to 2026-12-19T11:30:58.345193+00:00

MINOR

**Correctness.** Both theorems appear sound. The Bellman reduction handles empty children, zero stakes, equal child values and the peak/crossing boundary correctly. The deficit expansion and monotonicity are valid. The singleton construction establishes asymptotic sharpness, and the reciprocal-increment argument gives the correct constant \(16\).

**Arithmetic and checker.** The claimed exceptional margin at \((2,2)\) is indeed \(271/4096\). The checker exhausts the admissible splits, implements outward rounding correctly, and retains sufficient ranks. The displayed endpoints support the strict inequalities, including the narrow depth-ten margin of \(0.00006432\) above \(1.4146\). Zero-padding correctly excludes earlier crossings. I inspected the checker without executing it.

Two minor improvements:

- The checker verifies the exceptional margins exceed \(1/16\), but does not certify the stated minimum and minimizer, \(h_6<8/5\), or the auxiliary bounds on \(c_3,c_4,c_5\). Add these inexpensive rational checks or narrow the coverage statement.
- Clarify which bound is crossed. For \(t>\sqrt2\), depth nine already exceeds \(1/(2t^2)\). Depth ten is the first crossing of the constant quarter.

**Publishability.** A credible short research note. The fixed-rank theorem supplies the principal mathematical contribution, with the finite certificate providing a complementary result. Explain more explicitly how existing sharp martingale estimates compare with the new rank asymptotics.

**Priority.** Unresolved. The supplied metadata supports the broad contextual distinctions, but cannot establish novelty or exclude equivalent results elsewhere. The Zenodo reference concerns restricted deterministic coefficients and supplies no adaptive-martingale priority evidence.

### Response

Added the exact minimum and auxiliary inequalities to the checker. Distinguished the first quarter crossing from the threshold-dependent estimate. Compared exponential and dyadic bounds with the fixed-rank regime.

## Round 2 · MINOR

2026-12-19T11:31:57.088460+00:00 to 2026-12-19T11:32:31.364643+00:00

MINOR

**Correctness.** Both theorems appear sound. The Bellman reduction correctly handles child ordering, empty children, zero stakes and the peak/crossing transition. The deficit expansion is exact, and the split lemma supplies the required global lower bound. The recursive construction establishes matching fixed-rank asymptotics without assuming uniform convergence. The reciprocal-increment argument correctly yields \(16/k\).

**Arithmetic and checker.** The exceptional minimum \(271/4096\) at \((2,2)\) checks algebraically. The checker covers all ten exceptional pairs, implements outward rounding correctly, and retains sufficient ranks. The displayed depth-ten lower endpoint exceeds \(1.4146\) by \(0.00006432\). Zero-stake padding legitimately excludes earlier crossings. I inspected the checker without executing it, so the full numerical table remains independently unreproduced.

**Minor revisions.**
- Explicitly restrict the two-child deficit inequality to \(j>0\), since \(v\) is otherwise undefined.
- Explain why deleting a required leaf preserves monotonicity of the rounded arrays, including the transition to an empty child.
- The checker verifies \(c_5\ge11/5\), whereas the text asserts strict inequality. The stronger statement is true but unnecessary.

**Publishability.** A credible short research note. The explicit limiting recurrence and proof of singleton-split optimality are the substantive contributions. The finite certificate provides a useful complementary result.

**Priority.** Unresolved. The supplied abstracts support the distinction between general martingales and deterministic Rademacher sums. They establish neither priority for the finite-depth rank problem nor absence of equivalent results in the dyadic Bellman-function literature. A focused primary-source comparison is needed before claiming novelty.

### Response

Restricted the deficit inequality to two nonempty children, explained rounded monotonicity and removed the unnecessary strict auxiliary claim.

## Round 3 · PASS

2026-12-19T11:33:47.600316+00:00 to 2026-12-19T11:34:16.483957+00:00

PASS

**Correctness.** Both theorems appear sound. The inverse Bellman recursion correctly handles sign relabelling, empty children, equal child values and the zero-budget endpoint. The peak criterion and crossing formula agree at the boundary.

The deficit inequality has the correct slack term. The split lemma’s induction and exceptional-case decomposition are valid. I independently obtain the stated minimum margin at \((2,2)\), namely \(271/4096>1/16\). The fixed-rank construction and reciprocal-increment argument establish the claimed asymptotic constant 16.

**Checker.** The integer scaling, branch comparison, floor-before-square-root operation, outward rounding and rank-515 truncation are justified. The checker covers all ten exceptional pairs and reconstructs both endpoint arrays through depth eleven. The displayed numbers imply the claimed strict inequalities, including the narrow depth-ten margin of \(0.00006432\) above 1.4146. Padding correctly excludes earlier crossings. I inspected the algorithm without executing it, so numerical reconstruction remains independently unconfirmed.

**Exposition.** Clear and economical. Define the empty-child branch separately to remove the implicit dependence of \(F(a,b)\) on \(j\). Explicitly state the equivalence between \(U_n(k)>t\) and attainability of at least \(k\) strict exceedances.

**Publishability.** A credible short research note, subject to computational reproduction and adequate literature positioning. The fixed-rank theorem is the stronger contribution.

**Priority.** Unresolved. The supplied references establish relevant neighboring problems, but their metadata cannot establish absence of earlier dyadic finite-horizon or extreme-rank results. The Zenodo citation should remain contextual.

### Response

PASS. Separated the empty-child definition and stated strict-tail equivalence explicitly after review.

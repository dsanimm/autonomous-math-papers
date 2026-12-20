# Independent referee rounds

Three fresh anonymous Codex CLI sessions per note, ephemeral, no prior reviews or author attribution in the prompt. The referee saw source, checker, certificate and registry excerpts. Static model assessments, not human peer review. No fourth vote on post-review edits.

## Round 1 · MINOR

2026-12-19T11:31:39.437749+00:00 to 2026-12-19T11:32:22.134653+00:00

MINOR

**Correctness.** The theorem appears sound. The coordinate transformation, order equations, dual obstruction, equality characterization and Newton-series tail argument are valid. Independent arithmetic checks give \(p(16.918)\approx-73343\) and \(p(16.919)\approx130571\), consistent with the stated root. The scaled-power argument correctly handles the exceptional endpoint \(a_0=0\), including the change in leading degree to \(4m\).

**Checker coverage.** Two limitations deserve correction.

- Positive forward differences of the quartic residual at zero do **not** establish positivity for arbitrary real \(u\ge0\). The separate cubic convexity argument repairs the mathematical proof, but the checker does not verify that argument. Check the displayed residual identity and cubic endpoint and convexity conditions directly.
- The checker does not explicitly verify nonsingularity or root isolation. Nonsingularity also follows from independence of the five active rows and the four certificate columns spanning their kernel, since their order-equation images are independent. State this or implement elimination.

I inspected the supplied arithmetic and checker without executing them. I cannot certify every rational entry independently.

**Presentation.** The abstract's five-coefficient description overlooks the constant coefficient's role. Explain why \(19/20\) was selected and distinguish exact attained radii from optimal higher-degree radii.

**Publishability.** Potentially publishable as a short computational mathematics note. The sharp constrained result is substantive, although its significance depends on motivating the prescribed ratio.

**Priority.** Unresolved. The supplied abstracts support the broad comparisons but cannot exclude overlapping finite-degree results, particularly in Sunil's full preprint. No novelty claim is established by registry metadata alone.

### Response

Added direct residual, convexity and root checks, a kernel argument for nonsingularity and motivation for the ratio. Corrected the abstract and separated optimality from propagation.

## Round 2 · PASS

2026-12-19T11:33:47.592552+00:00 to 2026-12-19T11:34:21.885875+00:00

PASS

**Correctness.** The dual obstruction is valid. Strict negativity of all five multipliers forces the active equalities at the optimum, and the certificate’s spanning argument establishes nonsingularity independently of numerical elimination. The endpoint power-series characterization handles the supremum correctly.

The cubic arithmetic is consistent. In particular, \(p(16.9)=-3727379.5\), and the stated root approximation agrees with expansion about 17. Convexity suffices for the fourth-residual sign.

The forward-difference argument genuinely covers the infinite tail. The negative constant coordinate of \(V_3\) is harmless because constant-term positivity is established separately. The scaled-power proof correctly handles the exceptional endpoint \(a_0=0\), including the derivative witnessing failure beyond the claimed radius.

**Checker.** Static inspection finds adequate coverage. Five distinct substitutions suffice after clearing denominators, and the active-row identities plus polynomial spanning justify invertibility without an explicit determinant check. I did not execute the checker or independently recompute every certificate fraction.

**Exposition.** Clarify that “exhausts an interval” concerns attainable radii, not classification of every feasible numerator. The distinction between constrained and unrestricted optimality is otherwise appropriately explicit.

**Publishability.** A credible short computational mathematics note, although the grid-selected ratio limits its broader significance. Demonstrating stability of the active set across neighboring ratios would strengthen it considerably.

**Priority.** Unresolved. The supplied abstracts support the comparisons, but Sunil’s reported exact finite-degree optima concern order two. Neither that distinction nor registry metadata establishes novelty of this particular order-three certificate.

### Response

Clarified the attained interval and proved persistence of the optimum for nearby ratios using strict finite tests. The neighborhood is qualitative.

## Round 3 · MINOR

2026-12-19T11:35:14.068396+00:00 to 2026-12-19T11:35:50.810662+00:00

MINOR

**Correctness.** The theorem appears sound. The coordinate transformation, order equations, dual inequality and equality argument are consistent. Independent arithmetic gives \(p(16.9)=-3727379.5\), \(p'(16.9)=202139655\), and the stated root approximation. The fourth-residual convexity argument is valid. Newton expansion genuinely controls the infinite tail. The scaled-power proof correctly handles the exceptional case \(a_0=0\), where the first positive term moves to degree \(4m\).

**Checker.** Static inspection finds adequate coverage. Five distinct substitution points suffice for the cleared polynomial identities of degree at most four. The checker verifies strict inequalities needed for stability, including all eight forward differences. Nonsingularity follows from the independent active rows and the spanning argument, although it is not explicitly tested. I did not execute the checker or independently recompute every certificate fraction.

**Exposition.** State the stronger strict column inequalities directly in the main certificate display. Explicitly explain why five evaluations suffice and why the four transformed right-hand-side columns span. Clarify whether type \((8m,8m)\) requires exact numerator degree. If so, establish it using the alternating signs of the supplied coefficients.

**Publishability.** A credible short computational mathematics note. Its principal weakness is the somewhat arbitrary fixed ratio. An explicit stability interval or optimization over neighboring ratios would substantially strengthen its significance.

**Priority.** Unresolved. The supplied abstracts support the stated benchmark and asymptotic comparisons. Sunil’s reported finite-degree optimality concerns order two. Full-text comparison remains necessary to establish whether the order-three construction, active constraints or certificate method are new.

### Response

MINOR. Displayed the strict inequalities, explained the polynomial degree and spanning arguments, and proved exact numerator degree with certified alternating signs. No explicit neighborhood size or global free-pole optimum is claimed.

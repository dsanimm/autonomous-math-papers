# Blind referee reports and responses

Fresh ephemeral Codex gpt-6.3-astra high calls. Each referee received the anonymous current source, verifier and certificate, without earlier reports or ratings. Initial audits used proposals and a metadata shortlist. These are static model assessments.

Reports are verbatim. Minor clarifications and file-input changes after the final assessment were checked by local replay. There was no fourth review.

## Round 1 (PASS)

**Verdict: PASS — mathematical correctness and clarity.**

The construction and proof are sound. I found no substantive mathematical defect.

- The knot slopes establish both required regularity bounds. The forced gradients agree at both endpoint triples, and affine interpolation proves the entire family.
- The return matrix, determinant, spectral projection and parameter formula are correct. Convexity of \(D\) closes the potentially delicate itinerary-invariance argument. Continuity and preimages correctly handle the remaining phases. Accumulation establishes non-attraction even at the endpoints.
- Both diagonal endpoint calculations check out. The selection slope is \(-68/95\), confirming genuinely distinct limiting cycles. The excluded right endpoint correctly has \(v=0\).
- Proposition 2 covers repeated sites, coincident sites across orbits, translations, orientations and cyclic equivalence. Independently, for an ascending normalized triple \((0,b,c)\), feasibility reduces to
  \[
  5c/21\le b\le3c/8.
  \]
  Reflection supplies the opposite orientation. This reproduces the reported width counts and 110 translated triples.

**Checker coverage.** Static inspection confirms exhaustive pair enumeration, exact rational arithmetic and appropriate handling of coincident sites. The checker verifies the finite calculations, while projection invariance and infinite-time convergence remain correctly assigned to the written proof. I did not execute it.

**Novelty and scope.** The interesting contribution is explicit cycle selection from zero-momentum starts on one fixed objective, together with an exactly computable transverse contraction. Historical novelty cannot be established from the supplied text. The integer extremum is a modest, mathematically coherent companion result.

**Publishability.** Suitable for consideration as a short optimization or dynamical-systems note. I recommend adding the normalized feasibility inequality above to make the enumeration more transparent and briefly explaining why the integer extremum is of interest. Neither change is essential for correctness.

### Response

Added the ascending-triple inequalities, reflection argument and motivation for the diameter normalization. Reflection negates the forced gradients.

## Round 2 (MINOR)

**Verdict: MINOR**

**Mathematical correctness and clarity.** The construction and central selection theorem are sound. I verified the knot slopes, forced gradients, return matrix, determinant, spectral projection and both diagonal endpoint evaluations. The selection slope is \(-68/95\), confirming nonconstant selection. The convex invariant-segment argument correctly establishes infinite-time convergence without assuming that the entire affine region is invariant.

One qualification is needed. The theorem’s transverse multiplier statement should explicitly concern **interior cycles**. At \(s(0)=(12,0)\), perturbing \(u=12+h\) while holding \(v=0\) gives the first return coordinate
\[
z=
\begin{cases}
12+40h/81,&h<0,\\
12-46h/81,&h>0.
\end{cases}
\]
Thus the return is not differentiable there. Endpoint non-attraction remains valid by accumulation. Similarly, specify that the individual non-attraction assertion concerns members of this family.

**Integer extremum and checker.** The secant reduction, repeated-site exclusion, orientation enumeration and translation normalization are correct. The width counts yield 110 translated candidates. The checker exhaustively covers unordered pairs, including coincident sites, using exact arithmetic. Its asserted survivors establish the claimed minimum if execution succeeds. I inspected the checker without executing it. It does not independently establish the invariant-segment argument, which is adequately proved algebraically.

**Novelty, scope and publishability.** The strongest contribution is explicit selection among continuously many cycles of one fixed strongly convex objective, including zero-momentum initialization. The integer extremum is a neat complementary result, although its significance depends on the chosen lattice normalization. The supplied text does not establish how closely existing constructions approach this selection phenomenon. A brief substantive comparison would strengthen the motivation.

I recommend publication as a focused short note after the endpoint qualification. No priority claim is necessary.

### Response

Restricted differentiability and the multiplier to interior cycles and individual non-attraction to this family. Explained how coexistence and zero-momentum selection strengthen the usual cycling counterexample.

## Round 3 (PASS)

**Verdict: PASS.** The mathematical claims are correct, the exposition is clear, and the finite exclusion is reproducible from the supplied checker.

**Proof and arithmetic.** The knot slopes establish the required strong convexity and gradient Lipschitz bounds. The forced gradients agree at both parameter endpoints, and affine interpolation establishes the entire family. The disjoint coordinate ranges guarantee exact period three and distinguish the orbits.

I independently obtain the stated return matrix, determinant \(64/729\), spectral projection and selection formula. The invariant-segment argument is sound. Convexity of \(D\), invariance of \(\tau\), and \(0<\rho<1\) establish indefinite iteration within the prescribed branches. Continuity handles intermediate phases. Accumulation by distinct cycles establishes non-attraction even at the endpoints.

Both diagonal endpoint calculations agree. The vanishing right-endpoint velocity causes no problem because the claimed interval is open.

**Integer extremum and checker.** The secant reduction, repeated-site exclusion, translation normalization and orientation enumeration are correct. The span counts independently sum to 110 after translations. The checker exhausts distinct normalized orbit pairs, including coincident sites, using exact arithmetic. Its matrix and diagonal checks are consistent with the proof. I inspected the checker without executing it. The infinite-time argument appropriately remains analytic.

**Novelty.** The potentially distinctive contribution is explicit cycle selection from a continuum of zero-momentum starts on one objective. The supplied text cannot establish how much this advances existing constructions. The restrained novelty framing is appropriate.

**Scope and publishability.** A narrow, self-contained constructive result with a useful sharp integer extremum. Suitable for consideration as a short mathematical note, subject to editorial interest in explicit optimization counterexamples.

**Optional improvement.** Explain briefly that twelve motivates the chosen construction. The integer extremum would then feel more integrated with the dynamics. No compulsory mathematical repairs.

### Response

Linked the knots to the minimal pair. The zero at the right diagonal endpoint is the next position v. No endpoint derivative is needed.

## Reproduction and scope

Run python -I -S -B verify_theorem.py certificate.json from this folder. The checker recomputes finite calculations and compares the file against canonical compact JSON, ignoring surrounding whitespace. Internal formatting and key order matter. With no argument it checks a sibling certificate when present and otherwise runs standalone. It does not authenticate its own source or prove infinite claims.

Registry metadata and model reviews do not settle historical priority.

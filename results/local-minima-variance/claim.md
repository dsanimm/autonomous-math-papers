Order the vertices of a finite simple graph uniformly at random. Let X count the vertices that precede all their neighbours, Δ be the maximum degree, and t the maximum number of vertex-disjoint induced three-vertex paths.

**Claim.** The infimum of Var(X)/t over graphs with maximum degree Δ and t ≥ 1 is 2/Δ² up to a factor 1+O(1/Δ), for every prescribed t. Copies of a complete graph minus one edge reach this asymptotic value, though they are not always the exact minimisers. Moreover, every graph satisfies Var(X) ≥ (11/36)·t/(Δ+1)².

**Scope.** The bound with 11/36 holds for all graphs. The constant 2 is only a large-Δ statement: the proof's error term becomes useful only at very large Δ (it assumes Δ+1 ≥ 10⁷). For small Δ the constant 2 is false; the 6-cycle has Var(X) = 1.2·t/(Δ+1)². The best constant for all Δ is unknown.

**Evidence.** Complete written proof. The variance formula used was checked by enumerating all orderings for every graph with up to 6 vertices, and the 11/36 bound exactly on all 1,252 graphs with up to 7 vertices and 244 larger random ones.

**Closest prior work.** de Panafieu, Mathieu, Potop-Butucaru and Tixeuil (arXiv 2611.17989, 2026) give the pair probabilities, prove that the variance is zero exactly for disjoint unions of cliques, and give upper bounds. Baldi, Rinott and Stein (1989) treat regular graphs. We found no lower bound for positive variance in either (for the latter, only the conference summary was accessible). The difference is the quantitative lower bound with its sharp leading constant.

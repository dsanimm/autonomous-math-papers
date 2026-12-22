> **What this is.** The report of GPT-6.2 Sol, the outside model that checked this result and tried to find faults in it. It was written **before the final corrections**, so some points below were fixed afterwards. The current statement is in [claim.md](claim.md). Files that the report mentions but that are not in this folder were the checker's own working files.

# Referee report on peak growth with shared eigenvalues and singular values

All three main results hold. The dimension-four derivation has a sign error in the prose describing a characteristic-polynomial coefficient. The displayed polynomial has the correct sign. The evidence and attribution in the summary need revision. The prior-art search used 22 December 2026 as its cutoff.

## 1. Normal forms, repeated eigenvalues, zero radius, and dimension two

**Verdict — PROVED.**

For any prescribed eigenvalue order, choose a unit eigenvector for the first eigenvalue, extend it to an orthonormal basis, and recurse on the trailing compression. Its characteristic polynomial is obtained by dividing out the first eigenvalue once. This argument includes algebraic multiplicities and defective matrices. For any unitary similarity, powers, the spectral norm, and singular values transform as required.

Under conjugation by a diagonal unitary D, the (1,2) and (2,3) entries acquire factors conjugate(d₁)d₂ and conjugate(d₂)d₃. Starting with d₁=1, choose d₂ and then d₃ so that these entries become nonnegative. For a zero entry the corresponding phase is free. The (1,3) entry remains complex. Place a pair realizing the spectral diameter at the two ends of the common order. If those two ends coincide, all eigenvalues coincide.

In dimension two the only off-diagonal modulus equals the square root of the common Frobenius square minus the common sum of squared eigenvalue moduli. The ordered, phase-normalized Schur forms therefore coincide. This covers repeated and zero eigenvalues. In dimension three at ρ=0, the Schur form is strictly upper triangular, M²=abE₁₃ and M³=0. Its second compound has just the possible entry ab, whose modulus is shared. Thus there is exact equality of P here, since P=max(1, ‖M‖, ab).

Checked by the Schur argument and by direct multiplication. The search in §7 includes zero radius and repeated spectra.

## 2. Theorem 1, step 1

**Verdict — PROVED.**

With row and column order 12, 13, 23, the matrix of minors is

    [ λ₁λ₂   λ₁b      ab−λ₂c ]
    [ 0      λ₁λ₃    aλ₃    ]
    [ 0      0        λ₂λ₃   ].

This is the action on the second exterior power. Taking the exterior power of an SVD gives unitary left and right factors and a diagonal factor with entries σᵢσⱼ. Thus its Frobenius square is shared, including in the singular case. The ordinary Frobenius square similarly fixes S². Equating the compound Frobenius squares gives

    |m_B|² − |m_A|² = |λ₁|²(b_A² − b_B²) + |λ₃|²(a_A² − a_B²) ≤ S².

It follows that |m_B|≤|m_A|+S. Each conversion between |m| and p=ab costs at most |λ₂c|≤S by the reverse triangle inequality. This yields p_B≤p_A+3S.

Checked by expanding the minors and taking the exterior SVD. The independent symbolic check in `referee_exact.py` expands the off-diagonal minor containing both terms.

## 3. Theorem 1, steps 2 and 3

**Verdict — PROVED.**

A term in the upper-triangular power corresponds to a sequence of diagonal stays and strictly increasing index transitions. Counting paths with one transition gives the k monomials in h. The path 1→2→3 gives the binomial(k,2) monomials in tₖ. At k=1, h=1 and t₁=0. At k=2, t₂=1 including for ρ=0. The k=0 term contributes the identity separately. For a path with j transitions, the modulus sum is at most binomial(k,j)ρ^(k−j), bounded by H^j after multiplying by (1−ρ)^j and using the binomial probability. This uses the empty product ρ⁰=1 and requires k≥j.

Multiplying tₖ by λ₁−λ₃ cancels the terms involving both endpoint powers, leaving h(λ₁,λ₂)−h(λ₂,λ₃). The identity at k=1 has both sides zero. If η=Δ>0 it yields |tₖ|≤2H/η. If η=δ, including equal endpoints, the binomial bound gives H²=H/η. Taking a supremum gives T≤2H/η. The triangle inequality for the diagonal part, the one-transition part bounded in Frobenius norm, and the two-transition part gives P(M)≤1+HS+Tp.

With P=P(A), the first power gives S≤√3 P and |c_A|≤P. In the second power the corner equals p_A+c_A(λ₁+λ₃), hence p_A≤(1+2ρ)P≤3P. Inserting p_B≤p_A+3S and T≤H² gives the multiplier (4+4√3)H²<11H² because H≥1 and P≥1.

Checked by path counting, telescoping the polynomial identity, and bounding the norms directly.

## 4. Theorem 1, step 4 and the linear bound

**Verdict — PROVED.**

The resolvent power series converges absolutely in norm for |z|>1 since the powers are bounded. Its norm is at most P/(|z|−1). Solving the triangular system gives the stated entries, with corner numerator X(z)=c+p/(z−λ₂).

For μ of modulus ρ, the ray through μ has unit direction e. At ρ=0 use e=1, so μ=ρe still holds. For zₜ=(1+tη)e the reverse triangle inequality gives |zₜ−λᵢ|≥|zₜ|−ρ=δ+tη≥tη. The triangle inequality gives |zₜ−λᵢ|≤|zₜ−μ|+|μ−λᵢ|≤δ+tη+Δ≤(2+t)η. Applying the resolvent norm to an entry and multiplying by its two denominator factors gives the bound ((2+t)²/t)ηP for a, b, and |X(zₜ)|.

- At t=2 this gives a,b≤8ηP. At t=1 and 4 it gives |X|≤9ηP at each point.
- The difference in X has modulus p·3η/(|z₁−λ₂||z₄−λ₂|)≥p/(6η). The upper bound 18ηP implies p≤108η²P.
- At t=4, the lower distance 4η gives |c|≤9ηP+108η²P/(4η)=36ηP. Thus S≤√1424 ηP<38ηP.
- Combining both bounds on p gives p/η≤min(3/η,108η)P≤18P. The last step bounds the minimum by the geometric mean.

Finally, P(B)≤1+HS+2H(p_A+3S)/η. Bound HS by √3 HP, p_A/η by 18P, and S/η by 38P. The coefficient of HP is at most 1+√3+2(18+114)=265+√3<267.

Checked by the distance inequalities and entrywise estimates. `referee_exact.py` also evaluates the symbolic resolvent corner.

## 5. Theorem 2 and the sharp order

**Verdict — PROVED.**

The unscaled example matrices U and V are unit triangular. The common Gram polynomial from exact determinant computation is (x−4)(x−1)(x−1/4). Independently, both squared Frobenius norms and squared inverse Frobenius norms are 21/4. Together with determinant 1 these give the first, second, and third elementary symmetric functions of the three Gram eigenvalues. The scaled singular values are 2r, r, r/2.

The nilpotent part of U squares to zero. For V, expanding the exponential of E₁₂+E₂₃ terminates after its quadratic term, giving the (1,3) entry k²/2 in Vᵏ. Put δ=1−r, y=r/δ and m=floor(1/δ). For r≥1/2, m≥2 and 1/(m+1)<δ≤1/m, so r≥1−1/m. Consequently

    m r^m/y = mδ r^(m−1) ≥ (2/3)(1−1/m)^(m−1) ≥ 2/(3e).

The last inequality is equivalent to (1+1/(m−1))^(m−1)≤e, from log(1+x)≤x. At k=2m, the corner gives P(B)≥2m²r^(2m)≥8y²/(9e²). For U the first-order term obeys k r^k≤r/δ by the binomial bound. Thus P(A)≤1+(3/2)y≤(5/2)y. Dividing and using y≥1/(2δ) gives 8/(45e²δ)>1/(42δ). For a rational check of the strict inequality, e<2.72 by summing through 1/5! and bounding the tail from 1/6! by a geometric series with ratio 1/7. This yields e²<112/15.

The lower bound holds throughout the requested interval, with no rounding assumption on the maximizing k. Along with §4 this proves that the worst ratio at radius ρ has order Θ((1−ρ)⁻¹). Checked by the binomial estimate and by the exact Gram calculation in `referee_exact.py`.

## 6. Theorem 3, Propositions 4 and 5, and Corollary 6

**Verdict — GAP (you can fix it).** In the paragraph giving the characteristic polynomial of VᵀV, replace “the coefficient of x is tr (VᵀV)⁻¹” with “the coefficient of x is −tr (VᵀV)⁻¹, since det(VᵀV)=1.” The displayed polynomial, the family, and its conclusion are correct.

For V, the listed inverse follows by reversing the two factors and negating their square-zero parts. It gives the same Frobenius square as V. The pairwise minor-square sums in row order 12, 13, 14, 23, 24, 34 are

    25/16, 1+2a²+25a⁴/16, 1+25a²/16, 1+25a²/16, 25/16, 1.

Their sum is the second elementary symmetric function of the Gram eigenvalues. Both Gram determinants are 1. An orthogonal similarity with a block diagonal matrix of left and right singular vectors of W, followed by a simultaneous permutation, turns U into two shears. The shear with parameter s has Gram polynomial x²−(s²+2)x+1. Since ‖W‖_F²=(41a²+9)/16 and det W=5a²/4, its product of two quadratics gives the same polynomial as direct calculation for V. For general a the shared polynomial is

    x⁴ − ((41a²+73)/16)x³ + ((25a⁴+82a²+114)/16)x² − ((41a²+73)/16)x + 1.

The square-zero part of U gives P(rU)≤1+‖W‖_F r/(1−r) by binomial domination. The (1,4) entry of V² is 3a²/4, so P(rV)≥3r²a²/4. The ratio diverges for every fixed 0<r<1. At r=0 the two nilpotent examples have singular values x,x,0,0 for x>0 and respective peaks max(1,x) and max(1,x,x²). For n>4 the block rI contributes at most 1 to the peak in either case. This also preserves the required eigenvalues and singular values.

For Proposition 4, the constraint on the positive squared entries is that they are roots of a quadratic with sum 2α²+α⁴/4 and product 2α⁴. Its discriminant is nonnegative exactly when the sum is at least 2√2 α², satisfied for α≥2. The squared inverse Frobenius norm differs from the squared Frobenius norm by p²−2pc, equal to 2α⁴ on each side. Thus the Gram coefficients agree. In A² the corner cancels and the strictly upper part after dividing by r² is 2α(E₁₂+E₂₃), with norm 2α. In B² the corner after dividing by r² equals √2 α². Their norm ratio is at least √2 α²/(1+2α).

For Proposition 5, the independently computed Gram polynomial is x⁴−26x³+182x²−250x+1 on both sides. Exact rational positive-definiteness tests enclose the peaks at (14.83750992, 14.83750994) and (80.61217337, 80.61217339). They occur uniquely at powers 5 and 12. Each power through 64 was tested. Both norms at power 65 are less than one, so writing any later exponent as 65q+s excludes a later maximum.

For Corollary 6, K≤P follows from the resolvent series and P≤enK follows from Spijker’s Kreiss bound. Including k=0 causes no change to the inequality because K≥1 by taking |z|→∞. Hence in n=3, K(B)/K(A)≤3e·267H. In n≥4, K(B)/K(A)≥P(B)/(enP(A)), which diverges in the examples. [Spijker (1991)](https://pub.math.leidenuniv.nl/~spijkermn/PUBLICATIONS-GENERAL/Spijker%281991%29-BIT.pdf).

Ran `referee_exact.py` for the symbolic and rational checks. Also independently computed the Proposition 5 peak values in `referee_search.py`.

## 7. Independent dimension-three search

**Verdict — PROVED.** The search was completed and found no violation. The order follows analytically from §§4–5. The search is finite and does not certify the optimal constant.

The fixed-seed search tested 1,500 pairs at ten radii, including 744 randomized triangular pairs and 756 targeted repeated-eigenvalue pairs. Generic cases shared the off-diagonal Frobenius square. For each matrix, the available range of the squared compound Frobenius norm was computed by varying the phase of c. A value from the overlap fixed the two phases up to sign. The shared determinant then fixes the last Gram coefficient. Spectra included general complex, clustered, repeated, and zero eigenvalues. The targeted cases used all diagonal entries r, set c_A=−C and p_A=γ(1−r)C, then solved the compound equation for p_B with c_B≥0 and the same off-diagonal Frobenius norm. The two terms of A's powered corner can partially cancel. The maximum singular-value difference divided by the largest singular value was 7.90×10⁻¹⁶.

The scanner used batched direct matrix products and singular-value decompositions at every integer power through a power q of computed norm below 0.999999. In exact arithmetic, any such q with norm less than one bounds the tail by submultiplicativity. The search used floating point, with a margin at the stopping test. Both ratio orientations were covered by dividing the larger peak by the smaller. Across all radii and pairs the largest ratio divided by the claimed upper bound was 0.118733.

| ρ | Largest ratio in the search | (1−ρ) times that ratio |
|---:|---:|---:|
| 0.7500 | 9.8234 | 2.45584 |
| 0.9000 | 26.7285 | 2.67285 |
| 0.9700 | 93.0343 | 2.79103 |
| 0.9900 | 282.7460 | 2.82746 |
| 0.9970 | 946.7060 | 2.84012 |
| 0.9990 | 2843.7333 | 2.84373 |
| 0.9997 | 9483.3193 | 2.84500 |

Ran `referee_search.py`. Full output is in `referee_search.txt`.

## 8. Prior work through 22 December 2026

**Verdict — GAP (you cannot fix).** Definitive publication priority remains open after a targeted search. I found prior results for the classical ingredients, the n=2 conclusion, and related questions with shifted singular values. The sources checked did not state the n=3 comparison or its sharp order, or the fixed-positive-radius n=4 failure under the exact hypotheses here.

- **Greenbaum and Trefethen (1993).** Equality of the full resolvent norm function does not imply equality of polynomial norms in the spectral norm. Their Frobenius-norm version gives an equivalence. Trefethen and Embree, §47, discuss the underlying question and counterexamples. Equal ordinary pseudospectra do imply equal K, so §18 and Spijker give peak comparison within en at fixed dimension. An individual-power counterexample cannot establish unbounded peak ratio in this setting. [Cornell technical report](https://hdl.handle.net/1813/6145) · [Trefethen and Embree, Spectra and Pseudospectra](https://press.princeton.edu/books/hardcover/9780691119465/spectra-and-pseudospectra) · [Spijker](https://pub.math.leidenuniv.nl/~spijkermn/PUBLICATIONS-GENERAL/Spijker%281991%29-BIT.pdf).
- **Ransford (2007).** Theorems 1.1–1.2 concern prescribed individual power norms under equality of the ordinary resolvent norms, including approximate constructions with diagonalizable matrices. Theorem 1.4 allows a prescribed number of leading resolvent singular values to be shared at every shift in a suitably large dimension. Importantly, Theorem 1.3 already gives the √n all-polynomial comparison under agreement of *all* singular values at every shift. [Journal paper](https://doi.org/10.1137/060658126) · [Full text](https://citeseerx.ist.psu.edu/document?doi=448aa1e83e2ebf529727694af75c1635c2ca5e7c&repid=rep1&type=pdf).
- **Fortier Bourque and Ransford (2009), Ransford (2010), Armentia–Gracia–Velasco (2012).** Under full shifted singular-value agreement, Fortier Bourque and Ransford give unitary equivalence in dimension two and equivalence to A or Aᵀ in dimension three. The latter suffices for equality of all polynomial norms. Ransford’s survey also shows all polynomial singular values agree in dimension three. The dimension-four example in the 2009 paper breaks equality of square norms within a uniform bound. Armentia–Gracia–Velasco prove similarity under the full shifted hypothesis. [Fortier Bourque and Ransford](https://doi.org/10.1112/jlms/jdn085) · [Ransford’s survey, §4](https://www.impan.pl/shop/en/publication/transaction/download/product/86371) · [Armentia–Gracia–Velasco](https://doi.org/10.1016/j.laa.2011.01.014).
- **Ransford and Rostand (2011).** Their 4×4 example has simple eigenvalues and different square norms. The construction actually gives super-identical pseudospectra, as the paper explicitly notes in §2. It therefore also has a uniform peak-comparison factor. **Ostermann (2023)** gives arbitrarily large simultaneous individual-power disparities for a pair with identical ordinary pseudospectra in dimension ten. This is again distinct from an unbounded comparison of the two peaks. [Ransford and Rostand](https://www.sciencedirect.com/science/article/pii/S0024379511004423) · [Ostermann](https://arxiv.org/abs/2011.11154).
- **Ransford and Walsh (2021 preprint, 2022 revision and publication).** Theorem 1.3 gives √(n−2) for n≥4 under full shifted agreement, sharp in n=4. Theorem 1.4 shows that the least condition number of a similarity can be arbitrarily large in n=4 under that same hypothesis. That finding concerns the intertwining matrices and coexists with bounded power-norm ratios. [arXiv full text](https://arxiv.org/pdf/2109.14472) · [Journal DOI](https://doi.org/10.1007/s11117-022-00928-8).
- **Small-matrix unitary similarity and inverse spectral data.** The n=2 result follows from the classical Murnaghan invariants tr A, tr A² and tr AA*, or directly from ordered Schur forms. Pearcy’s 3×3 unitary-invariant result uses additional mixed traces. Weyl–Horn characterizes feasible eigenvalue and singular-value tuples, and Li and Mathias give constructions, including triangular realizations. Kosowski–Smoktunowicz treat unit triangular realization. Đoković and Richards study attainable singular values within a similarity class and cover orders up to four, a close algebraic antecedent for comparing Jordan types. Those class data and tuple existence results do not give power estimates for the realizations. For the last paper I could verify the indexed review, with the publisher copy inaccessible. [Pearcy](https://doi.org/10.2307/1993786) · [Horn](https://doi.org/10.2307/2032094) · [Li and Mathias](https://cklixx.people.wm.edu/higham.pdf) · [Kosowski–Smoktunowicz](https://www.researchgate.net/publication/220261525_On_Constructing_Unit_Triangular_Matrices_with_Prescribed_Singular_Values) · [Đoković–Richards indexed review](https://portal.mardi4nfdi.de/wiki/On_singular_values_and_similarity_classes_of_matrices).

The distinction matters in both directions. The all-shifts comparison bounds the whole peak uniformly and therefore excludes the proposed dimension-four divergence in that setting. Restricting the measurements to z=0 loses the resolvent function used in Kreiss. In dimension three the extra argument is the quantitative inference about the two-step Schur coefficient from the common unshifted compound and the two resolvent evaluations **of A alone**. Sharpness needs a pair realizing different powers of the gap with identical unshifted singular data. The nilpotent r=0 example is elementary, but shifting a nilpotent pair by rI does not generally preserve singular-value agreement. For positive r the reciprocal matching and differing growth in §6 supply that additional step. I found no routine implication of the three new claims from the named references.

Ran web searches and arXiv full-text searches for combinations of shared or prescribed eigenvalues and singular values, power growth, transient peaks, Kreiss constants, 3×3 and 4×4 matrices, and nilpotent similarity classes. Followed references from the requested papers and checked theorem statements and hypotheses in the available texts and the bibliographic review above. This is a record of coverage and findings, with priority open.

## 9. Sentence-by-sentence check of claim.md

**Verdict — GAP (you can fix it).** The theorem statements hold. Replace the untraceable numerical evidence with the reproducible search above and correct the attribution of the √n bound.

| Statement in the draft | Referee assessment |
|---|---|
| Shared complex eigenvalues and singular values, ρ<1 | Correct with algebraic multiplicities. |
| Definition of P | Correct with k a nonnegative integer and M⁰=I. Stability gives a finite supremum. |
| n=2 equality and unitary similarity | Correct and classical. |
| n=3 upper bound | Both constants are valid. |
| Sharp order and the one-eigenvalue lower bound for r≥1/2 | Correct for 1/2≤r<1. |
| n≥4 has no bound | Correct for a bound that depends only on n and ρ. Specify the dependency explicitly. |
| Real examples at every fixed r∈(0,1) | Correct. |
| Unbounded ratio at the second power even for n=3 | Correct for every fixed r∈(0,1), as in Proposition 4. |
| Constants 267 and 42 are not optimized | Correct. The displayed derivation gives 265+√3 as an upper coefficient and a lower coefficient 8/(45e²)>1/42. |
| Complete proof | The mathematical arguments establish the claims, with the coefficient-sign wording in §6 corrected. |
| Exact rational arithmetic confirms the example pairs | Independently confirmed for the rational examples. The variable families were also verified by symbolic coefficient identities. |
| The largest ratio in 1,500 random pairs was 1.35/(1−ρ) | I found no reproducible receipt for this particular sample among the permitted supporting material inspected, and the independent search used a different design. This may describe the draft’s sample, but targeted pairs reach 2.845/(1−ρ). Report the maximum of the normalized ratio, the mix of randomized and targeted cases, and the tested radii so that the statement is reproducible and cannot be read as a global estimate. |
| The supplied 4×4 pair peaks at 14.84 versus 80.61 | Correct to two decimals, with the exact brackets and peak indices in §6. |
| Ransford (2007) showed that equal resolvent norms do not control norms of powers | Specify **individual** powers. The peak itself has the Kreiss comparison under resolvent equality. |
| Fortier Bourque–Ransford and Ransford–Walsh require full shifted data and give √n and √(n−2) polynomial bounds | Correct as a bound, with attribution incomplete. Cite Ransford (2007), Theorem 1.3, for √n, Fortier Bourque–Ransford (2009) for another proof, and Ransford–Walsh (arXiv 2021, published 2022) for √(n−2). See §8 for the exact equality result in n≤3. |
| The present result uses z=0 and common eigenvalues and locates the transition between n=3 and n=4 | Correct for bounds that depend only on radius and dimension. |
| No earlier statement was found in a limited search | Consistent with the independent search. Keep that qualification and avoid a claim of priority. |

Checked all sentences of the supplied claim, cross-checked §§1–8, and inspected the two supporting exploration scripts after defining the independent search. The supplied checker was not used.

## Reproduction

Run from the proof folder with Python, SymPy 1.14.0 and NumPy 2.2.6. The two jobs were run serially. The numerical job used one BLAS/OpenMP thread. The scan processes blocks of 128 small matrices and reports only aggregate results.

    $env:OPENBLAS_NUM_THREADS='1'
    $env:OMP_NUM_THREADS='1'
    $env:MKL_NUM_THREADS='1'
    python -B out/referee_exact.py
    python -B out/referee_search.py

See exact output and search output.

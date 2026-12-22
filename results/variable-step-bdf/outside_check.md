> **What this is.** The report of GPT-6.3 Astra, the outside model that checked this result and tried to find faults in it. It was written **before the final corrections**, so some points below were fixed afterwards. The current statement is in [claim.md](claim.md). Files that the report mentions but that are not in this folder were the checker's own working files.

# Referee report on the variable-step BDF limits

The thresholds below mean the exact first crossings isolated by the quadratic factor and interval Newton, with a common cap \(0<r_i\le R<L\). The scope is fixed order on bounded time intervals. The verdicts concern the submitted argument. The corrections below establish the mathematical statements, subject to the stated floating-point model.

| Statement | Verdict | Reason |
|---|---|---|
| Zero-stability below S4 | PROVED | Full cover and both reduced-product conditions. |
| Zero-stability below S5 | PROVED | Full cover, including the separate analytic corner. |
| Li–Liao stability below R3 | PROVED | Full cover and geometric start and impulse bounds. |
| Li–Liao stability below R4 | PROVED | Same argument with the independently checked order-four certificate. |
| Li–Liao stability below R5 | PROVED | Full cover, including the separate analytic corner. |
| Failure above S4 and above S5, separately | GAP that I can fix | The numerical crossing test lacks a rigorous error bound. The derivative and grid construction below close it. |
| Failure above R3, R4 and R5, separately | GAP that I can fix | Same derivative issue plus the global maximum-step condition. Both are repaired below. |

The same checks cover S3 and its failure above the limit. The absolute DOC sums diverge at each R threshold. This does not settle stability at equality. I found no switching counterexample. I have not assessed priority. The practical amplification sentence is a separate issue at the end of this report.

## Why the recursions and stability implications work

**proof.md 4–6, 11–18 and verify.py 22–62.** Put \(h_i=\tau_{n-i}\), \(T_j=\sum_{i<j}h_i\), so the interpolation nodes relative to now are \(-T_j\). For the derivative at zero the coefficient of the current value is \(b_0=\sum_{j=1}^k1/T_j\). For \(j>0\) the zero at the current node gives
\[
 b_j=-T_j^{-1}\prod_{1\le l\le k,\ l\ne j}T_l/(T_l-T_j).
\]
Constants differentiate to zero. Telescoping therefore gives \(d_i=h_i\sum_{j=0}^i b_j\) on slopes, \(1\le d_0\le k\), and row entries \(-d_i/d_0\) for \(1\le i<k\). On raw differences multiply each entry by \(h_0/h_i=r_n\cdots r_{n-i+1}\). These are precisely the signed, normalized polynomials in the checker. The lower shift is unchanged. At constant ratio, diagonal similarity and a factor \(1/r\) give the weighted spectrum. At variable ratios the scaling is time dependent. No uniform norm equivalence between the two recursions is assumed.

The classical polynomial is the value characteristic polynomial divided by \(z-1\), since the same backward difference operates on every lag within one equation. This gives the reduced matrix in [Grigorieff 1983, §4 (9)–(13), pp. 366–367](https://www.researchgate.net/profile/R-Grigorieff/publication/226003507_Stability_of_multistep-methods_on_variable_grids/links/54ff15ac0cf2eaf210b4fea5/Stability-of-multistep-methods-on-variable-grids.pdf) and [Calvo, Grande and Grigorieff 1990, §2 (3)–(8), pp. 40–42](https://www.researchgate.net/profile/R-Grigorieff/publication/226854075_On_the_zero_stability_of_the_variable_order_variable_stepsize_BDF-Formulas/links/54cbc24b0cf24601c0897ff4/On-the-zero-stability-of-the-variable-order-variable-stepsize-BDF-Formulas.pdf), with their advancing index one behind n. The relevant monotonicity is for the **absolute normalized** ratios. The sign-stripped polynomials and each \(C_0\partial C_i-C_i\partial C_0\) have nonnegative coefficients. Multiplication by a ratio monomial preserves this property for the quotient. The positive constant term of \(C_0\) gives a continuous extension of the rows even to simultaneous zero ratios. No actual zero time step is used.

**Compactness and initialization.** Write \(L\) for the appropriate threshold and \(x_i=r_{n-i}/L\). The head drops the last coordinate, the tail drops the first. Thus the old and new energies use the identical history at their common time. All six files have the exact grid 0, 1/2, 1, exactly \(3^{k-2}-1\) supplied matrices plus the analytic last one, and symmetric binary64 matrices including B. Shared nodes induce identical restrictions on common faces. Convex interpolation of the finitely many positive definite nodes gives \(\alpha I\preceq P\preceq\beta I\) for fixed \(0<\alpha\le\beta\). On the compact cube \([0,R/L]^{k-1}\), strict positivity and continuity give \(\delta=\min\lambda_{\min}G>0\). Hence \(V_n\le(1-\delta/\beta)V_{n-1}\). In either family every product of length j has norm at most \(K\theta^j\), including the empty product, for \(K=\sqrt{\beta/\alpha}\) and some \(\theta<1\). Constants can deteriorate as R tends to L. A mere pointwise strict inequality without a common subcritical cap does not give this geometric estimate.

**Classical, proof.md 11, 15.** Both literature conditions follow on every subinterval. The products are bounded by K and the norm of the sum of any consecutive prefix products projected by the final coordinate is at most \(K/(1-\theta)\), including the identity term. Equivalently change coordinates from the k stored values to their \(k-1\) differences and the oldest value. The last coordinate adds the oldest difference each step, explaining the partial sum. This fixed change of basis works even for arbitrarily disparate steps. The first product starts with differences \(u_{k-1},\ldots,u_1\), controlled by twice the maximum starting error componentwise. The first tail needs only \(r_{k-1},\ldots,r_2\). No missing starting ratios or assumption on the starting solver enters.

Thus the full value propagators are uniformly bounded. By variation of constants they also bound arbitrary state defects by the sum of their norms, which is the step-weighted residual norm of Grigorieff §2 (10)–(13), with the initial defect counted separately. A BDF derivative residual enters the top coordinate multiplied by \(\tau_n/d_0\). The Lipschitz term adds at most a constant times \(\sum_{i=k}^n\tau_i L_f M_i\) for running maximum \(M_i\). For sufficiently small maximum step, absorption and discrete Gronwall give a mesh-independent bound on bounded time intervals. This proves ordinary zero-stability for fixed order, without extending the result to arbitrary order switching.

**Weighted, proof.md 12, 16–18.** Line 16 omits a factor. For \(n\ge i\ge k\) the actual DOC entry is
\[
 \Theta_{ni}= e_1^T A_n\cdots A_{i+1}e_1/d_0^{(i)} .
\]
In particular the diagonal is \(1/d_0^{(i)}\), generally different from one. This follows by a unit impulse or from [Li–Liao (1.11)–(1.13) and Definition 1](https://arxiv.org/pdf/2201.00527). Both absolute row and column sums are bounded by \(B=K/(1-\theta)\).

For starting slopes \(W_{k-1}\), perturbations of maximum norm E, and \(H=\max\tau_i\), the recurrence gives
\[
 |w_i|\le K\theta^{i-k+1}\|W_{k-1}\|+B(E+L_f M_i).
\]
Sum after multiplying by \(\tau_i\). Then \(M_n\le M_{k-1}+HB\|W_{k-1}\|+BTE+BL_f\sum_{i=k}^n\tau_i M_i\). When \(BL_f H\le1/2\), iterating the implicit bound costs at most \(\prod(1-BL_f\tau_i)^{-1}\le e^{2BL_f T}\). This is exactly the required starting-weight dependence. Row bounds alone would give a T factor on the starting slopes if one discarded their geometric decay. At the threshold the constant-ratio inverse series has a unit-circle pole, excluding absolute summability by boundedness of absolutely summable series on the closed disk. This concerns the DOC criterion only.

## Certificate audit

**verify.py 64–110, 125–180 and proof.md 19–20.** The remainder recurrence is monic long division. The two Jacobian columns differentiate its coefficients and its divisor parameter. The final strict interval Newton inclusion uses the whole starting rectangle and a nonsingular interval determinant. The preceding point iterations only select the center. For the exact enclosed solution, put \(M=A(\mathbf1)\), \(D_c=\left(\begin{smallmatrix}c&-1\\1&0\end{smallmatrix}\right)\). Companion multiplication modulo the exact factorization gives \(YM=D_cY\) and \(ZM=C_qZ\). Equivalently filtering a solution by either factor leaves a solution of the other recurrence. Since \(D_c^TJD_c=J\),
\[
 G_0=Z^T(B-C_q^T B C_q)Z .
\]
For order three this is zero throughout the two-dimensional space. Otherwise Z has full row rank by its leading unit triangular block. Its kernel is exactly the plane generated by the backward recurrence in lines 151–152. This identity is essential. An interval containing zero at lines 160–161 alone cannot prove equality. The B test puts all remaining roots strictly inside the disk. The node tests include the analytic corner.

Set \(s_j=1-x_j,\ t=\sum s_j,\ S=(k-1)\eta\). The cube lies in the last grid cell. Along the segment from the corner, the gradient hull gives a first-row perturbation of norm \(\le gt\) with error \(\le Wt\) after linearization. The mixed finite differences at lines 171–175 bound the remainder of each P by \(r_Pt^2\) since each degree-d product is at most \(t^2S^{d-2}\). The signs of the linear terms are minus the tail derivative, plus the transported head derivative, plus the two terms from differentiating A in the inward direction. Expanding both factors of A yields exactly the norm bound \(rt\) in line 177. In the orthonormal plane/complement splitting the diagonal lower bounds are \((t_c-r)t\) and \(d_0-(cc+r)S\) in code notation, and the off-diagonal norm is at most \((b+r)t\). Dividing the Schur determinant test by t for \(t>0\) explains the single S in line 178. At zero use the identity above. The extra complement tests for dimension two are unnecessary but harmless.

Lines 144, 168 select Arb extrema by floating keys. This could select the wrong bound on ties. I reran all corners with an assertion that the selected number dominates **every** candidate in Arb ordering, including lower bounds in the opposite direction. All passed. I likewise tested the actual outward binary64 endpoints of the threshold and every analytic corner entry against its Arb enclosure, avoiding reliance on generic correctness of midpoint conversion. The supplied JSON numbers define binary64 coefficients consistently in both stages.

**proof.md 21 and verify.py 245–325.** Within a grid cell let \(P=P_{\rm head},\ Q=P_{\rm tail}\), \(a\) the column giving the top row by transposition, \(g=\partial_j a,\ h=\partial_{jj}a,\ p=A^TPe_1,\ y=P_{11}g/2+A^T(\partial_j P)e_1\). Since pure second derivatives of P and Q vanish,
\[
 -G_{jj}=hp^T+ph^T+2(gy^T+yg^T).
\]
The first-row hulls and edge slopes enclose the required entries by multilinearity. For \(N/D\), lines 248–259 use monotonicity of \(N'D-ND'\) itself, established coefficientwise, and
\((N/D)''=N''/D-(D''/D)(N/D)-2(D'/D)(N/D)'\).
Signs and both chain-rule factors are present.

For centers u,v and any positive b, the *negative* symmetric cross term is bounded above by \((bu-v/b)(bu-v/b)^T/2\) because the difference is a positive outer product. Perturbations cost at most \(2(\|u\|r_v+r_u\|v\|+r_ur_v)I\). This is an upper matrix bound on \(G_{jj}\), so there is no need for a matrix supremum or an entrywise positive part. Apply the scalar linear-interpolation remainder to each quadratic form. Telescope coordinate interpolators, which are positive convex averages. This gives the sum of the squared half-widths times the corresponding upper matrices divided by two. The **same** loss matrix is subtracted at every vertex. The upper triangle in lines 311–323 is precisely \(Q-A^TPA-\mathrm{Loss}\), with positive interval pivots required at each elimination. Failed rows are removed from acceptance even when a dummy pivot is used.

**Coverage, verify.py 326–337, 365–380.** There are \(3^{k-1}-1\) starting boxes, cutting at 1/2 and \(1-\eta\). Only the all-final cube is omitted and it is covered analytically, including the outer faces and the exceptional point as a semidefinite case. No box crosses a cell break. Every failed test produces both closed children with identical split endpoint, forced strictly interior. Corner checks stop early only on rejected boxes. The heuristic influences the split coordinate alone. The queue must empty. In the runs below \(2\,\mathrm{leaves}-\mathrm{tests}=3^{k-1}-1\) in every case. No sampled descent, volume tolerance or partition omission was used.

### Floating-point qualification and repair

**verify.py 182–199, 214–236, 298–304.** I assume ordinary IEEE binary64 scalar operations, gradual underflow, correctly rounded square root and ordinary dot products of nonnegative terms (FMA allowed, no reduced precision or subtractive fast matrix algorithm). Elementwise IV operations widen one representable number and the cell widths are exact dyadics. The coefficient matrices contain exactly representable integers. The two exceptions to simple directed rounding are the bulk polynomial evaluation and the Euclidean norms. The comments are insufficient as generic interval guarantees. For example, with a single component \(10^{-200}\), the line 298 square underflows and its claimed upper norm becomes \(10^{-300}\). This is **not** a BDF counterexample.

For normal results, each term passes through at most the two contraction dimensions added together plus \(2m+6\) multiplications/additions, with \(m=k-1\). Using a bound of \(M.size+20m\) is conservative for these shapes. For \(u=2^{-53}\) and that count \(d<200100\), the relative error bound \(du/(1-du)\), including the last few rounding operations in the inflation, fits inside \(2.3\,10^{-16}d\). Nonnegativity avoids cancellation. The norm has at most four components. For ordinary sizes its inflation \(10^{-14}\) covers the four squares, sums and square root, and \(10^{-13}\) covers the radius products and additions. The choice of b needs no accuracy guarantee.

I added runtime guards in **out/guard.py** for all cases except the already running S5. Every positive box endpoint and width tested was at least \(2^{-30}\). With maximum monomial degree 30 and thresholds greater than one, nonzero mathematical products then stay normal. True zero terms can be omitted for the upper estimate by nonnegativity and the lower powers at zero are clamped to zero. Every nonzero norm had a largest component between \(2^{-450}\) and \(2^{450}\), so subnormal squares of smaller components have negligible total even relative to one unit of roundoff of the largest square.

For completeness the following absolute-error argument covers the original S5 run without inferring its minimum width from the other covers. It also explains why tiny terms do not affect these data.

* The computed envelopes at the threshold plus \(10^{-5}\) for all nonnegative polynomials including derivatives are below \(1.5\,10^7\). Use \(10^8\) as an upper bound, \(C_0\ge1\), node magnitudes below 3 and node diagonals above 0.02. The two monomial halves have bounds below 100. These loose bounds can be checked by direct positive summation as in **out/referee.py**. In the polynomial dot products allow \(2^{-1074}\) additive rounding error per operation in addition to the relative model. Even multiplying each such error by \(10^{16}\) for an integer coefficient, \(10^6\) for subsequent monomial factors and \(10^{12}\) for multiplicities gives less than \(10^{-280}\) absolute error. The powers themselves are outward rounded. Equivalently each true endpoint is within \(10^{-280}\) of the reported interval.
* In lines 245–259 this affects a quotient by less than \(10^{-268}\), its first derivative by less than \(10^{-245}\), and its second by less than \(10^{-220}\). To see the slack, denominators stay above 1/2, a product of two operands bounded by \(10^8\) amplifies component errors by at most \(3\,10^8\), and the first-derivative numerator is at most \(2\,10^{16}\). The second derivative uses only one further product of a log derivative with the first derivative and scaling by at most 16. Taking hulls and clipping against the known zero lower bound do not amplify endpoint errors. For the p and y intervals use the **true** P slope (bounded by 12 by the grid spacing), which is in the checked edge-slope hull. All four true vectors are thus within \(10^{-210}\) per component of their intervals.
* Write w for the box width in that direction. The centers and radii of those intervals, **after multiplication by w**, have norms below \(10^{35}\). Indeed the polynomial quotient bounds above give raw magnitudes below \(10^9,10^{19},10^{30}\) for the row and its two derivatives. The only inverse width is in the edge slopes, whose numerator has norm below 100 and whose interval lower width is at least \(w/2\). This bound uses finite accepted calculations. Nonpositive width denominators fail the assertion, and nonfinite norm/radius results cannot give a positive lower pivot after diagonal subtraction. For arbitrary components, line 298 with its inflation misses the norm by at most \(10^{-150}\) in absolute terms, since total additive square/sum errors are below \(10^{-320}\) before the square root. In the radius bound, weight both vector factors by w. The missing norm errors and interval extensions together cost less than \(10^{-108}\) in the weighted outer-product bound, including all directions and factors. The center outer product uses IV operations directly. At a vertex the error in \(A^TPA\) from the row error is even smaller.
* This leaves less than \(10^{-100}I\) total possible missing diagonal allowance in the vertex comparison. There is already room for this in **Q alone**. In line 271 the final addition for each Q diagonal is rounded down by an extra nextafter. Its unrounded sum of lower bounds is no greater than the true diagonal. If that sum is below 0.01 the gap exceeds 0.009, otherwise the extra step leaves more than \(10^{-20}\) below the true diagonal, even allowing nearest rounding. Therefore the interval LDL test also contains the comparison with this extra diagonal deduction. The conclusion is specific to this computation. A simpler permanent fix is to enforce the guards or add explicit absolute underflow pads to both fast paths.

## Failure above the thresholds

**proof.md 13, 22–23 and verify.py 349–362 — GAP that I can fix.** The code takes forward differences at \(2^{-60}\), omits a truncation enclosure and tests only a midpoint. Neither the quotient of balls nor the comment about order of accuracy certifies a derivative. Replace this with the unnormalized polynomial \(p(r,z)=\sum_{i=0}^{k-1}(-1)^i C_i(r,\ldots,r)z^{k-1-i}\). The critical root \(z=(c+i\sqrt{4-c^2})/2\) is simple by the strict complementary-root test. At the enclosed root,
\[
 \frac{d}{dr}|z|^2=-2\operatorname{Re}(\bar z\,p_r/p_z).
\]
I evaluated this with 200-bit complex balls and Horner differentiation in **out/referee.py**. The following are outward widened intervals.

| family | derivative enclosure |
|---|---|
| S3 | [2.11145, 2.11146] |
| S4 | [3.63246, 3.63247] |
| S5 | [5.13777, 5.13778] |
| R3 | [0.33928, 0.33929] |
| R4 | [1.71673, 1.71674] |
| R5 | [3.19125, 3.19126] |

Thus for any permitted upper bound above the threshold one can choose a single r strictly between them, sufficiently near the threshold that the relevant root has modulus \(\rho>1\). No monotonicity at remote r is necessary.

**Fixed-time counterexample.** The last sentence of proof.md is insufficient on its own. A geometric mesh with \(r>1\) spanning a fixed T has maximum step tending to \(T(r-1)/r\), which need not satisfy Definition 1 for small admissible steps. And a real oscillatory mode need not have large magnitude at every index.

For each large N take a geometric **prefix** \(\tau_i=H_N r^{i-N}\), \(1\le i\le N\), \(H_N=T/N\). Its length is at most \(H_N r/(r-1)<T\). Append steps of length \(H_N\) and a final positive remainder if needed. Every ratio is at most r and the global maximum tends to zero. Set \(v^0=0\), take zero forcing and \(f=0\). In the relevant differences or slopes use \(a_j=\rho^j\cos((j-N)\arg z)\) on the prefix, where z now denotes the unstable root. Initialize by summing these differences, or by summing step times slope. The first \(k-1\) mode entries are uniformly bounded and \(a_N=\rho^N\). Continue with the given method on the suffix. For classical differences the maximum of the two adjacent values at N is at least \(\rho^N/2\) with bounded starting data. For slopes it is at least \(H_N\rho^N/2\) with the entire Definition 1 input bounded by a constant times \(H_N\). This disproves each uniform estimate and uses only real scalar data. Scaling down the starting data does not change the contradiction.

**Ancillary algebra, proof.md 9–10 and verify.py 343–348.** The printed decimals are approximations. An interval evaluation containing zero cannot establish exact polynomial membership. I verified all five listed integer polynomials by exact division. Write \(p(z)=a_0z^{k-1}+\cdots+a_{k-1}\) as above. Eliminating c from the quadratic factor gives, for orders 3, 4 and 5 respectively,
\[
 a_2-a_0,\qquad (a_2-a_0)a_0+(a_3-a_1)a_3,\qquad
 (a_2-a_0-a_4)d^2+u(a_1d+u a_0)
\]
with \(d=a_0-a_4,\ u=a_3-a_1\). Each relevant expression is divisible in the integer polynomial ring by its listed polynomial, and the complementary factor excludes zero on the critical interval. This proves membership, without requiring irreducibility. R5 has no listed polynomial.

## Reproduction and numerical attempts to falsify

I checked available physical memory before execution (initially 5,641,588 KiB), used one compute thread per worker and at most two concurrent workers, with NumPy 2.2.6 and python-flint at 200 bits. I ran the supplied prepare and cover functions with all starting boxes, batch cap 2,000, no sampling, and a 590-second time limit per order-five cover. Counts below exclude the analytic cube. Times are cover times.

| case | leaves | tested | seconds |
|---|---:|---:|---:|
| S3 | 145 | 282 | 0.2 |
| R3 | 433 | 858 | 0.3 |
| S4 | 5,786 | 11,546 | 1.7 |
| R4 | 7,257 | 14,488 | 2.1 |
| S5 | 464,676 | 929,272 | 468.5 |
| R5 | 530,293 | 1,060,506 | 562.8 |

From the review directory, the following commands reproduce the audits. Run them sequentially. The first four covers were additionally repeated with guards and matched the unmodified counts. The R5 run used the guard assertions throughout. S5 used the supplied checker directly.

```powershell
python -B out/referee.py
python -B -c "import verify as v; F,e=v.prepare('classical',5); print(v.cover(F,e,590,cap=2000,log=True))"
python -B out/guard.py S3 R3 S4 R4 R5
python -B out/search.py
```

The exact check tested the derivative on all monomials through degree k at the \(3^{k-1}\) ratio tuples from \(\{1/10000,4/5,9/8\}\), and separately checked the classical scaling. The general derivation above is independent of these spot checks.

**out/search.py** uses Newton divided differences of consecutive slopes with \(\tau_n=1\), independently of the certificate code. For each case I tested 4,096 cyclic words for each period 2, 3, 4, 5, 8, 13 and 21, seed 126022. The ratio windows wrap around the period, so successive matrices have compatible histories. Sampling included log-uniform drops down to about \(10^{-12}\) times the cap, uniform draws, near-cap draws and isolated drops. The cap was \((1-10^{-8})L\). I tested the spectral radius of each cycle product to the reciprocal period, and used constant \(1.0001L\) as a positive control.

| case | greatest per-step rate | greatest cycle 2-norm | above-limit control rate |
|---|---:|---:|---:|
| S3 | 0.999999982105 | 2.5581 | 1.000170825 |
| R3 | 0.999999993885 | 2.9052 | 1.000058366 |
| S4 | 0.999999975631 | 3.3189 | 1.000232627 |
| R4 | 0.999999986116 | 3.2421 | 1.000132528 |
| S5 | 0.999999969668 | 4.4907 | 1.000289566 |
| R5 | 0.999999979938 | 4.4015 | 1.000191509 |

There was transient growth but no repeating word giving exponential growth below the cap. Numerical search is a falsification attempt only.

**claim.md 15 — quantitative example needs qualification.** The amplification depends on which stored value is perturbed and on the norm, number of steps and observation index. With \(f=0\), \(r=0.98L\), \(N=1+\mathrm{round}(\log(10^6)/\log r)\) steps, taking the largest absolute output over all subsequent times and single unit starting errors, I get approximately 6.00, 5.74 and 5.84 for S3–S5. For R3–R5 I get 229,354, 654,260 and **61,130**. In particular for R5 the ratio of final to initial step is 975,140 and a unit error in the very first value peaks at about 8,960. These are counterexamples to a universal \(10^5\) lower bound under this interpretation. Specify the experiment before using that range. This issue does not affect any threshold.

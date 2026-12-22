> **What this is.** The report of GPT-6.2 Sol, the outside model that checked this result and tried to find faults in it. It was written **before the final corrections**, so some points below were fixed afterwards. The current statement is in [claim.md](claim.md). Files that the report mentions but that are not in this folder were the checker's own working files.

# Referee report on Part II

Theorems 1–3 and the real planar pair bound were taken as given. The Part II bounds survive the checks below. The Gaussian population median has numerical support but no supplied proof. Balan and Wang already reported the critical \(d^{-3/2}\) rate. The explicit coefficient and the positive fractional oversampling requirement are more specific results.

## Proof verdicts

| Location in proof.md | Statement | Verdict |
|---|---|---|
| 68–70 | Inequality (4) | PROVED |
| 73–76 | Lemma 2 | PROVED |
| 79–81 | Theorem 4, real, \(d\ge2,m\ge2d-1\) | PROVED, with an averaging correction |
| 83 | Proportional surplus and Gaussian converse | PROVED |
| 86–88 | Critical-size identity and (5) for real matrices | PROVED |
| 90 | Theorem 5(a) | PROVED, with a prior-art omission |
| 91 | Theorem 5(b), including equality at \(d=3\) | PROVED |
| 94–97 | Theorem 6, constants and limit | PROVED |
| 100–107 | Theorem 7, uniformity and near-critical asymptotic | PROVED |
| 109–113 | Table and inverse budgets as exact inequalities | GAP that you can fix |
| 116–118 | Theorem 8, finite bound and limit | PROVED |
| 119 | Divergence and complex injectivity threshold | PROVED as an asymptotic comparison. FALSE if read as a finite-size pole of the bound |

Throughout, define \(\beta=+\infty\) when \(L=0\), including \(A=0\). Otherwise the all-matrix claims contain the undefined ratio \(0/0\). Take positive \(m,d\). At the boundary \(m=2d-2k>0\) of Theorems 6 and 8 the two row sets exhaust the rows and the bounds give \(L=0\).

### Inequality (4), Lemma 2 and Theorem 4

- **68–70.** For any real unit \(u,v\), \(\operatorname{dist}(x,y)=\min(\|u\|,\|v\|)=1\). At \(u=\pm v\) one of \(x,y\) is zero and the other has norm one. The scalar identity holds for those pairs and for nonorthogonal \(u,v\).
- **74–76.** For an independent \(R\), the Schur complement of its Gram matrix gives the appended-row identity. For dependent \(R\), both volume terms are zero, even if its orthogonal complement has dimension above two. Use only the independent sets for the weighted average. Each \((d-1)\)-subset appears \(d-1\) times by the choice of removed index. Cauchy–Binet gives the sum of Gram determinants of size \(j\) as \(e_j(A^\top A)\). At rank \(d-2\) the numerator vanishes and the denominator is positive. At rank \(d-1\) all ratios up to \(p_{d-1}/p_{d-2}\) have positive factors, so Newton's inequalities can be divided as written. At \(d=2\), use the empty set with volume one and \(p_0=1\).
- **81, averaging sentence — GAP that you can fix.** The average energy is \((e+2)E_{\rm actual}/n\), at most \((e+2)E/n\). For example, \(A=\operatorname{diag}(2,1,1)\) with two zero rows and \(R=\{(2,0,0)\}\) has \(E_{\rm actual}=2\) and \(E=4\). The displayed AM–GM bound uses only the upper bound.
- **81, windows.** Lift the sorted indices by \(\phi_{j+n}=\phi_j+\pi\), with any fixed tie order. With \(r=e+2\), each row occurs in \(r\) starting windows and each gap occurs in \(r-1\). At \(d=2\) all windows contain the same \(n\) rows, but their starting positions and traversed gaps still differ. At \(m=2d-1\), \(r=2\) and \(n=d+1\), giving cyclic pairs. A width as large as \(\pi\) has displacements from its midpoint of at most \(\pi/2\), where the sine inequality holds. Squaring removes any sign change from the lift. A zero vector has zero energy for any assigned angle. Zero widths and energies are allowed by AM–GM.
- **83.** For \(t=m-2d+3\) and \(n=m-d+2\), Theorem 4 gives \(\beta^2\ge 2n^3/[\pi^2(t-1)^2t]\ge 2(n/t)^3/\pi^2\). For uniformly bounded \(\beta\le B\) this gives \(\liminf m/d\ge2+s/(1-s)\) with \(s=(2/(\pi^2B^2))^{1/3}\). For Gaussians the strong complement property gives \(L\ge\sigma=\Omega(\sqrt d)\) at fixed \(m/d>2\), and the operator norm bound gives \(U=O(\sqrt d)\), both with high probability. [Bandeira, Cahill, Mixon and Nelson, Theorems 18 and 20](https://arxiv.org/pdf/1302.4618).

### Theorem 5

- **86.** In (1), one side of every partition has at most \(d-1\) rows and contributes zero. On the other side, deleting rows down to \(d\) can only decrease the least eigenvalue. Every \(d\)-row choice occurs. Full spark also reduces the minimum defining \(\omega\) to these square blocks. A singular square block gives \(L=0\) at this size. [Balan and Wang, Theorem 4.2 and Section 5](https://www.cscamm.umd.edu/publications/ACHA2015paper_CS-16-05.pdf).
- **86–88.** If rank is below \(d-2\), (5) has zero left side. Otherwise the least eigenvalue of the square block is bounded above by its least Rayleigh quotient on the plane. For \(n=2\) the trace bound is exactly (5). Keep the real domain explicit when quoting (5). The complex version is false. Take four complex rows \((1,0)\) and \((1/\sqrt3,\sqrt{2/3}\,e^{2\pi i j/3})\) for \(j=0,1,2\), all divided by \(\sqrt2\). Each pair has least eigenvalue \(1/2-1/(2\sqrt3)=0.211325\), above (5)'s \((1-\cos(\pi/4))/2=0.146447\).
- **90.** The claimed strict inequality follows from \(1-\cos t<t^2/2\) and \((2d-1)/d<2\). The strict form presumes \(\rho>0\), automatic under full spark. Section 5 of Balan and Wang already reports \(O(\rho d^{-3/2})\) from preliminary work cited as reference [18] and discusses fixed-surplus instability. It gives the exponential conjecture in the same row-norm normalization. Attribute the order and highlight the explicit coefficient or the general submatrix bound here. [Balan and Wang, Section 5 and Conjecture 5.1](https://www.cscamm.umd.edu/publications/ACHA2015paper_CS-16-05.pdf).
- **91.** Non-full-spark matrices are already covered by \(L=0\). Normalize an invertible-Gram design to \(U=1\). Pull back the whitened active partition's minimizing eigenvectors through \(G^{-1/2}\). Their norms are at least one, and their Rayleigh quotients after unit normalization give \(L_A^2\le L_{\rm white}^2\). Both upper constants equal one. This is the monotonicity part of Lemma 1, which does not require optimality. Since \(A_T\) is square, its squared least singular value equals \(\lambda_{\min}(P_{TT})\). Use \(P_{TT}=I_d-C_TC_T^\top\) and \(C_T^\top C_T=I_{d-1}-C_{T'}^\top C_{T'}\). The largest eigenvalue of \(C_TC_T^\top\) equals that of \(C_T^\top C_T\), including the singular case. The complements range over all \((d-1)\)-sets. At \(d=3\), the exact bound is \([(2/5)(1-\cos(\pi/5))]^{-1/2}=3.6180339887=(5+\sqrt5)/2\), attained by Theorem 3. The weaker expression is \(3.5588127171\) there.

### Theorem 6

- **94–97.** For fixed \(A\) there are finitely many row sets. Choose one deterministic orthonormal \(k\)-frame in each null space. Draw the sphere samples independently conditional on the sets. Each row-set conditional is uniform on subsets of the other set's complement, which establishes both energy counts. Neither unconditional independence of \(u,v\) nor independence across rows is required. The minimum of two linear functions is concave. Averaging \((a,b)\) and \((b,a)\) and using homogeneity gives the claimed diagonal upper bound.
- \(X_1=1\). For \(k>1\) integrate the squared survival function of the scaled \(\operatorname{Beta}(1/2,(k-1)/2)\) variable. For \(k=2\) this is \((8/\pi^2)\int_0^{\pi/2}\theta^2\sin(2\theta)\,d\theta=1-4/\pi^2\). For \(k=3\) it is \(\int_0^3(1-\sqrt{t/3})^2dt=1/2\). The sphere representation gives \(X_k\Rightarrow h^2\) and \(\mathbb E X_k^2=3k/(k+2)\le3\) gives uniform integrability. For two independent normals, \(\mathbb E\min(h^2,h'^2)=1-\tfrac12\mathbb E|(h-h')(h+h')|=1-2/\pi\) by independence of the sum and difference. Take \(k=\lfloor\sqrt d\rfloor\) for \(m/d\to c>2\). The ratio tends to \(q\), independently of the design. [Xia, Xu and Xu, Theorem 2.2](https://arxiv.org/html/2404.07515v2).

### Theorem 7

- **101–105.** Sorting gives the maximum formula because the slope is the count of entries above cutoff minus \(d-k\). A cutoff between the largest retained entry and the smallest discarded entry attains the maximum, including ties. Jensen uses the marginal normal laws and the sum of their scales. Almost everywhere \(\nabla f_w=(2/k)\Pi A^\top D A\Pi g\), with \(D\) the indicator of unsaturated coordinates. Its squared norm is integrable, so Gaussian Poincaré applies. Write \(\alpha_N=(d-k)/N\to1-q>0\). On \(\|\Pi g\|^2/k\le2\) and \(\alpha_N\ge(1-q)/2\), it suffices to maximize over \(w\in[0,4/(1-q)]\). A grid of mesh \(k^{-1/4}\), Chebyshev at tolerance \(k^{-1/4}\) and a union bound give failure probability \(O_c(k^{-1/4})\). The sample function and its mean are 1-Lipschitz in \(w\). The \(\chi_k^2/k\) normalization tends to one with a design-independent tail. The error of using \(1-q\) instead of \(\alpha_N\) is at most \(4|\alpha_N-(1-q)|/(1-q)\). The limiting objective is concave with derivative \(\mathbb P(h^2>w)-(1-q)\), hence is maximized at \(w=z^2\).
- **105–107.** Fix a good \(g\), hence also \(u,R_2\), before drawing \(v\). If leaving \(g\) random, break ties by index and use the finite null-space selection already specified. The same scalar \(X_k\) can represent every marginal expectation in the sum. Applying the sum-of-minima inequality to that representation and using the sum of the scales at most one gives the proposed cap. Bounded continuous clipping and the vanishing cutoff error justify taking its limit. For \(c\downarrow2\), \(q\sim c-2\), \(z\sim q/(2\phi(0))\) and \(T=2\int_0^z x^2\phi(x)\,dx\sim(\pi/6)q^3\). Also \(T-g(T)\le T\mathbb P(|h|\le\sqrt T)=O(T^{3/2})\). First take large \(d\) at fixed \(c>2\), then \(c\downarrow2\). The grid estimate is uniform over designs for fixed \(c\).

### Theorem 8

- **116–118.** Here \(\rho,\sigma\) are unnormalized projection lengths. The row formula follows from \(|p+q||p-q|=|p^2-q^2|\) and the parallelogram identity. The norm of a linear map is convex, yielding the stated concavity of \(F\). If either projection vanishes, so does the row cost. Unit \(u,v\) give \(\|x\|^2+\|y\|^2=1\) and \(2|\langle x,y\rangle|=|\operatorname{Im}\langle u,v\rangle|\), including \(v=\pm u\) and \(v=\pm i u\). Conditional covariance of the sampled vectors is \(\Pi_i/k\), giving the trace product and the \(1/k\) bound. Phase invariance divides that second moment by two for the squared imaginary part. Cauchy–Schwarz gives the positive expected distance bound. The lower Lipschitz inequality holds also for zero-distance pairs, so taking expectations is legitimate.
- Normalized complex Gaussian vectors give \(\sqrt k\,\zeta\Rightarrow Z\sim\mathcal{CN}(0,1)\), and \(\mathbb E(k|\zeta|^2)^2\le2\) supplies uniform integrability. The independent \(Z-Z'\) and \(Z+Z'\) are \(\mathcal{CN}(0,2)\), so \(\mathbb E|Z^2-Z'^2|=\pi/2\). Thus \(\kappa_k^{\mathbb C}\to1-\pi/4\). At \(c=4\) the liminf bound for \(\beta\) is \(2.6438019119\) and the constant floor is \(2.1586552217\). [Xia, Xu and Xu, Theorem 2.2](https://arxiv.org/html/2404.07515v2).
- **119.** The limiting curve diverges as \(c\downarrow2\). At \(m=2d\) the displayed finite-size right-hand side has the positive factor \(2k/(d+k)\). This also gives divergence as \(d\to\infty\), and along \(m=2d+o(d)\) one can choose \(k\to\infty,\ k=o(d)\) with \(2k\ge2d-m\). The all-signals complex requirement is asymptotically \(4d\), with necessity \(4d-O(\log d)\) and generic sufficiency at \(4d-4\). [Conca, Edidin, Hering and Vinzant, introduction and Theorem 1.1](https://arxiv.org/abs/1312.0158).

## Independent numerical audit

The entries are bounds on \(\liminf\beta\). Theorem 6 uses \(1/\sqrt{(1-2/\pi)q}\). Theorem 7 was computed by quadrature of the central integral for \(T\) and both terms in \(\mathbb E\min(T,h^2)\), splitting at \(\sqrt T\). The crossover is approximately \(8.853871\).

| \(c\) | Theorem 6 | Theorem 7 | Stronger theorem |
|---:|---:|---:|---:|
| 2.25 | 3.709406 | 15.625854 | 7 |
| 2.5 | 2.873293 | 7.333361 | 7 |
| 3 | 2.346034 | 4.040113 | 7 |
| 4 | 2.031725 | 2.651212 | 7 |
| 5 | 1.915529 | 2.229529 | 7 |
| 6 | 1.854703 | 2.025799 | 7 |
| 10 | 1.759526 | 1.725692 | 6 |
| 50 | 1.676088 | 1.463412 | 6 |

**109–113.** All printed entries are correct as nearest rounding. The entries \(2.23,2.03,1.76,1.68\) round upward, so label them approximate or use conservative lower rounding. The inverse thresholds for \(\beta\le4,3,2\) are \(3.0137588954,3.5821094935,6.1783247838\). The threshold for 1% above the exact floor is \(1+1/(1-1/1.01^2)=51.7512437811\), about \(51.8\). Substituting the displayed 1.659 as an exact floor gives \(51.4388721047\). These are necessary ratios in the large-\(d\) limit, with no attainment claim.

At \(d=50,m=150\), Theorem 4 gives \(1.2249661966\). Maximizing Theorem 6 over each \(k=1,\ldots,50\) gives \(2.0094118167\) at \(k=7\), followed by \(2.0090079376\) at \(k=6\) and \(2.0048196677\) at \(k=8\). The real floor is \(1.6588967400\). The strongest displayed finite-size lower bound rounds to \(2.01\).

## Claim sheet verdicts

| claim.md line | Verdict and correction |
|---|---|
| 1 | **PROVED** for real designs as a claim about keeping the condition number bounded as dimension grows. |
| 3 | **PROVED** with the extended convention for \(L=0\). At \(m=2d-1\), all \(d\)-row minors being nonzero is generic and (1) makes \(L>0\). |
| 5–7 | **GAP that you can fix** in scope. Theorem 4 starts at \(d=2\). For \(d=1\), nonzero \(A\) gives \(\beta=1\) while the stated squared lower bound is \(2(m+1)^2/(\pi^2m^2)\le8/\pi^2<1\). State the convention for \(L=0\) or express the inequality with \(L^2,U^2\). |
| 9 | **PROVED** as \(m-2d=\Omega(d)\) for bounded \(\beta\), with no upper bound on the surplus. |
| 12 | **GAP that you can fix.** State \(\liminf\) and label rounding. At \(c=6\) the proved bound is \(2.0257986078\). The necessary threshold from these bounds for \(\beta\le2\) is about \(6.18\), with unrounded value \(6.1783247838\). A finite-size requirement \(m\ge6.18d\) is **FALSE**. A regular three-row plane design gives \(\beta=\sqrt3<2\) at \(m/d=1.5\). |
| 13 | **PROVED** for \(\liminf\beta\) at \(m/d\to4\), using conservative rounding. |
| 14 | **PROVED** for every \(d\ge3,m=2d-1\). The stronger formula is attained at \(d=3\), and tightness of those optimizers follows from Theorem 3. |
| 16, finite lower bound | **PROVED** as nearest rounding of the best displayed finite-size bound. Use “about 2.01” or the bound with more digits and downward rounding. |
| 16, Gaussian median | **GAP that you cannot fix** as a proved population inequality using the materials supplied. There is no probability proof or original simulation in the folder. Independent witnesses support it statistically as detailed below. An empirical version is a **GAP that you can fix** by giving the witness method, sample size and count. |
| 18, floors and Gaussian approach | **PROVED** with rounded floors and convergence in probability as \(m/d\to\infty\). [Xia, Xu and Xu, Theorems 2.2 and 4.1](https://arxiv.org/html/2404.07515v2). |
| 18, fixed Gaussian oversampling | **PROVED** with probability tending to one at each fixed aspect ratio above two. [Bandeira, Cahill, Mixon and Nelson, Theorem 20](https://arxiv.org/pdf/1302.4618). |
| 18, critical Gaussian exponential growth | **PROVED** as a high-dimensional probabilistic result. The cited papers show exponential decay for \(L=\omega\); \(U\) has only polynomial scale. [Shmalo, Corollary 1.2](https://arxiv.org/html/2607.06249v1) and [Gaussian Critical-Threshold Instability, high-probability theorem](https://arxiv.org/html/2609.28198v1). |
| 18, universal conjecture and priority | **PROVED** for attribution of the full-spark conjecture with row-norm normalization. **GAP that you can fix** in prior-art scope. The cited Gaussian results leave the universal conjecture unresolved, and Balan and Wang already reported the critical power-law order and fixed-surplus instability. Limit the search statement to sources checked and the specific proportional-surplus bound. A global priority or open-status conclusion does not follow from those sources. [Balan and Wang, Section 5 and Conjecture 5.1](https://www.cscamm.umd.edu/publications/ACHA2015paper_CS-16-05.pdf). |
| 20 | **GAP that you can fix.** The hand proofs are present, but verify.py was absent in the review folder. Name the checker actually supplied. Update the review status to reflect this Part II audit. |

## What ran

From the review folder, I ran python -B out/check.py and python -B out/check.py gaussian. Free physical memory before the final runs was 7,285,612 and 7,274,004 KiB. Numerical libraries were set to one thread. The final runs took 4.1 and 9.4 seconds, with peak working sets of 90.9 and 87.7 MiB. The checker includes the real unit-vector endpoints, complex distance endpoints, both asymptotic branches, every integer \(k\) for the finite example, zero leftover, volume counts at ranks \(d-2,d-1,d\), degenerate cyclic windows, and complementary square subblocks.

For each real frame I enumerated all \(2^{m-1}\) unordered partitions and evaluated both terms in (1). The resulting \(\beta\) is exhaustive for each frame, to floating-point precision. I initialized with known constructions where available and random Parseval frames, then accepted QR-retracted steps that improved the exhaustive objective. The search gives feasible values at the other sizes without establishing global optima.

| \((m,d)\) | Partitions | Best \(\beta\) found |
|---|---:|---:|
| (3,2) | 4 | 1.732050808 |
| (4,2) | 8 | 1.717652424 |
| (5,2) | 16 | 1.683620015 |
| (5,3) | 16 | 3.618033989 |
| (6,3) | 32 | 1.902113033 |
| (7,3) | 64 | 1.906577680 |
| (7,4) | 64 | 9.529341748 |
| (8,4) | 128 | 4.262540121 |

For the Gaussian check, QR supplies a Parseval factor that differs from the whitened Gaussian matrix only by a right orthogonal transform. From random partitions, alternate least eigenvectors and rowwise lower-energy assignments. Each pair of unit vectors supplies a certified lower bound on \(\beta\) via (4), up to numerical evaluation. Search failures are inconclusive. An initial 16-restart run found 18 certificates out of 64. The 96-restart rerun with fresh seed 43729 found 37 of 40 certificates at least 9.98. The median witness bound was 10.08551. Against success probability at most \(1/2\), the one-sided binomial \(p\)-value is \(9.73\times10^{-9}\), and the one-sided 95% lower confidence bound for success probability is 0.8174. This supports the median claim statistically. Exact \(\beta\) at size \(150\times50\) and a sampling-free population bound remain unverified.

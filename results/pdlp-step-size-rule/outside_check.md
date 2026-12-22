> **What this is.** The report of Gemini Neon, the outside model that checked this result and tried to find faults in it. It was written **before the final corrections**, so some points below were fixed afterwards. The current statement is in [claim.md](claim.md). Files that the report mentions but that are not in this folder were the checker's own working files.

# Referee Report: PDLP Adaptive Step Size Convergence Proof (`proof_q5`)

## Overall Verdict

- **Theorem (2) and Parts (a)–(d)**: **PROVED** (valid for the solver-implemented rule with trial counter $i = 1, 2, \dots$; minor documentation/precision notes below).
- **3×3 Certified Growth Example**: **PROVED** (independently certified in 6000-bit interval arithmetic; passes $10^{30}$ at trial **2262** under the OR-Tools convention and at trial **1452** under the `abs` convention).
- **OR-Tools 9.15 Empirical Check in `claim.md`**: **NOT CHECKED** (OR-Tools is not installed in the local Python environment).

---

## Detailed Check (Items 1–10)

### 1. Match to PDLP Papers and Solver Sources — **PROVED (with paper-vs-code discrepancies noted)**

Checked directly against `arXiv:2106.04756` (HTML), `arXiv:2501.07018` (HTML), `google/or-tools` (`ortools/pdlp/primal_dual_hybrid_gradient.cc`, `ortools/pdlp/solvers.proto`), `google-research/FirstOrderLp.jl` (`src/primal_dual_hybrid_gradient.jl`), and `jinwen-yang/cuPDLP.jl` (`src/primal_dual_hybrid_gradient_gpu.jl`):

- **Exponents**: `0.3` (reduction) and `0.6` (growth) match `2106.04756` Alg. 2, `2501.07018` Alg. 2, OR-Tools `solvers.proto` L184/L189, and `FirstOrderLp.jl`.
- **Trial index `i` (counting rejected trials)**:
  - **Code (exact match)**: OR-Tools (`primal_dual_hybrid_gradient.cc` L2614–2630) sets `total_steps_attempted = num_rejected_steps_ + inner_iterations + iterations_completed_ + 1` (starting at `1` on the first trial) and uses `(total_steps_attempted + 1.0)^(-p)` and `^(-q)`. `FirstOrderLp.jl` (L664, L718–726) and `cuPDLP.jl` (L405) increment `total_number_iterations` on every trial (including rejected ones) starting from `0 -> 1` and use `(total_number_iterations + 1)^(-p)` and `^(-q)`. This matches `proof.md` (`i = 1, 2, ...`, exponents on `i + 1`).
  - **Papers' pseudocode discrepancy (GAP you can fix by noting)**: In both `2106.04756` and `2501.07018` (Alg. 1–2), `k` is initialized to `0` and incremented only in the outer loop (per accepted step, not on rejected trials). Literally evaluated at `k = 0`, `(1 - (k+1)^{-0.3}) = 0`, which is an off-by-one typo in the papers' pseudocode that the actual implementations avoid. (If `k` starts at `1` and counts accepted steps only, Steps 3–4 of `proof.md` still hold with `i >= j` replaced by `k = j`.)
- **Denominator sign convention**:
  - OR-Tools (`ComputeNonlinearity` L1959) computes `-delta_primal . (A^T delta_dual) = -dy^T A dx`, with `ComputeMovement` (L1949) equal to `0.5 ||Delta||_omega^2`, giving `movement / nonlinearity = ||Delta||^2 / (-2 dy^T A dx)`. Matches `proof.md`.
  - `FirstOrderLp.jl` (L544) and `cuPDLP.jl` (L330) take `abs(primal_dual_interaction)`, giving `||Delta||^2 / (2 |dy^T A dx|)`. Matches `proof.md`.
  - Note: `2106.04756` Alg. 2 L6 and `2501.07018` Alg. 2 L6 print `+2(y'-y)^T A(x'-x)` in the denominator despite their own update signs requiring `-2(y'-y)^T A(x'-x)` (a sign typo in the papers' pseudocode, corrected in OR-Tools).
- **Non-positive denominator**: OR-Tools (L2599–2601), `FirstOrderLp.jl` (L697–701), `cuPDLP.jl` (L384–392), and `2501.07018` Alg. 2 L6 all set `step_size_limit = +inf` when denominator `<= 0`. (`2106.04756` Alg. 2 omits the piecewise `otherwise inf` branch.) Matches `proof.md`.
- **Initial step**: OR-Tools (L1204–1208) uses `1.0 / max(1e-20, constraint_matrix_abs_max())` (`1 / max |a_ij|`, times `initial_step_size_scaling`, default 1). `FirstOrderLp.jl` (L823) uses `1.0 / norm(A, Inf)`, which in Julia is also the elementwise `max |a_ij|`. Matches `proof.md` (`e_1 = 1/90` on the 3×3 example).
- **Quoted sentence**:
  - `2106.04756` §3.6 verbatim: *"We do not have a proof of convergence for the adaptive step size rule (Section 3.1)."*
  - `2501.07018` §3 verbatim: *"we do not have a proof of convergence for the adaptive step size rule or primal weight update scheme."*
  - `2610.01546` (Oct 2026, Appendix C.1) verbatim: *"to the best of our knowledge, no convergence guarantee has been established for the adaptive step-size rule used in practical PDLP-style solvers"*.

---

### 2. Step 1 (One-Step Inequality) — **PROVED**

- **Prox optimality**: From (1), $(\omega/\eta)(x - x^+) + A^\top y \in \partial g(x^+)$ and $(y - y^+)/(\eta\omega) - A(2x^+ - x) \in \partial h(y^+)$. Both signs are exact.
- **Subgradient inequalities**: Adding $g(x^+) - g(u) \le \xi^\top(x^+ - u)$ and $h(y^+) - h(v) \le \zeta^\top(y^+ - v)$ to $-v^\top A x^+ + y^{+\top} A u$ yields the stated bound with
  $$C = y^\top A(x^+ - u) - (y^+ - v)^\top A(2x^+ - x) - v^\top A x^+ + y^{+\top} A u.$$
- **Algebraic simplification**: Substituting $2x^+ - x = x^+ + (x^+ - x)$ cancels $\pm v^\top A x^+$ and gives
  $$C = (y - y^+)^\top A(x^+ - u) + (y^+ - v)^\top A(x - x^+).$$
  This matches the bilinear cross-terms of $B_\eta(z - z^+, z^+ - w)$.
- **Identity & (3)**: For any symmetric bilinear form $B$ (including indefinite $B_\eta$), $2B(r-s, s-t) = B(r-t,r-t) - B(s-t,s-t) - B(r-s,r-s)$. Setting $(r,s,t) = (z, z^+, w)$ and using $W_\eta(-d) = W_\eta(d)$ yields (3) with exact signs.

---

### 3. Step 2 & Step 3 — **PROVED**

- **Step 2 (both sign conventions)**: Under both $I = -2\Delta_y^\top A\Delta_x$ (OR-Tools) and $I = 2|\Delta_y^\top A\Delta_x|$ (FirstOrderLp.jl / cuPDLP.jl), $I \ge -2\Delta_y^\top A\Delta_x$.
  - If $I > 0$ and accepted ($\eta \le \|\Delta\|^2/I$), then $W_\eta(\Delta) = (\|\Delta\|^2 + 2\eta\Delta_y^\top A\Delta_x)/\eta \ge (\|\Delta\|^2 - \eta I)/\eta \ge 0$.
  - If $I \le 0$, then $-2\Delta_y^\top A\Delta_x \le I \le 0 \implies 2\Delta_y^\top A\Delta_x \ge 0$, so $W_\eta(\Delta) \ge 0$.
  Hence $-W_\eta(z^+ - z) \le 0$ can be dropped from (3).
- **Step 3**:
  - $2|d_y^\top A d_x| \le 2a|d_x||d_y| = 2a(\sqrt{\omega}|d_x|)(|d_y|/\sqrt{\omega}) \le a\|d\|^2$, independent of $\omega$. Thus $1/\bar{e}_i \le a$ for all $i$ (including $\bar{e}_i = \infty$).
  - At $i = 1$: $1/e_1 \le S = \max\{1/e_1, a/(1-2^{-p})\}$ holds by definition; $\varepsilon_1 = 2^{-p} \le 1/2 < 1$ since $0 < p \le 1$.
  - Induction: since $\varepsilon_i = (i+1)^{-p} \le 2^{-p} < 1$ and $\delta_i > 0$, both branches of $1/e_{i+1} = \max\{(1/\bar{e}_i)/(1-\varepsilon_i), (1/e_i)/(1+\delta_i)\}$ are $\le S$. Also $a < a/(1-2^{-p}) \le S$.
  - Finiteness of rejection runs: if $e_i \le 1/a$, then $e_i \le \bar{e}_i$ so trial $i$ is accepted. On every rejected trial, $e_i > \bar{e}_i \implies e_{i+1} \le (1-\varepsilon_i)\bar{e}_i < (1-\varepsilon_i)e_i$. Since $0 < p \le 1$, $\sum \varepsilon_i = \infty$, so $\prod (1-\varepsilon_i) \to 0$ and $e_i$ must eventually drop to $\le 1/a$.

---

### 4. Step 4 (Decrease of $1/e_i$) — **PROVED**

- **Trials between $\eta_0$ and $\eta_{K-1}$**: Let $i_0 < i_1 < \dots < i_{K-1}$ be the trial indices of the $K$ accepted steps ($\eta_j = e_{i_j}$). The transitions between $\eta_0$ and $\eta_{K-1}$ are $i \to i+1$ for $i \in \{i_0, \dots, i_{K-1}-1\}$. This set consists of the first $K-1$ accepted trials $i_0, \dots, i_{K-2}$ plus all rejected trials between them.
- **Per-trial change**: On rejected trials, $e_{i+1} < e_i \implies 1/e_{i+1} > 1/e_i$ (zero decrease). On accepted trial $i$, $1/e_i - 1/e_{i+1} \le (1/e_i)\delta_i/(1+\delta_i) \le S\delta_i$.
- **Index bound**: The $j$-th accepted trial ($j = 1, \dots, K-1$, i.e., $i_{j-1}$) has at least $j$ trials up to and including it, so $i_{j-1} \ge j$ and $\delta_{i_{j-1}} \le (j+1)^{-q}$.
- **Sum-to-integral**: Since $t^{-q}$ is strictly decreasing for $q > 0$, $(j+1)^{-q} \le \int_j^{j+1} t^{-q}\,dt$, so $\sum_{j=1}^{K-1}(j+1)^{-q} \le \int_1^K t^{-q}\,dt = (K^{1-q}-1)/(1-q) \le K^{1-q}/(1-q)$ (also valid for $K = 1$, where the empty sum is $0$).
- **Subsequence positive variation**: Since $(s_j - s_{j-1})_+ \le \sum_{i=i_{j-1}}^{i_j-1}(1/e_{i+1} - 1/e_i)_+$, summing over $j=1,\dots,K-1$ gives $\sum_{j=1}^{K-1}(s_j - s_{j-1})_+ \le P_{\text{all}} = s_{K-1} - s_0 + N$.

---

### 5. Step 5 (Telescoping and Constants) — **PROVED**

- **Telescoping**: $W_{\eta_j}(d) - W_{\eta_{j-1}}(d) = (s_j - s_{j-1})\|d\|^2$ since $2d_y^\top A d_x$ is $\eta$-independent. Summing (3) over $j=0,\dots,K-1$ gives
  $$2\sum_{j=0}^{K-1}[\Phi(x_{j+1},v)-\Phi(u,y_{j+1})] \le W_{\eta_0}(z_0-w) - W_{\eta_{K-1}}(z_K-w) + R^2\sum_{j=1}^{K-1}(s_j-s_{j-1})_+.$$
- **Boundary terms**: $W_{\eta_0}(z_0-w) \le (s_0 + a)R^2$ and $-W_{\eta_{K-1}}(z_K-w) \le aR^2$. Combining with Step 4 cancels $s_0$ and yields $(2a + s_{K-1} + N)R^2 \le (3S + N)R^2$.
- **Constants & $K = 1$**: Dividing by $2K$ and applying Jensen's inequality gives $(SR^2/K)(3/2 + K^{1-q}/(2(1-q)))$. For $K = 1$, $N = 0$ and $(2a+s_0)R^2/2 \le (3/2)SR^2$, which satisfies both the $3/2$ bound and Theorem (2)'s loosened constant $2$ ($3/2 < 2$).
- **Numerical values for $p = 0.3, q = 0.6$**:
  - $1/(2(1 - 0.6)) = 1/0.8 = 1.25$ (exact).
  - $1/(1 - 2^{-0.3}) = 5.3262996735629\ldots \le 5.33$ (conservative upper bound).
  - Remark for $q > 1$: $\int_1^K t^{-q}\,dt \le 1/(q-1)$ gives $O(1/K)$, exact.

---

### 6. Parts (a)–(d) — **PROVED**

- **(a)**: Immediate from (2) since $z_0$ and all prox iterates $z_j$ lie in $\operatorname{dom} g \times \operatorname{dom} h$, so $R_K(w) \le D$.
- **(b) Uniform average**: For bounded $\{z_j\}$, $R_K(w)$ is bounded for each fixed $w$, so RHS $\to 0$; closedness (l.s.c.) of $g, h$ yields $\Phi(\hat{x},v) \le \Phi(u,\hat{y})$ for all $u \in \operatorname{dom} g, v \in \operatorname{dom} h$, and properness of $g, h$ forces $\hat{x} \in \operatorname{dom} g, \hat{y} \in \operatorname{dom} h$.
- **(b) $\eta$-weighted average**: Verified step by step:
  - $V_\eta(d) = \eta W_\eta(d) = \|d\|^2 + 2\eta d_y^\top A d_x \implies V_{\eta_j}(d) - V_{\eta_{j-1}}(d) = 2(\eta_j - \eta_{j-1})d_y^\top A d_x \le a|\eta_j - \eta_{j-1}|R^2$.
  - $V_{\eta_0}(z_0-w) \le (1 + a\eta_0)R^2$ and $-V_{\eta_{K-1}}(z_K-w) \le a\eta_{K-1}R^2$.
  - Since $e_i$ decreases on rejected trials and increases by at most $\delta_i e_i$ on accepted trials, $(\eta_j - \eta_{j-1})_+ \le \delta_{i_{j-1}}\eta_{j-1} \le (j+1)^{-q}\eta_{j-1}$, so positive variation $P \le U := \sum_{j=1}^{K-1}(j+1)^{-q}\eta_{j-1}$.
  - Hence $\eta_{K-1} = \eta_0 + P - M \le \eta_0 + U$ and total variation $P + M = 2P + \eta_0 - \eta_{K-1} < 2U + \eta_0$, giving RHS $\le R^2(1 + 3a\eta_0 + 3aU)$ (in fact $\eta_{K-1}$ cancels to $1 + 2a\eta_0 + 2aU$, so $1+3a\eta_0+3aU$ is valid).
  - Since $\eta_j \ge 1/S$, $T = \sum_{j<K}\eta_j \ge K/S \to \infty$, and for any $J$, $U/T \le \frac{1}{T}\sum_{j\le J}(j+1)^{-q}\eta_{j-1} + (J+1)^{-q}$, so $U/T \to 0$. Matches PDLP's $\eta$-weighted average (`primal_average_.Add(..., step_size_)` in OR-Tools L2610).
- **(c)**: Direct contrapositive of (2) for $q = 0.6$.
- **(d) Restarts & primal-weight changes**:
  - Step 3's bound $1/\bar{e}_i \le a$ is independent of $\omega$.
  - **Solver verification**: In both OR-Tools (`primal_dual_hybrid_gradient.cc` L2614–2615, L2641, L3042, L3046) and `FirstOrderLp.jl` (L664, L730, L816), **both the trial counter and `step_size_` carry over across restarts** (neither is reset on restart). Therefore $1/e_i \le S$ holds globally across all epochs and the $j$-th accepted trial of any epoch has global index $i \ge j$, so (2) holds on every epoch with that epoch's $K, z_0, R_K, \omega$.

---

### 7. Independent 3×3 Example Check — **PROVED**

Implemented from scratch in `out/referee_checks.py` (6000-bit `mpmath.iv` interval arithmetic, independent of `verify.py`) and cross-checked in 200-digit `mpmath.mp`:

| Sign convention | First trial passing $10^{30}$ | Accepted steps | Certified $\|z\|_\infty$ at that trial | $\min \|Ax\|_\infty$ over accepted iterates |
|---|---:|---:|---|---|
| **OR-Tools** ($I = -2\Delta_y^\top A\Delta_x$) | **2262** | 2134 | $[1.211830\times 10^{30},\; 1.211830\times 10^{30}]$ (6000-bit `iv`, 0 undecided signs) | $\ge 0.202532 > 0.2$ |
| **FirstOrderLp / `abs`** ($I = 2|\Delta_y^\top A\Delta_x|$) | **1452** | 1367 | $2.548010\times 10^{30}$ (200-digit `mp`) | $0.202532 > 0.2$ |

The constant-step comparison in `proof.md` ($\|z_k - z^*\|^2 \le \frac{1+\eta a}{1-\eta a}\|z_0 - z^*\|^2$ for $\eta < 1/a$) is also **PROVED** from $(\frac{1}{\eta}-a)\|d\|^2 \le W_\eta(d) \le (\frac{1}{\eta}+a)\|d\|^2$ and $W_\eta(z_{j+1}-z^*) \le W_\eta(z_j-z^*)$.

Minor editorial note in `proof.md`: it references "the trial recorded in `notes.md`", which is not present in this folder (the trial `2262` is in `claim.md`).

---

### 8. OR-Tools Run — **NOT CHECKED**

`ortools` is not installed in the local Python environment (`importlib.util.find_spec('ortools')` returned `None`), and no packages were installed. Thus the OR-Tools 9.15 empirical check in `claim.md` was not verified.

---

### 9. Prior Work (through December 2026) — **NO PRIOR PROOF FOUND**

Searched arXiv (`math.OC` and full-text API queries through December 17, 2026) and web indices (DataCite API timed out on both queries):
- **Goldstein et al. (arXiv:1305.0546, Thms. 1–2)**: Require bounded steps (Condition A), summable relative step decreases $\sum \varphi_k < \infty$ (Condition B), and a strict spectral/backtracking margin (C1/C2). PDLP's rule with $p=0.3, q=0.6 \le 1$ and acceptance $\eta \le \bar{\eta}$ guarantees neither.
- **2024–Dec 2026 arXiv literature**: Checked `2410.01979` (Auto-conditioned PDHG), `2501.07018` (PDLP journal paper, repeats "no proof"), `2506.17650` (Online preconditioning), `2603.00644` (Average-spectrum adaptive PDHG), `2606.08638` (Parameter tuning with generalization guarantees), `2610.01546` (GALLOP, Oct 2026, explicitly states no convergence guarantee is known for PDLP's adaptive step-size rule), and Nov–Dec 2026 papers (`2611.41028`, `2612.05025`, `2612.07691`, `2612.28155`). None proves convergence of PDLP's adaptive step-size rule or a general rule containing it.

---

### 10. Accuracy of Every Sentence and Number in `claim.md`

- **Question (quotes & citations)**: **Accurate** (`2106.04756` §3.6, `2501.07018` §3, `2610.01546` App. C.1 all verified verbatim).
- **Result 1**: **PROVED**, with two minor precision notes (**GAP you can fix**):
  1. `claim.md` writes `5.33‖A‖` without specifying the spectral norm `‖A‖₂` (which `proof.md` defines as `a = ‖A‖₂`); $1/(1-2^{-0.3}) \approx 5.32630 < 5.33$ is a valid conservative upper bound.
  2. `claim.md` does not note that the theorem models the **solver-implemented** rule (trial counter $i \ge 1$ counting rejected trials, matching OR-Tools / FirstOrderLp.jl / cuPDLP.jl) rather than the off-by-one pseudocode in `2106.04756`/`2501.07018` Alg. 1–2.
- **Result 2**: **PROVED** (3×3 integer LP, initial norm 1, passes $10^{30}$ at trial `2262`, certified in interval arithmetic, finite-time growth).
- **Solver check**: **NOT CHECKED** (OR-Tools not installed).
- **Closest work & What changes**: **Accurate**.

---

## Commands and Code Run

1. Checked folder contents and Python packages (`ortools: False`, `mpmath/sympy/scipy/numpy: True`).
2. Fetched raw source files from GitHub (`google/or-tools` `primal_dual_hybrid_gradient.cc` & `solvers.proto`, `google-research/FirstOrderLp.jl` `primal_dual_hybrid_gradient.jl`, `jinwen-yang/cuPDLP.jl` `primal_dual_hybrid_gradient_gpu.jl`) and HTML/API from `arxiv.org` (`2106.04756`, `2501.07018`, `2610.01546`, and arXiv API queries through Dec 2026).
3. Ran independent 6000-bit interval-arithmetic verifier (`out/referee_checks.py`) for the 3×3 LP (OR-Tools convention: certified pass of $10^{30}$ at trial 2262) and 200-digit `mpmath` check for both OR-Tools (trial 2262) and `abs` (trial 1452) conventions.
4. Computed constants $1/(1-2^{-0.3}) \approx 5.3262997$ and $1/(2(1-0.6)) = 1.25$ in 50-digit `mpmath`.

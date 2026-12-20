# Phase 2B — Cross-Family Independent Verification Report (Track-B Recovery Cohort, Wave 1)

**Verifier Family:** Gemini Neon (independent cross-family verification against Codex Astra 6.3 bundles)  
**Scope:** Four high-priority Track-B mathematical manuscripts in `papers/bundles/` verified from first principles using fresh original-model Python checks (zero reuse of bundle `dumb_verifier.py` or `falsify.py`).  
**Spend / Side Effects:** `$0` spend, zero commits/pushes, no bundle/database/script files modified.

---

## Executive Summary

| Manuscript | Verdict | Original-Model Check Result | Gaps / Limitations Found | Publication Readiness |
|---|---|---|---|---|
| **1. `c19_paper_diff_priv`**<br>*(Optimal Approximate Local DP Channel)* | **CONFIRMED** | **PASS** — Max discrepancy $1.44 \times 10^{-15}$ across 15 unrestricted HiGHS LPs (all 3 branches `RR`/`E`/`U` + boundaries + pure mixtures); exact rational match on example $(a,b,c)=\frac{1}{195}(55,29,8)$, $R^\star=\frac{164}{195}$, $R_{\text{mix}}=\frac{168}{195}$. | **None in proof.** General symmetry + 4-event LP dual reduction is completely airtight. Minor note: priority remains provisional (Crossref/DataCite only, no full arXiv/OpenAlex sweep). | **High (Ready for arXiv / IEEE TIFS or JMLR short note)** after a targeted arXiv/OpenAlex priority check and adding an explicit remark on why $h \ge 2$ in the $A < s$ branch. |
| **2. `c19_paper_quantum_comp`**<br>*(2-Range Cycle XOR Bell Game)* | **CONFIRMED** | **PASS** — Exact brute-force classical match ($0$ error); unrestricted $3n$-vector Tsirelson SDP matches formula to $\le 8.2 \times 10^{-10}$ on $n=8,12$; direct $\mathbb{C}^2\otimes\mathbb{C}^2$ qubit optimization strictly falls short inside $I_k$ (gaps $5.7\times 10^{-4}$ to $2.3\times 10^{-3}$) and attains $0$ gap outside (including rank-3 $I_5$). | **None in proof.** Vandermonde 5-point interpolation on $\le 4$ frequencies + Schmidt-support Clifford algebra proof of $D \ge 2^{\lfloor r/2 \rfloor}$ is rigorous and complete. Noise robustness / self-testing stability is explicitly out of scope. | **High (Ready for arXiv / Quantum or PRA)** after confirming priority against Vértesi–Pál / Slofstra / Eriksson (2026) full text and optionally adding a brief noise-robustness remark. |
| **3. `c18_paper_optimization`**<br>*(Variable Gradient Steps under Bare-Majority Erasures)* | **CONFIRMED** | **PASS** — Independent root solve gives $K_* = 1.233703757069$ (matching $(1.233703757, 1.233703758)$). Split-initialized multi-start + exact polynomial-root evaluation on $k=2,3,4$ matches paper to $\le 10^{-11}$ with zero unrestricted schedules beating $\mathcal{V}_k(K)$. | **None in bare-majority theorem.** Probe of **$k+2$ survivors** confirms neither 2-level compression nor $K_*$ generalizes: 3-level unbalanced schedules strictly beat balanced 2-level schedules (e.g., $k=3, m_{\text{surv}}=5, K=5$: $0.4686\,B_0$ vs $0.5702\,B_0$; $k=4, m_{\text{surv}}=6, K=2$: $0.5335\,B_0$ vs $0.5497\,B_0$ vs $B_0$). | **High (Ready for arXiv / SIOPT or Math. Prog. short paper)** as a crisp exact classification for bare-majority erasures; note explicitly that $k+2$ breaks 2-level compression. |
| **4. `c16_paper_control_dyn`**<br>*(Kuramoto Path Closing / Multiple Windings)* | **CONFIRMED (with tighten-able $m\ge 6p$ hypothesis)** | **PASS** — Universal load radius $1-\eta = 0.672872561520$ confirmed from $16\eta^4-8\eta^2-\eta+1=0$. Direct nodal $\sin$-flow equilibrium reconstruction satisfies $\|\omega - E\operatorname{diag}(w)\sin(E^\top\theta)\|_\infty \le 3.6\times 10^{-11}$ with exact $(p-1)$ vs $\ge p$ transition across all Table 1 cases. | **No gap in stated theorems.** Hypothesis probe shows: (i) $m \ge 6p$ is **non-tight** (holds down to $m=4$ for $p=2$ and $m=9$ for $p=3$), but **cannot be dropped entirely** ($p=3$ genuinely fails Theorem 1 at $m=6,7,8$ because $(\delta+B)/q > \pi/2$ clips); (ii) $b \ge 1$ **cannot be dropped unconditionally** (closing-edge saturation breaks Theorem 1 at small $b$, e.g. $p=1,m=6,b=0.10$ fails at $r=0.3588$ via constant profile; $p=2,m=12,b\le 0.30$ fails at $r=0$). | **High (Ready for arXiv / SIAM J. Appl. Dyn. Syst. or Chaos)**; optionally tighten $m \ge 6p$ to the exact non-clipping condition $(\delta + B(h_*))/q \le \pi/2$ (and $b > h_*$ + no closing-edge saturation) to strengthen Theorem 1 cleanly. |

---

## Detailed Verification Findings

### 1. `c19_paper_diff_priv` — When Revealing the Input Is Suboptimal under Approximate Local Privacy

- **Theorem Audited:** For $r \ge 2$ parts of size $m \ge 2$ ($h=m-1, k=(r-1)m, s=wh, 0\le w\le 1$) and $(\varepsilon,\delta)$-LDP with $A=e^\varepsilon \ge 1, \delta \in [0,1]$, the minimax worst-input reconstruction risk is $R^\star(A,\delta) = 1 - \delta + (s-A)c$, where $c = (1-\delta)/(A+k+h)$ for $A \ge s$ and $c = \max\{c_E, c_U\}$ for $A < s$. Truthful-disclosure mixtures achieve $R_{\text{mix}} = (1-\delta)R^\star(A,0)$, which is strictly suboptimal iff $1 < A < s$ and $0 < \delta < 1$, with peak gap at $\delta_* = hA(A-1)/(B + hA(A-1))$.
- **Independent Original-Model Verification:**
  - Built an unrestricted $n^2$-variable + $n^2(n-1)$-slack HiGHS LP (`scipy.optimize.linprog`) enforcing $\sum_y [P(y\mid x) - A P(y\mid z)]_+ \le \delta$ for all ordered pairs $(x,z)$ with zero symmetry assumptions, plus separate pure-LDP LPs ($\delta=0$) to compute $R_{\text{mix}}$ directly.
  - Tested 15 configurations spanning $(r,m) \in \{(2,2),(3,2),(2,3),(3,3),(2,4)\}$, all three branches (`RR`, `E`, `U`), exact switch point $\delta_* = 2/9$, and boundary endpoints ($A=1, A=s, \delta=0, \delta=1, w=0$).
  - **Result:** Maximum absolute discrepancy across all 15 LPs and mixture comparisons was **$1.44 \times 10^{-15}$** (machine precision). Exact `fractions.Fraction` check reproduced $(a,b,c) = (\frac{11}{39}, \frac{29}{195}, \frac{8}{195})$, $R^\star = \frac{164}{195}$, $R_{\text{mix}} = \frac{56}{65} = \frac{168}{195}$, gap $= \frac{4}{195}$.
- **Proof & Reduction Assessment:**
  - **Soundness:** Airtight. Averaging over $S_r \wr S_m$ preserves convexity of $(\varepsilon,\delta)$-LDP and bounds worst-case risk. The 4-row LP relaxation drops nonnegativity and ordering, yet its explicit dual weights match the feasible primal construction across all 3 branches.
  - **Edge-case check:** In the converse proof for $A < s$, the inequality $h + (k-1)A - H = 2h - k + (k-2)A \ge 2h - 2 > 0$ relies on $h \ge 2$. Since $s = wh \le h$ and $A \ge 1$, the regime $A < s$ forces $h > 1$, i.e. $h \ge 2$ automatically (and $k = (r-1)m \ge 2$). No gap exists.
  - **Mixture lower bound:** Conditioning on the pure branch of any independent $(1-\delta)$-pure / $\delta$-arbitrary mechanism (even with coin disclosure and postprocessing) yields a valid pure $A$-LDP channel, proving $R_{\text{mix}} = (1-\delta)R^\star(A,0)$ cleanly.
- **Concrete Next Step for Publication:** Conduct an arXiv + OpenAlex prior-art check on approximate LDP under non-Hamming metric losses (beyond Crossref/DataCite), add one clarifying sentence noting $h > A \ge 1 \implies h \ge 2$ in the $G/H > h$ step, and prepare for submission (e.g., *IEEE TIFS* or *JMLR*).

---

### 2. `c19_paper_quantum_comp` — Dimension Transitions in a Two-Range XOR Game on a Cycle

- **Theorem Audited:** On a cycle $C_n$ with $n = 4m \ge 8$ and edge-length weights $(1, w)$ for steps $s \in \{1, 2\}$, $\beta_C = \max(1, \tfrac{1}{2}+w)/(1+w)$ and $\beta_Q = \max_{(X,Y)\in \mathcal{P}}(\sqrt{X} + w\sqrt{Y})/(2(1+w)) > \beta_C$. Exact quantum optimality requires local complex dimension $4$ on the $m-1$ disjoint open intervals $I_k$ ($m \le k \le 2m-2$) and $2$ everywhere else (including the rank-3 interval $I_{2m-1}$).
- **Independent Original-Model Verification:**
  - **Classical:** Exact brute-force enumeration over all $2^{n-1}$ Alice sign assignments for $n=8, 12$ matched $\beta_C$ to machine precision ($\le 1.1\times 10^{-16}$).
  - **Unrestricted Quantum (Tsirelson SDP):** Formulated the full $3n \times 3n$ PSD Gram-matrix SDP ($\operatorname{diag}(G)=1$, no symmetry constraints) directly from the game's payoff matrix using CVXPY/SCS across 8 settings at $n=8, 12$. All 8 matched $\beta_Q$ to **$\le 8.2 \times 10^{-10}$**, with SDP Gram ranks matching the predicted $\{2, 3, 4\}$.
  - **Direct $\mathbb{C}^2 \otimes \mathbb{C}^2$ Qubit Optimization:** Parameterized general 2-qubit Schmidt states $\cos t|00\rangle + \sin t|11\rangle$ and arbitrary Bloch-sphere Alice reflections $A_i = \vec{n}_i \cdot \vec{\sigma}$ with exact trace-norm maximization over Bob's $2\times 2$ reflections (10 BFGS restarts per setting):
    - Inside dim-4 intervals: strict qubit shortfall confirmed at $n=8, w=0.70$ ($\text{gap} = 2.289 \times 10^{-3}$), $n=12, w=0.30$ ($\text{gap} = 5.66 \times 10^{-4}$), and $n=12, w=\sqrt{7/5}$ ($\text{gap} = 1.789 \times 10^{-3}$).
    - Outside dim-4 intervals (including rank-3 $n=12, w=0.10$ in $I_5$): exact qubit attainment confirmed ($\text{gap} = 0.000000$).
- **Proof & Dimension-Bound Assessment:**
  - **Soundness:** Complete and rigorous. The Parseval upper-hull reduction cleanly restricts optimal Fourier support to $\le 4$ frequencies (counting conjugates). Five known consecutive Gram entries (offsets $0, \pm 1, \pm 2$) uniquely determine all rows via Vandermonde interpolation.
  - **General Dimension Proof:** The operator-level necessity proof in Section 4 is self-contained and airtight: compressing to Schmidt support of rank $D$, upgrading contractions to reflections, using $(L\otimes I)\psi = (I\otimes B_{i,s})\psi \implies L^2 = I$ to get $\frac{1}{2}\{A_i, A_j\} = \langle u_i, u_j\rangle I$ on offsets $0, \pm 1, \pm 2$, transferring Fourier support via injectivity of $M \mapsto (M\otimes I)\psi$, and extending anticommutation to all pairs via the same 5-point Vandermonde interpolation yields a $Cl_r$ representation on $\mathbb{C}^D$, forcing $D \ge 2^{\lfloor r/2 \rfloor}$.
- **Concrete Next Step for Publication:** Inspect the full text of Eriksson (2026) (`doi:10.5281/zenodo.25305979`) rather than relying on its repository abstract to finalize priority, and submit to *Quantum* or *Physical Review A*.

---

### 3. `c18_paper_optimization` — When Do Variable Gradient Steps Help If Only a Bare Majority Survive?

- **Theorem Audited:** For $2k$ fixed gradient steps on quadratics with spectrum in $[1, K]$ under $k-1$ adversarial erasures ($k+1$ survivors), variable steps strictly beat the constant schedule $B_0 = ((K-1)/(K+1))^{k+1}$ iff $k=2$ (all $K>1$) or ($k=3$ and $K < K_*$), with $1.233703757 < K_* < 1.233703758$; for $k \ge 4$ constant steps are uniquely minimax.
- **Independent Original-Model Verification (Bare Majority, $m_{\text{surv}} = k+1$):**
  - Independently solved the balance/interior crossing $E(t_*) = I(t_*) = B_0$ at $k=3$ via `scipy.optimize.brentq`, yielding **$K_* = 1.233703757069$**, confirming the paper's bracket to all 9 stated decimal places.
  - Built an exact polynomial-derivative root evaluator for $W(s) = \max_{\lambda\in[1,K]}\max_{|S|=m_{\text{surv}}} \prod_{i\in S}|1-s_i\lambda|$ and ran 25 split-initialized Nelder–Mead restarts across 11 cases ($k \in \{2,3,4\}$, $K \in \{1.05, 1.1, 1.2, 1.2337, 1.2338, 2.0, 10.0\}$).
  - **Result:** Exact formula matched to $\le 10^{-11}$ on all 11 cases; **zero** unrestricted schedules beat $\mathcal{V}_k(K)$.
  - **Proof Assessment:** Lemma 1 (compression to $k$ copies of $\alpha$ and $k$ copies of $\beta$), Lemma 2 (unimodality of $E(t)$), and the $(u,v,f)$ monotone log-derivative proof of $J'(f) > 0$ for $k \ge 3$ are completely sound.
- **Probe of $k+2$ Survivors ($2k$ steps, $k-2$ erasures):**
  - Tested unrestricted $2k$-step optimization vs balanced 2-level $(k,k)$ schedules for $m_{\text{surv}} = k+2$:
    - $k=3, m_{\text{surv}}=5, K=1.5$: unrestricted 4-level achieves **$0.2863\,B_0$** vs balanced 2-level $0.3333\,B_0$.
    - $k=3, m_{\text{surv}}=5, K=2.0$: unrestricted 3-level `[0.5295×3, 0.8007×1, 0.9264×2]` achieves **$0.3710\,B_0$** vs balanced 2-level $0.3750\,B_0$.
    - $k=3, m_{\text{surv}}=5, K=5.0$: unrestricted 3-level `[0.2056×2, 0.2993×2, 0.8009×2]` achieves **$0.4686\,B_0$** vs balanced 2-level $0.5702\,B_0$.
    - $k=4, m_{\text{surv}}=6, K=2.0$: unrestricted 3-level `[0.5232×4, 0.7404×1, 0.9455×3]` achieves **$0.5335\,B_0$** vs balanced 2-level $0.5497\,B_0$ (and strictly beats constant-step $B_0$, unlike bare-majority $k=4$!).
    - $k=5, m_{\text{surv}}=7, K=1.1$: even balanced 2-level already achieves **$0.5943\,B_0 < B_0$**.
  - **Conclusion on Generalization:** Neither the 2-level compression lemma nor the $k \le 3$ cutoff / $K_*$ threshold generalizes to $k+2$ survivors. Allowing one extra survivor breaks the equal-split endpoint obstruction and immediately unlocks multi-level (3- and 4-level) Chebyshev-like schedules with strict gains at $k \ge 4$. This aligns cleanly with the paper's own closing remark.
- **Concrete Next Step for Publication:** Paper is mathematically complete as a bare-majority classification; optionally add one concrete numerical sentence in the final remark illustrating that 3-level schedules already strictly beat 2-level schedules at $k=3,4$ for $k+2$ survivors, then submit to *SIAM J. Optim.* or *Mathematical Programming*.

---

### 4. `c16_paper_control_dyn` — How Much Load Survives Closing a Kuramoto Path? Sharp Radii for Multiple Windings

- **Theorem Audited:** For a unit-weight path of $m \ge 2$ edges with flows $f \in [-r,r]^m$ closed by an edge of weight $b \ge 1$, Theorem 1 characterizes the exact radius $r_* = 1 - h_*$ guaranteeing $\ge p$ strictly cohesive equilibria when $m \ge 6p$, with unique-up-to-symmetry extremal profile $(-r_*, r_*, x, \dots, x)$. Theorem 2 handles $p=1, 2 \le m \le 5$, and Corollary 1 proves $m=6$ is worst for $p=1$ across all $b \ge 1$, with universal inclusive radius $1-\eta \approx 0.6728725615$ where $16\eta^4 - 8\eta^2 - \eta + 1 = 0$.
- **Independent Original-Model Verification (Direct Nodal $\sin$-Flow Equations):**
  - Confirmed $1 - \eta = 0.672872561520$ directly from the quartic.
  - Constructed the full incidence matrices $E_0, E$ and nodal injections $\omega = E_0 f$, solved for phases $\theta \in (\mathbb{R}/2\pi\mathbb{Z})^{m+1}$ directly, verified $|E^\top \theta|_\infty < \pi/2$, and checked the full nodal vector residual $\|\omega - E\operatorname{diag}(w)\sin(E^\top\theta)\|_\infty$ on all five Theorem 1 rows of Table 1 (`(6,1,1), (8,1,1), (12,2,1), (12,2,3), (18,3,1)`).
  - **Result:** Every case transitioned cleanly from $\ge p$ strictly cohesive equilibria at $r_* - 10^{-6}$ to $p-1$ equilibria at $r_* + 10^{-6}$, with maximum nodal residual **$3.61 \times 10^{-11}$**.
- **Hypothesis Probe — Dropping $m \ge 6p$ and $b \ge 1$:**
  1. **Dropping $m \ge 6p$ (with $b = 1$):**
     - **$m \ge 6p$ is significantly over-conservative, but cannot be dropped unconditionally.**
     - For **even $p=2$ ($\delta=0$):** Theorem 1's formula and profile $(-r_*, 0, \dots, 0, r_*)$ remain **exact all the way down to $m=4$** (well below $6p = 12$!), matching empirical failure radii to 6 decimals at $m = 4, 5, \dots, 12$ (even though $s = d+e > 1$ for $m \le 9$; Lemma 1's convexity $g''(y) > 0$ actually holds for all $0 < s < 2$). Only $m=3$ collapses to $r_{\text{fail}} = 0$.
     - For **odd $p=3$ ($\delta=\pi$):** Theorem 1 **genuinely breaks for $m = 6, 7, 8$**, where the short-path profile $(-r, r, \dots, r)$ fails strictly earlier than Theorem 1 predicts:
       - $m=6$: Theorem 1 gives $0.295903$, actual failure at **$0.161534$**;
       - $m=7$: Theorem 1 gives $0.225550$, actual failure at **$0.204575$**;
       - $m=8$: Theorem 1 gives $0.238956$, actual failure at **$0.238823$**.
       - From **$m \ge 9$** onward, Theorem 1 holds cleanly!
     - **Exact Mechanism:** Checking the upper-angle bound $(\delta + B(h_*))/q$ reveals it exceeds $\pi/2$ at $m=6,7,8$ ($2.448, 1.906, 1.597 > \pi/2 \approx 1.571$) and drops below $\pi/2$ at $m=9$ ($1.387 < \pi/2$). Thus the true binding condition for Theorem 1 is **non-clipping** $(\delta + B(h_*))/q \le \pi/2$ (roughly $m \ge 2p + 2$ for even $p$ and $m \ge 2p + 3$ for odd $p$), NOT $m \ge 6p$.
  2. **Dropping $b \ge 1$:**
     - **Cannot be dropped unconditionally.** While Theorem 1 continues to hold for $b < 1$ whenever $b$ is large enough to prevent closing-edge saturation (e.g., $p=1, m=6, b \in [0.3, 1.0)$; $p=2, m=12, b \in [0.4, 1.0)$), it **breaks cleanly once closing-edge saturation intervenes**:
       - At $p=1, m=6, b=0.10$: Theorem 1 has no root, and the constant profile $f = (r, \dots, r)$ fails at $r = b + \sin(\pi/12) \approx 0.358819$ with $d = e = b = 0.10$ (`CLOSING_SAT`).
       - At $p=2, m=12, b \le 0.30$: Theorem 1 has no root and $r_{\text{fail}} = 0$ (even $f = 0$ has $N_b(0) < 2$ whenever $b \le \sin(\pi/8) \approx 0.3827$).
- **Concrete Next Step for Publication:** The stated theorems are completely sound as written. Before submitting to *SIAM J. Appl. Dyn. Syst.* or *Chaos*, optionally strengthen Theorem 1 by replacing the loose width estimate $m \ge 6p$ with the sharper non-clipping condition (using $0 < s < 2$ in Lemma 1) and add a brief remark explaining the closing-edge saturation obstruction for $b < 1$.

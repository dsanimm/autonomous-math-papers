[← Back to the front page](../README.md)

# Brief Guide to the Selected Research Papers

This document provides a concise overview of all **12 selected manuscripts** in this repository—**6 Tier-S priority papers** and **6 Tier-A / cross-family verified papers**—explaining each problem, its main theorem, why it matters, and how to reproduce its certificate.

> **Verification & Priority Note:** Every manuscript includes a standalone verification script (`12/12` pass out of the box). Four manuscripts (`#7` Kuramoto, `C18` erased gradient steps, `C19` approximate local DP, and `C19` cycle XOR Bell game) have additionally passed independent cross-family original-model checks ([RECOVERY_WAVE1_REPORT.md](RECOVERY_WAVE1_REPORT.md)). Full-text publication priority and external human peer review remain provisional.

---

## Tier S — Top 6 Priority Papers

### 1. Sharp Periodic Truncation Bounds for Triangular Switching with Rank-One Resets
- **Directory:** [`tier-s/01-joint-spectral-radius/`](../tier-s/01-joint-spectral-radius/) · [PDF](../tier-s/01-joint-spectral-radius/paper.pdf) · [TeX](../tier-s/01-joint-spectral-radius/paper.tex)
- **The Problem:** Estimating the joint spectral radius $J$ of a switched nonnegative matrix system by checking products up to finite length $N$ yields a lower bound $P_N \le J$. How much can finite-horizon search underestimate $J$?
- **Main Result:** For any finite alphabet of nonnegative matrices that are jointly upper triangular (directed support path height $\le h$) except for at most $r$ rank-one reset matrices, the paper derives the **exact worst-case underestimation factor** $J / P_N \le F_N(D/P_N)$ for every horizon $N \ge r(h+1)$, attained by a cycle of $r$ Jordan chains. Below $r(h+1)$, the ratio is unbounded. It also gives the exact condition $D/P_N \le 1 - h/\lfloor N/r\rfloor$ guaranteeing exact attainment ($P_N = J$).
- **Why It Matters:** Moves from qualitative finiteness (Morris, 2011) to a sharp, quantitative stopping criterion for numerical joint-spectral-radius computation.
- **Verify:** `python dumb_verifier.py` (inside `tier-s/01-joint-spectral-radius/`)

### 2. Opposite Stability with Matching Cyclic Histories in a Scalar Delay Equation
- **Directory:** [`tier-s/02-delay-equation-stability/`](../tier-s/02-delay-equation-stability/) · [PDF](../tier-s/02-delay-equation-stability/paper.pdf) · [TeX](../tier-s/02-delay-equation-stability/paper.tex)
- **The Problem:** Can local transition statistics (frequencies of all short subsequences up to length $k$) determine whether a periodically switched dynamical system is stable?
- **Main Result:** Constructs an explicit infinite family of primitive periodic delay-1/delay-2 schedules whose cyclic factor counts match up to arbitrarily high order (approaching half the period), yet exhibit **strictly opposite stability** across an open interval of gains.
- **Why It Matters:** Establishes a sharp information-theoretic limitation on predicting global dynamical stability from local statistical summaries, $k$-gram counts, or fixed-order Markov features.
- **Verify:** `python verify_theorem.py` (inside `tier-s/02-delay-equation-stability/`)

### 3. Quantized Departure Ranks in Online Load Balancing
- **Directory:** [`tier-s/03-quantized-departure-ranks/`](../tier-s/03-quantized-departure-ranks/) · [PDF](../tier-s/03-quantized-departure-ranks/paper.pdf) · [TeX](../tier-s/03-quantized-departure-ranks/paper.tex)
- **The Problem:** When an online load balancer knows machine departure order only up to $k$ coarse rank intervals, how does the choice of interval boundaries affect the maximum sustainable load?
- **Main Result:** Derives an exact minimax recursion for fractional online load balancing with $k$ truthful departure-rank intervals, proving that optimally chosen intervals support an **exponentially growing** population $K(c)\,e^{(c-1)k} + O_c(e^{(c-1)k/2})$, whereas equal-sized intervals support only **linear** growth in $k$.
- **Why It Matters:** Demonstrates that how partial future information is partitioned—not just how many buckets are provided—can create an exponential gap in scheduling capacity (relevant to spot instances, node draining, and ephemeral worker fleets).
- **Verify:** `python dumb_verifier.py` (inside `tier-s/03-quantized-departure-ranks/`)

### 4. A Sharp Order-Three Positivity Bound at a Fixed Ratio of Endpoint to Pole
- **Directory:** [`tier-s/04-order-three-positivity/`](../tier-s/04-order-three-positivity/) · [PDF](../tier-s/04-order-three-positivity/paper.pdf) · [TeX](../tier-s/04-order-three-positivity/paper.tex)
- **The Problem:** What is the largest radius of absolute monotonicity (governing positivity-preserving step-size limits in numerical time integration) for order-$\ge 3$ rational approximations to $e^z$ of degree $\le 8$?
- **Main Result:** Establishes the exact largest absolute-monotonicity radius **$r \approx 16.91836$** (root of an explicit cubic) at pole ratio $r/b = 19/20$, along with an explicit rational realizing family.
- **Why It Matters:** Absolute monotonicity governs positivity-preserving ODE/PDE time integrators; this degree-8 construction invites direct comparison against recent balanced-rational lower bounds ($R = 15$ at $s=8$) and motivates optimizing over the ratio $\alpha = r/b$.
- **Verify:** `python dumb_verifier.py` (inside `tier-s/04-order-three-positivity/`)

### 5. When Six Layers Hide Their Positions: Universal Trace Coincidences in Binary Periodic Media
- **Directory:** [`tier-s/05-periodic-media-trace-twins/`](../tier-s/05-periodic-media-trace-twins/) · [PDF](../tier-s/05-periodic-media-trace-twins/paper.pdf) · [TeX](../tier-s/05-periodic-media-trace-twins/paper.tex)
- **The Problem:** In a periodic binary multilayer stack (such as a 1D photonic crystal or acoustic metamaterial), when does the universal transfer-matrix trace uniquely identify the layer ordering up to cyclic shift and reversal?
- **Main Result:** Proves a sharp phase transition: whenever one material appears at most **5 times**, the trace uniquely identifies the stack up to dihedral symmetry. At **6 copies**, indistinguishable non-symmetric "twin" pairs appear for the first time; the paper completely classifies them and proves their exact count is $\lfloor t^2/4 \rfloor$ when $m = 3t$ and $0$ otherwise.
- **Why It Matters:** Gives a complete uniqueness-to-nonuniqueness classification for inverse spectral/dispersion problems in binary periodic media.
- **Verify:** `python dumb_verifier.py` (inside `tier-s/05-periodic-media-trace-twins/`)

### 6. Monochromatic Rectangles at Fixed Even Height and Simultaneous Convex Minimization
- **Directory:** [`tier-s/06-monochromatic-rectangles/`](../tier-s/06-monochromatic-rectangles/) · [PDF](../tier-s/06-monochromatic-rectangles/paper.pdf) · [TeX](../tier-s/06-monochromatic-rectangles/paper.tex)
- **The Problem:** How should a binary $h \times n$ grid be colored to minimize monochromatic rectangles—and more generally, any nondecreasing convex penalty on colored pair collisions?
- **Main Result:** Derives the exact minimum monochromatic rectangles in $8 \times n$ grids ($56\binom{q}{2} + hq + 4\mathbf{1}_{\{h=4,52\}}$ for $12n = 56q + h$, $n \ge 8$) and an eventual exact formula for every fixed even height, showing the extremal configuration **simultaneously minimizes every nondecreasing convex cost** of colored pair counts.
- **Why It Matters:** Universal optimality across all convex collision penalties connects extremal combinatorics to discrete balancing, discrepancy theory, and experimental design.
- **Verify:** `python dumb_verifier.py` (inside `tier-s/06-monochromatic-rectangles/`)

---

## Tier A — Specialist Highlights & Cross-Family Verified Papers

### 7. Extreme Payoff Ranks of Dyadic Martingales with a Pathwise Square Budget
- **Directory:** [`tier-a/07-martingale-extreme-ranks/`](../tier-a/07-martingale-extreme-ranks/) · [PDF](../tier-a/07-martingale-extreme-ranks/paper.pdf) · [TeX](../tier-a/07-martingale-extreme-ranks/paper.tex)
- **Summary:** Determines the exact limiting deficit of the $k$-th largest leaf of a fair binary martingale with pathwise sum of squared stakes $\le 1$ (exact asymptotic gap $\sim 16/k$), and certifies the minimal horizon ($10$) where the strict tail above $\sqrt{2}$ exceeds $1/4$.
- **Verify:** `python dumb_verifier.py` (inside `tier-a/07-martingale-extreme-ranks/`)

### 8. How Much Load Survives Closing a Kuramoto Path? Sharp Radii for Multiple Windings
- **Directory:** [`tier-a/08-kuramoto-path-closure/`](../tier-a/08-kuramoto-path-closure/) · [PDF](../tier-a/08-kuramoto-path-closure/paper.pdf) · [TeX](../tier-a/08-kuramoto-path-closure/paper.tex)
- **Summary:** For paths of $m \ge 6p$ unit-strength edges, finds the exact load radius below which every closure by an edge of strength $b \ge 1$ keeps at least $p$ strictly cohesive synchronized equilibria, and characterizes all extremal flow profiles. For one equilibrium ($p = 1$), the sharp limit over all path lengths and all closing strengths $b \ge 1$ is **$r \approx 0.672873$**. Independently cross-family verified via direct nodal $\sin$-flow solves ($\le 3.6 \times 10^{-11}$ residual).
- **Verify:** `python dumb_verifier.py` (inside `tier-a/08-kuramoto-path-closure/`)

### 9. Selection of a Period-Three Orbit by Scalar Heavy-Ball Dynamics
- **Directory:** [`tier-a/09-heavy-ball-period-three/`](../tier-a/09-heavy-ball-period-three/) · [PDF](../tier-a/09-heavy-ball-period-three/paper.pdf) · [TeX](../tier-a/09-heavy-ball-period-three/paper.tex)
- **Summary:** Proves that for a strongly convex $L$-smooth scalar objective, heavy-ball optimization admits a continuum of disjoint period-3 orbits selected from ordinary zero-momentum initial states (with transverse return factor $64/729$), plus a minimum joint span of $12$ for the discrete interpolation variant.
- **Verify:** `python verify_theorem.py` (inside `tier-a/09-heavy-ball-period-three/`)

### 10. When Do Variable Gradient Steps Help If Only a Bare Majority Survive?
- **Directory:** [`tier-a/10-erased-gradient-steps/`](../tier-a/10-erased-gradient-steps/) · [PDF](../tier-a/10-erased-gradient-steps/paper.pdf) · [TeX](../tier-a/10-erased-gradient-steps/paper.tex)
- **Summary:** For a quadratic with spectrum in $[1, K]$ and $2k$ pre-chosen gradient steps where an adversary erases $k-1$ steps, completely classifies when variable steps beat the best constant step: always for $2k = 4$; if and only if $1 < K < K_* \approx 1.233703757$ for $2k = 6$; and **never** for $2k \ge 8$ (constant step is uniquely minimax). Independently cross-family verified.
- **Verify:** `python dumb_verifier.py` (inside `tier-a/10-erased-gradient-steps/`)

### 11. When Revealing the Input Is Suboptimal Under Approximate Local Privacy
- **Directory:** [`tier-a/11-approximate-local-dp/`](../tier-a/11-approximate-local-dp/) · [PDF](../tier-a/11-approximate-local-dp/paper.pdf) · [TeX](../tier-a/11-approximate-local-dp/paper.tex)
- **Summary:** Under $(\varepsilon, \delta)$-local differential privacy with partitioned metric loss (cost $1$ across parts, $1+w$ within equal parts of size $m$), proves that, for $0 < \delta < 1$, spending $\delta$ on direct input disclosure plus an optimal pure mechanism is strictly suboptimal **if and only if** $1 < e^\varepsilon < w(m-1)$, and derives the exact minimax channel and dual certificate. Independently cross-family verified against unrestricted HiGHS LP ($\le 1.44 \times 10^{-15}$ discrepancy).
- **Verify:** `python dumb_verifier.py` (inside `tier-a/11-approximate-local-dp/`)

### 12. Dimension-Four Transition Intervals in a Two-Range Cycle XOR Bell Game
- **Directory:** [`tier-a/12-cycle-xor-bell-game/`](../tier-a/12-cycle-xor-bell-game/) · [PDF](../tier-a/12-cycle-xor-bell-game/paper.pdf) · [TeX](../tier-a/12-cycle-xor-bell-game/paper.tex)
- **Summary:** Studies a binary nonlocal XOR game on the square of a $4m$-cycle where one player receives an edge and the other receives an endpoint. While the classical optimum changes type once as the relative edge weight varies, the minimum complex local Hilbert-space dimension for the quantum optimum rises from $2$ to $4$ and back on **exactly $m-1$ disjoint open intervals**. Independently cross-family verified against Tsirelson SDP ($\le 8.2 \times 10^{-10}$ error) and direct qubit optimization.
- **Verify:** `python dumb_verifier.py` (inside `tier-a/12-cycle-xor-bell-game/`)

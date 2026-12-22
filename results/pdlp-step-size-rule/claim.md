**Question.** The authors of PDLP, a widely used LP solver, write: "We do not have a proof of convergence for the adaptive step size rule" (arXiv 2106.04756, §3.6; repeated in 2501.07018). 2610.01546 (2026) knows of none.

**Result (partial answer).**
1. The rule is taken as the solvers implement it (OR-Tools, FirstOrderLp.jl, cuPDLP.jl): its counter starts at 1 and counts rejected trials too, unlike the pseudocode in the papers. Take bilinear convex-concave saddle problems, including LPs, with fixed primal weight and PDLP's default exponents (0.3, 0.6). After K accepted steps, the uniform average has primal-dual gap at most S·R²·(2/K + 1.25·K^-0.6). Here R is the largest weighted distance from the iterates to the comparison point, and S = max(1/first step, 5.33‖A‖₂). So the averages converge whenever the iterates stay bounded, e.g. when all primal and dual variables have finite bounds. The bound also holds between restarts.
2. Boundedness is a real restriction. On an explicit 3×3 integer LP, the rule without restarts takes iterates from size 1 past 10^30 by trial 2262, certified in interval arithmetic. This is finite-time growth, not proof of divergence.

**Solver check.** On that LP, OR-Tools 9.15 with scaling and restarts off exceeded 10^6 from 38 of 40 held-out starts; its constant-step rule did so from none. Default scaling removed the problem in all 20 starts tried.

**Closest work.** Goldstein et al. (1305.0546, Theorems 1–2) require summable relative step decreases and a strict acceptance margin. PDLP's rule guarantees neither. The proof telescopes in 1/step.

**What changes.** Implementers get a guarantee for the existing rule if iterates stay bounded, and a test case showing why that matters. General LPs with unbounded duals remain open.

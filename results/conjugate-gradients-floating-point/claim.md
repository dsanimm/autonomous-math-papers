**Question.** Problem 2.15 of the 2025 Simons workshop list (arXiv:2602.05394v3) asks for conditions on A ensuring that the updated residuals r_k of conjugate gradients (CG) or steepest descent drop below machine precision in floating point, or for examples where they do not. This settles part of the CG case.

**Result.** Let A be symmetric positive definite with condition number κ. Let ω ≥ u bound the relative rounding error of products Ap (against ‖A‖‖p‖) and inner products (against ‖x‖‖y‖). Run Hestenes–Stiefel CG (step ‖r_k‖²/p_kᵀAp_k, update ‖r_{k+1}‖²/‖r_k‖², stop at a zero residual) without overflow or underflow. If 15000·ω·κ·J ≤ 1 for an integer J ≥ 1, every computed p_kᵀAp_k is positive until some updated residual r_k, k ≤ 8.1κJ, satisfies ‖r_k‖₂ ≤ 2^(−J)·√κ·‖r₀‖₂. No orthogonality is assumed.

**Limits.** The constant is pessimistic. For binary64, n = 10⁶, five nonzeros per row and target 2⁻⁵³‖r₀‖₂, it covers κ ≤ 1.0·10⁴ with recursive summation and 4.2·10⁸ with pairwise summation. It concerns r_k, not the true residual.

**Obstruction.** Explicit binary64 matrices with n = 16 to 256 and κu = 0.46 down to 0.027 give a negative computed p₀ᵀAp₀ at step one with left-to-right summation and no fused operations (exact check), so positivity fails.

**Closest work.** Bollen (Eindhoven report, 1979, Chapter 4) proves a priori convergence of the updated residual for a variant of CG with other, algebraically equivalent coefficient formulas, under a condition of the form c·u·κ² < 1; his 1980 thesis could not be opened. Here the condition is linear in κ and concerns the usual formulas. Sinha (arXiv:2609.08066) settles steepest descent similarly and gives a 2×2 CG breakdown with κu < 81/8, so for fixed J a condition with a lower power of κ is impossible. Bake–Carson–Ma (arXiv:2510.11379v5, Lemma 7) bound r_k under a condition on an unknown iteration index and state that no a priori bound on it is given.

**Consequence.** Attainable-accuracy analyses that assume r_k becomes negligible can replace that assumption by this condition for this form of CG; the gap between r_k and the true residual still needs its own bound.

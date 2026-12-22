**Claim.** Let f(z) = 1/((z+t₁)…(z+t_q)), with A Hermitian, every A+tᵢI positive definite and τ = min tᵢ. In exact arithmetic, for every b and every step m ≥ 1, the Lanczos approximation to f(A)b has error at most

- √q times the best error over the Krylov space K_m, in the (A+τI)-norm, whatever the condition number;
- √(q·κ(A+τI)) times the best error over K_m, in the 2-norm.

This covers A^{-q}b and q implicit Euler steps; q=1 recovers conjugate-gradient optimality. For positive definite A, the 2-norm factor √(qκ(A)) also holds for products of q Stieltjes functions, including A^{-α}b with q=⌈α⌉.

For f=z^{-q} and each fixed m, as κ→∞ the worst (A+τI)-norm factor has lower limit at least ½√(q+1), and the worst 2-norm factor divided by √κ has lower limit at least ½√q. So both orders are sharp.

**Closest work.** Amsel et al. (arXiv:2303.03358, Theorem 4) prove the 2-norm factor q·κ(A+t₁I)…κ(A+t_qI), for m ≥ q, against the smaller space K_{m−q+1}. They observe growth like √(qκ) and leave tightening open. Their theorem also allows numerators and poles right of the spectrum; this one does not. Chen and Persson (arXiv:2608.07160) treat f with f or f/z Stieltjes, with the sharper 2-norm factor (√κ+1/√κ)/2; this excludes z^{-q} for q≥2. The m+1-eigenvalue formula used here extends theirs.

**Evidence.** Full proof. No violation in several thousand exact-rational instances (a 25-second run; the count depends on the machine), 914 high-precision random instances, or three SuiteSparse spectra (largest (A+τI)-norm factor there 1.35).

**Limits.** Numerators matter: for z/(z+1)² no finite factor over K_m exists. Exact arithmetic matters: in double precision without reorthogonalization, a hard 30-eigenvalue example exceeded the best error 7·10⁶-fold for q=2 (3·10⁵ for conjugate gradients, q=1); full reorthogonalization restored 1.06.

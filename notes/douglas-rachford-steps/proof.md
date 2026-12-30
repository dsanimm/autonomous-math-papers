# Why the order matters

Use the [step definition and hypotheses](claim.md). Set $\alpha=1/(2\theta)$, $D_h=I-\theta h B$ and $C_X(h)=(I+\theta hX)(I-\theta hX)^{-1}$. Multiplying out gives

$$
T_h=D_hR(h)D_h^{-1}=(1-\alpha)I+\alpha C_A(h)C_B(h).
$$

Indeed, multiplying $C_A C_B-I$ on the left by $I-\theta hA$ and on the right by $D_h$ gives $2\theta h(A+B)$. The similarity depends on the step. In the coordinates of $D_r$, the two-step product is $T_r S T_1 S^{-1}$ with $S=D_rD_1^{-1}$.

## Two steps

Replace $A,B$ by $LA,LB$. By the spectral theorem, $C_X$ tends to $I-2P_X$ with $P_X$ the orthogonal projection onto the range of the original matrix. Also $S\to I+(r-1)P_B$. The similar product therefore converges and its spectral radius converges by continuity. Both $T_h$ tend to the same $T$. If both ranges are full, $T=I$ and $S$ tends to $rI$.

Decompose the two projections into common eigenlines and principal-angle planes. To see the plane construction, diagonalize $P_B P_A P_B$ on the range of $P_B$. For a unit eigenvector $u$ with eigenvalue $0<\lambda<1$, pair it with $(P_Au-\lambda u)/\sqrt{\lambda(1-\lambda)}$. These pairs are orthonormal, span invariant planes, and the remaining projections commute. The common eigenlines contribute only moduli at most one.

On a plane with angle $\phi$, the limiting $S$ is $\operatorname{diag}(r,1)$ and $T$ acts by complex multiplication by $d+if=1-\alpha+\alpha e^{\pm 2i\phi}$. Put $v=d^2+f^2\le1$. Direct multiplication gives

$$
\operatorname{tr}(TST S^{-1})=2d^2-(r+r^{-1})f^2,\qquad
\det(TST S^{-1})=v^2.
$$

The monic characteristic polynomial has value $(1-v)^2+(2+r+r^{-1})f^2$ at $+1$ and $(1+v)^2-(2+r+r^{-1})f^2$ at $-1$. Both must be nonnegative. Together with determinant at most one this suffices. A conjugate pair has squared modulus equal to the determinant. For real roots, one root beyond either endpoint would force the other at least as far as that endpoint on the same side, contradicting the product bound.

With $x=\sin^2\phi$ and $a=\alpha(1-\alpha)$ the remaining test requires $2+r+r^{-1}$ to be at most

$$
\frac{(1+v)^2}{f^2}=\frac{(1-2ax)^2}{\alpha^2x(1-x)}.
$$

Subtracting $4(1-2a)/\alpha^2$ leaves the square $(1-2(1-a)x)^2$ divided by $\alpha^2 x(1-x)$. The minimum occurs at $x=1/[2(1-a)]$. Substitution gives exactly the criterion in the statement. Above it, negative rank-one projections onto two lines at that angle give a violating plane. At equality the argument does not establish power boundedness.

## A longer cycle with any adjacent ratio cap

Take $B=-Le_1e_1^\top$ and $A=-Lww^\top$ with $w=(\cos\phi,\sin\phi)^\top$. Transform every step by the same $D_1$. In the common limit a step becomes $S_h^{-1}T S_h$ with $S_h=\operatorname{diag}(h,1)$. The angle of $T$ has magnitude $2\alpha\phi+O(\phi^3)$ and its log modulus is $-2\alpha(1-\alpha)\phi^2+O(\phi^4)$ by the formula above. For $k$ nearest $\pi/(4\alpha\phi)$, the total damping exponent tends to zero and $T^k$ tends to a quarter turn $J$ as $\phi\downarrow0$.

Fix $m=\lceil\log r/\log q\rceil$. Use $k$ copies of 1, then $r^{j/m}$ for $1\le j<m$ in increasing order, $k$ copies of $r$, then the intermediate steps in reverse. Each successive ratio is 1 or $r^{\pm1/m}$, including the transition back to 1. There are only $2(m-1)$ intermediate factors, independent of $\phi$. Each tends to the identity. In the fixed coordinates the period product tends to

$$
S_r^{-1}J S_r J=\operatorname{diag}(-1/r,-r).
$$

Since $r>1$, choose a small positive angle in the limiting model with spectral radius greater than one. **Freeze that angle and its finite schedule.** Take $L$ sufficiently large and finite, then subtract a sufficiently small positive multiple of the identity from each matrix. Continuity preserves strict growth and gives strict negative definiteness. The two limiting eigenvalues are real and distinct, so the choices can also preserve a real eigenvalue below $-1$. Its eigenvector supplies the growing solution.

This order of choices gives existence. It provides no explicit finite-angle cutoff, general finite-stiffness alternating bound, or infinite-dimensional conclusion.

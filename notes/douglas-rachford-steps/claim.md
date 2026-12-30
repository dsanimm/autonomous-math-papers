# Variable steps in Douglas–Rachford ADI

Let $A,B$ be fixed finite real symmetric negative semidefinite matrices of the same size. For $u'=(A+B)u$, take $\theta\ge 1/2$, $h>0$, and

$$
R(h)=I+h(I-\theta h B)^{-1}(I-\theta h A)^{-1}(A+B).
$$

Write $R_L$ for the scheme with both matrices multiplied by the same positive $L$. Products act on column vectors, latest step on the left.

**Alternation in the common stiff limit.** For $r\ge 1$, the condition

$$
\lim_{L\to\infty}\rho(R_L(r)R_L(1))\le 1
\quad\text{for every such fixed pair}
$$

holds exactly when $r+r^{-1}\le 2+16(\theta-1/2)^2$. Here $\rho$ is spectral radius. Scaling absorbs the smaller step into the matrices. This concerns the limiting spectral radius only. For two strictly negative definite fixed matrices the limit is always one.

**Longer periods at finite stiffness.** For every fixed $\theta\ge 1/2$, $r>1$ and $q>1$, some two real symmetric strictly negative definite $2\times 2$ matrices and a periodic schedule with minimum 1 and maximum $r$ give a period product with spectral radius greater than one. Each successive ratio, including the wrap, lies in $[1/q,q]$. Some initial data grow exponentially over repeated periods.

## An exact example

Take $\theta=1$ and

$$
A=-\begin{pmatrix}10001&0\\0&1\end{pmatrix},\qquad
B=-\begin{pmatrix}5001&5000\\5000&5001\end{pmatrix}.
$$

Set $X=R(1/100)$ and $Y=R(1/20)$. The [rational check](verify.py) yields

| Quantity | Exact bound |
|---|---:|
| $\det(I+YX)$ | $>0.59$ |
| $\det(I-YX)$ | $>1.84$ |
| $\det(YX)$ | between 0 and 0.22 |
| $\det(I+Y^2X^2)$ | $<-0.08$ |

Thus both roots for $YX$ lie strictly inside the unit disk. The characteristic polynomial of $Y^2X^2$ is negative at $-1$ and positive far to the left. One eigenvalue is below $-1$. This finite example compares two orderings. The [proof](proof.md) handles arbitrary ratio caps separately.

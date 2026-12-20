# Selection of a period-three orbit by scalar heavy-ball dynamics

## Abstract

For one strongly convex scalar objective with Lipschitz derivative, the heavy-ball method has an interval of disjoint period-three orbits. Along the interior, the three-step return preserves one affine coordinate and multiplies the transverse displacement by $64/729$. An explicit interval of initial positions with zero momentum selects a continuum of different limiting cycles. A separate integer interpolation problem has minimum joint span twelve.

## The question

Consider the heavy-ball update with step $1/9$ and momentum $4/9$,
$$
 T(u,v)=(v,(13v-4u-g(v))/9),\qquad g=f'.
$$
We take $f$ on the line, differentiable, $1$-strongly convex with $25$-Lipschitz derivative. Stability analysis via integral quadratic constraints [1], constructions of cycles in non-acceleration results [2] and univariate non-acceleration [3] provide context. We ask which cycle a trajectory selects when a single objective carries a continuum of them. A periodic counterexample to a convergence guarantee needs only one returning state. Even a collection of such counterexamples on different functions would leave open whether a whole interval of diagonal starts can converge to different cycles for one function. We make no claim to the first cycling example or to a new threshold for acceleration.

**Theorem 1.** There is such an $f$ with cyclic triples
$$
 (2t,4+t,12-2t),\qquad 0\le t\le 1.
$$
Each interior cycle has a neighborhood of states converging in phase to cycles in the family. At each interior cycle the transverse multiplier per return is $64/729$. No differentiability of the return at the endpoints is asserted. No individual cycle in this family attracts a neighborhood of itself. For $49/5<x<79/8$ the diagonal start $(x,x)$ selects the parameter
$$
 t(x)=\frac{3552-296x+369(158-16x)/9}{1330}.
$$

## Construction and proof

The two triples in the first minimal pair of Proposition 2 supply the six sites below. Interpolate $g$ linearly between successive knots
$$
 (0,-84),\ (2,-59),\ (4,-56),\ (5,-33),\ (10,92),\ (12,140)
$$
and use slope one on both tails, preserving continuity. The five inner slopes are $25/2,3/2,23,25,24$. Every secant slope is a weighted average in $[1,25]$. Hence $f(x)=\int_0^x g(y)\,dy$ has the required properties, since $g(x)-x$ is nondecreasing.

The forced gradients at a cyclic triple $X$ are $13X_i-4X_{i-1}-9X_{i+1}$ with indices modulo three. At $t=0,1$ they are exactly the indicated knot values. Each site travels in one affine piece, so the identities hold throughout by interpolation. The three site ranges are disjoint, and each coordinate is injective in $t$. This proves exact period and pairwise disjointness.

Write $s(t)=(12-2t,2t)$. Given $(u,v)$ define
$$
 w=(v/2-4u+84)/9,\qquad z=(-10w-4v+148)/9.
$$
On the open convex set $D$ where $0<v<2$, $4<w<5$ and $10<z<12$, the next two values are indeed $w,z$. The third is $(-11z-4w+148)/9$, as $g(z)=24z-148$. Thus the return $R=T^3$ is affine there and fixes $s(t)$ for $0<t<1$. Its linear part and spectral projection onto the tangent are
$$
 B=\frac1{729}\begin{pmatrix}360&-369\\-296&433\end{pmatrix},
 \qquad P=\frac{729B-64I}{665}.
$$
Each one-step determinant is $4/9$, and $B$ fixes $(-1,1)$. The other eigenvalue is consequently $\rho=64/729$. With $q=(u,v)$ the projection $s(0)+P(q-s(0))$ equals $s(\tau)$ for
$$
 \tau=(3552-296u+369v)/1330.
$$
Here the affine formula extends to $s(0)$ by continuity. Whenever $q\in D$ and $0<\tau<1$, both $q$ and $s(\tau)$ are in $D$. The identity $R(q)=s(\tau)+\rho(q-s(\tau))$ keeps the entire segment in $D$ under iteration, with $\tau$ unchanged. In particular
$$
 R^j(q)=s(\tau)+\rho^j(q-s(\tau)).
$$
These strict inequalities define an open neighborhood of the interior segment. Continuity gives the intermediate phases, and preimages under one or two steps give neighborhoods at the other phases. Other cycles accumulate at every member, endpoints included, proving the individual non-attraction assertion.

On the indicated diagonal interval the first step gives $q=(x,(158-16x)/9)$. At the left and right endpoints respectively, the affine quantities $(v,w,z,\tau)$ take values
$$
 (2/15,673/135,13178/1215,1751/3325),\qquad
 (0,89/18,887/81,629/1330).
$$
Interpolation proves all strict conditions in the open interval. The selection map has nonzero slope. In particular zero initial momentum suffices to see different limiting cycles for this same $f$. This completes the proof.

## An integer extremum

Integer sites fix a scale for comparing constructions. We ask how small a box can contain two distinct cycles of the same objective. The normalized ascending triple $(0,b,c)$ has adjacent gradient differences $22b-5c$ and $22c-17b$. The two secant bounds reduce to $5c/21\le b\le 3c/8$. Reflection of the sites about $c/2$ negates forced gradients and gives the other orientation after cyclic relabeling.

**Proposition 2.** Among two distinct exact period-three orbits on integer sites for a common objective in this class, the least span of their union is twelve. Cyclic shifts identify an orbit.

**Proof.** A repeated site in a nonconstant triple would give the two forced gradients at that site differing by five times the difference of the unequal sites. Translate the smallest site to zero, which preserves forced gradients since the coefficients sum to zero. Prescribed pairs $(x,h),(y,k)$ with $x\le y$ must obey
$$
 y-x\le k-h\le25(y-x).
$$
Testing all pairs suffices by the interpolation and tail construction above, including at coincident sites.

Here is a reproducible finite exclusion. For each $0\le a<b<c\le12$ test both $(a,b,c)$ and $(a,c,b)$ by the three within-triple inequalities. The counts for $a=0$ by span from two through twelve are
$$
 0,2,2,0,2,2,4,2,2,4,4.
$$
Keeping translations gives 110 triples. For each unordered pair of distinct retained triples whose union contains zero, test all nine cross inequalities. The complete survivors are
$$
 ((0,4,12),(2,5,10)),\qquad ((0,12,8),(2,10,7)).
$$
Both attain twelve. These loops cover every smaller span and the first pair occurs in Theorem 1. The companion integer and rational checker performs the loops, verifies the endpoint gradients and return matrix, and evaluates the two diagonal bounds. The invariant-segment argument supplies the infinite-time conclusion.

[@10.1137/15m1009597]
[@10.48550/arxiv.2307.11291]
[@10.48550/arxiv.2610.25104]

## References

[1] Lessard, Recht, Packard (2016). Analysis and Design of Optimization Algorithms via Integral Quadratic Constraints. [DOI](https://doi.org/10.1137/15m1009597)

[2] Goujaud, Taylor, Dieuleveut (2023). Provable non-accelerations of the heavy-ball method. [DOI](https://doi.org/10.48550/arxiv.2307.11291)

[3] Fotopoulos, Helcig, Deck, Alsbach (2026). Non-Acceleration of the Heavy-Ball Method in 1D. [DOI](https://doi.org/10.48550/arxiv.2610.25104)

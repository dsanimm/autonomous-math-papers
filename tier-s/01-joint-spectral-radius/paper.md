# Sharp periodic truncation bounds for triangular switching with rank-one resets

## Abstract

For a finite set of nonnegative matrices, how much can products of length at most $N$ underestimate the joint spectral radius? Suppose that, apart from at most $r$ rank-one matrices, the generators are upper triangular in common coordinates and a path in their combined support makes at most $h$ strict moves. We give the exact worst-case factor for every $N\ge r(h+1)$ as a function of the largest background diagonal divided by the measured periodic bound. A cycle of $r$ Jordan chains attains it. Below that horizon the factor is unbounded. We also determine the largest possible shortest maximizing period at a prescribed background-to-joint spectral radius ratio $\alpha<1$. It is $r\max\{h+1,\lceil h/(1-\alpha)\rceil\}$. The proof deletes a letter in the longest interval between resets, averaging over the positions where a nonnegative path can stay put.

## 1. The finite observation problem

A periodic test of a switched system examines the spectral radii of all products up to some horizon. Even when the finiteness property holds, it gives no immediate stopping rule for these tests. In our class, with three resets and two strict moves, testing through length 17 can miss a growth factor of $(19773/25)^{1/42}$. Yet the same test is exact if the largest background diagonal is at most three fifths of the observed bound.

Let $\mathcal A$ be a finite nonempty alphabet of nonnegative real $d\times d$ matrices. A word and its matrix product in written order share the symbol $W$. Its length is $|W|$, and the empty product is the identity. Write $\rho$ for spectral radius and use the maximum row sum norm. Set
$$
J=\limsup_{n\to\infty}\max_{|W|=n}\|W\|^{1/n},
\qquad P_N=\max_{1\le |W|\le N}\rho(W)^{1/|W|}.
$$
Repetition gives $P_N\le J$ since $\rho(W)^k\le\|W^k\|$. Fix positive integers $h,r$. The alphabet comes with a designation of at most $r$ letters as resets $R_i=u_i v_i^\top$ with nonzero nonnegative vectors. The remaining letters form a nonempty background $\mathcal B$, all upper triangular in the same coordinates. Draw $a\to b$ for $a<b$ if some background entry at $(a,b)$ is positive. Every directed path must have at most $h$ edges. In particular this condition concerns the union across letters. Let $D$ be the largest background diagonal entry, so $D\le P_N$. We allow arbitrary dimension and background cardinality.

**Context.** Qualitative periodic attainment follows already from Morris [1]. Indeed the subfamily of rank at least two is triangular and, if nonempty, its maximum diagonal gives its joint spectral radius by the polynomial estimate below. Exact formulas with at most one generator of rank greater than one occur in [1,2]. For a pair see also [3]. The maximum cycle mean approach for rank-one alphabets is associated with Ahmadi and Parrilo [4]. Our attaining examples have only one background matrix. The upper bound must also control intervals containing arbitrarily many different background letters, where a scalar formula in powers of a single matrix does not apply directly.

Quantitative periodic approximation is studied by Morris [5]. Breuillard [6] gives polynomial bounds in Bochi's inequalities, and Bui [7] studies effective nonnegative-matrix bounds involving entries and support components. Our question takes a worst case over alphabets at each horizon, even allowing the extremizer to vary with $N$. We seek a sharp factor from $h,r,N,D/P_N$ alone. We make no claim to priority for this formulation.

## 2. The sharp factor

Put $H=r(h+1)$. For every positive integer $L$ define $q_L$, and for $L>H$ define $a_L$, by
$$
q_L=\left\lfloor (L-1)/r\right\rfloor,\qquad
a_L(b)=b\,q_L/(q_L-h).
$$
These multipliers are nonincreasing in $L$. For $N\ge H$ write
$$
G_T(b)=\prod_{L=N+1}^{T} a_L(b),\qquad
F_N(b)=\max_{T\ge N}G_T(b)^{1/T},
$$
where the empty product is one and lengths are integers. For $0\le b\le1$ this maximum exists. Indeed for $b>0$ the log of the rooted product tends to $\log b$ by averaging, and for $b=0$ only the empty product is nonzero. Thus either the value at $N$ suffices or a larger maximum occurs at finite length.

**Theorem 1.** For every $N\ge H$ and $b\in[0,1]$, among the alphabets above with $P_N>0$ and $D/P_N=b$,
$$
\max J/P_N=F_N(b).
$$
Dimension $H$ suffices for equality. Thus $P_N=J$ is guaranteed precisely when $b\le 1-h/\lfloor N/r\rfloor$. If $P_N=0$ at such a horizon then $J=0$. For $1\le N<H$ the ratio with $P_N>0$ is unbounded, even with $D=P_N=1$.

**Evaluating the maximum.** If $T>N$, $x=G_T(b)^{1/T}>0$ and $a_T(b)\ge x\ge a_{T+1}(b)$, then $T$ maximizes. Every increment before or at $T$ is at least $x$ and every later one at most $x$, so $G_j(b)\le x^j$ for all $j\ge N$. Strict left inequality rules out earlier ties. At $T=N$ only the right inequality is needed. Equivalently, start at $N$ and stop when the next multiplier is at most the current rooted product. For positive multipliers, each strict increase places the new root strictly between the preceding root and the multiplier. The existence argument above ensures termination. These tests use integer powers when $b$ is rational.

## 3. Reduction and deletion

**Lemma 2 (cycles).** For each ordered pair of resets allow an edge $i\to j$ for every background word $W$, of length $1+|W|$ and weight $v_i^\top W u_j$. The value of a cycle is the product of its edge weights, raised to the reciprocal of its total length. Then $J$ equals the supremum of $D$ and the values of simple cycles, including loops.

**Proof.** A word with resets can be cyclically rotated to $R_{i_1} W_1\cdots R_{i_s}W_s$ with the $W_j$ background words. Cyclic rotation preserves spectral radius since $AB$ and $BA$ have the same nonzero eigenvalues. The product has rank at most one, so its spectral radius equals its nonnegative trace, the product of edge weights around the walk. Splitting any repeated vertex decomposes the walk into cycles with additive lengths and multiplicative weights. Hence its value is at most the largest simple cycle value, including when a weight vanishes. A word without resets has spectral radius at most $D^{|W|}$. Repetition proves the lower bound on $J$.

For the reverse bound let $z>0$ strictly exceed the stated supremum and divide every generator by $z$, scaling $u_i$ in each reset. All cycle weights now have product at most one. All scaled background products have bounded norm. Indeed, in a length $k$ product, each entry sums over nondecreasing paths, with at most $h$ changes. If $M$ bounds all scaled entries and $\delta=D/z<1$, the entry is at most
$$
\sum_{j=0}^{\min(h,k)}\binom{k}{j}d^j M^j\delta^{k-j},
$$
uniformly bounded in $k$, with $0^0=1$. Consequently all edge weights are bounded. In an open walk of reset indices, erasing closed segments can only increase or preserve the product of weights. At most $r-1$ edges remain. The full matrix product is that original scalar product times an outer product of the first scaled reset column and last reset row acted on by the initial and terminal background words, respectively. Both factors have bounded norm. Thus all scaled products are bounded, giving $J\le z$. Let $z$ decrease to the supremum. This also handles no resets and a zero supremum.

**Lemma 3 (one deletion).** For a background word $W$ of length $k>h$ and nonnegative vectors $v,u$, write $W_{\hat p}$ for deletion of letter $p$. Then
$$
(k-h)v^\top W u\le D\sum_{p=1}^k v^\top W_{\hat p}u.
$$

**Proof.** In the entry expansion count each positive path once per stationary step. There are at least $k-h$ such steps. At a fixed position $p$, deleting the stationary step loses a factor bounded by $D$. More precisely the original weight is at most $D$ times the shortened weight. For this fixed position the map on paths is injective because the repeated coordinate can be reinserted uniquely. Summation proves the claim.

**Upper bound in Theorem 1.** For a simple cycle of total length $L>N$ with $s\le r$ edges, the longest gap has length
$$
k\ge\lceil (L-s)/s\rceil=\lfloor (L-1)/s\rfloor\ge q_L>h.
$$
Apply Lemma 3 to this gap and choose the deletion of largest shortened weight. Multiplying by the remaining edges bounds the cycle product by $Dk/(k-h)$ times the new cycle product. This factor is at most $a_L(D)$. Iteration down to length $N$ gives the bound $P_N^N\prod_{j=N+1}^L a_j(D)$ because the shortened cycle is itself a word. For $P_N=0$ this proves the zero assertion by Lemma 2. Otherwise divide by $P_N^L$ and take roots. Shorter cycles and $D$ are already covered. Lemma 2 proves the upper bound. The first multiplier exceeds one exactly when $b>1-h/\lfloor N/r\rfloor$.

## 4. Simultaneous attainment

Use $r$ disjoint blocks indexed cyclically, each with coordinates $0,\ldots,h$. The sole background letter $A$ is block diagonal, with each block $bI+S$, where $S$ has ones on the first superdiagonal and zeros elsewhere. With standard basis vectors $e_{i,j}$ let
$$
R_i=c_i e_{i,h}e_{i+1,0}^\top,\qquad c_i>0,\qquad \prod_i c_i=C.
$$
Only successive resets in cyclic order give nonzero edges. A lap visiting each reset once with gaps $k_i$ has product $C\prod_i f(k_i)$, where
$$
f(k)=0\quad(k<h),\qquad f(k)=\binom{k}{h}b^{k-h}\quad(k\ge h).
$$
This is the endpoint entry of a power of a block. The factors $c_i$ enter once each. A positive closed walk makes whole laps.

For $L\ge H$ let $B_L$ be the maximum of $\prod_i f(k_i)$ with $\sum_i k_i=L-r$. For $b>0$ the ratio $f(k+1)/f(k)=b(k+1)/(k+1-h)$ strictly decreases for $k\ge h$. Moving one step from a gap at least two longer than another to the shorter gap strictly improves any positive unbalanced allocation. Thus the maximum uses gaps differing by at most one. Increasing a shortest gap in this allocation gives
$$
B_H=1,\qquad B_L/B_{L-1}=a_L(b)\quad(L>H),
$$
since the new gap has size $\lfloor (L-1)/r\rfloor$. For $b=0$ only $B_H$ is positive.

Choose $C=1/\max_{H\le j\le N} B_j$, putting the entire scale in one reset. Every lap of length at most $N$ has weight at most one and some such lap has weight one. Products of several laps cannot improve the short bound, and $D=b\le1$, so $P_N=1$. If $a_{N+1}(b)>1$, all the preceding ratios exceed one and $C=1/B_N$. Every $T\ge N$ now has a lap of weight $G_T(b)$. If $a_{N+1}(b)\le1$ the upper bound is one and is attained already. Finally for $N<H$ use $b=1$ with arbitrary $C$. No positive lap is yet visible, $P_N=1$, and $J\ge C^{1/H}$. This completes Theorem 1.

## 5. The longest wait for a maximizing word

**Theorem 4.** If $J>0$ and $\alpha=D/J<1$, the largest possible length of a shortest word attaining $J$ at this prescribed $\alpha$ is
$$
K=r\max\left\{h+1,\left\lceil\frac{h}{1-\alpha}\right\rceil\right\}.
$$

The term $h+1$ in the maximum matters at $\alpha=0$. Already for $h=r=1$ the matrix units $E_{12}$ and $E_{21}$ as background and reset are nilpotent separately, but their product is $E_{11}$.

**Proof.** Scale to $J=1$. For $L>K$ we have $q_L\ge h/(1-\alpha)$ and $K\ge H$. Hence $a_L(\alpha)\le1$. The deletion bound at horizon $K$ bounds every longer simple cycle product by $P_K^K$. To exclude a supremum approached only at infinity, observe that the full bound $P_K^K\prod_{j=K+1}^L a_j(\alpha)$ has rooted limit at most $\alpha<1$. If $P_K<1$, each finite remaining length has finitely many words and all its cycle values are strictly below one. Lemma 2 gives a contradiction.

For sharpness take the blocks of Section 4 with $b=\alpha$ and $C=1/B_K$. When $0<\alpha<1$, the successive ratios are strictly above one through length $K$ whenever defined there, since $q_K=\lceil h/(1-\alpha)\rceil-1$. They are at most one thereafter. Thus the first maximizing lap has length $K$ and $J=1$. At $\alpha=0$ only the minimal lap length $H=K$ is positive among single laps. The background alone cannot attain one in either case.

## 6. A finite separation and its certificate

Take $(h,r,N)=(2,3,17)$ and $b=1$. The best short gaps are $(4,5,5)$ with $B_{17}=6\cdot10^2=600$. At length 42 the gaps are $(13,13,13)$, giving
$$
G_{42}(1)=78^3/600=19773/25,\qquad
(7/6)^{42}<19773/25<(13/11)^{42}.
$$
The two bounding bases are $a_{43}(1)$ and $a_{42}(1)$. Thus 42 is the unique maximizing length in the envelope. The constructed alphabet first attains $J$ there, since each shorter positive walk decomposes into laps of strictly smaller value. With the same height and horizon but only one allowed reset the worst factor is $(473/60)^{1/45}$, strictly smaller since $(473/60)^{42}<(19773/25)^{45}$. At three resets, $b=3/5$ guarantees equality, while $b=2/3$ gives the sharp factor $(10/9)^{1/18}$.

The finite certificate covers $h=2,N=17$, reset counts $1,2,3$ and five diagonal ratios $0,3/5,2/3,4/5,1$. It stores the scale, short attaining gaps, optimizing envelope index, powered value and adjacent multipliers. Index 17 denotes the empty product when the factor is one. An independent checker iterates the three coordinates of a Jordan chain and maximizes products over allocations by convolution. It checks the gaps and the two supporting inequalities above, which bound the infinite tail by monotonicity. The general proof is analytic. Replay checks the specific instances and does not compute $P_N$ for an arbitrary input alphabet.

## References

[1] I. D. Morris. Rank one matrices do not contribute to the failure of the finiteness property (2011). DOI 10.48550/arXiv.1109.4648

[2] J. Liu and M. Xiao. Rank-one Characterization of Joint Spectral Radius of Finite Matrix Family (2011). DOI 10.48550/arXiv.1109.1356

[3] X. Dai. The finite-step realizability of the joint spectral radius of a pair of $d\times d$ matrices one of which being rank-one (2011). DOI 10.48550/arXiv.1106.0870

[4] A. A. Ahmadi and P. A. Parrilo. Joint spectral radius of rank one matrices and the maximum cycle mean problem (2012). DOI 10.1109/CDC.2012.6425992

[5] I. D. Morris. A rapidly-converging lower bound for the joint spectral radius via multiplicative ergodic theory (2009). DOI 10.48550/arXiv.0906.0260

[6] E. Breuillard. On the joint spectral radius (2021). DOI 10.48550/arXiv.2103.09089

[7] V. Bui. On the joint spectral radius of nonnegative matrices (2021). DOI 10.48550/arXiv.2104.13073

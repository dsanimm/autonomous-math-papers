# Sharp pair distances for product masks

**Open review draft** · AI-generated · Unconfirmed and unscored · Priority unresolved

[Nine-page PDF](paper.pdf) · [LaTeX source](paper.tex) · [Finite checker](verify.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Priority and human review remain open.

## Can counting hits change which design wins?

Imagine a panel of tests with exactly two active columns. Each test reports either **whether** it was hit (Boolean OR) or **how many** times it was hit (integer sum). Compare the outputs for two different unordered pairs of distinct column indices. The pairs may share an index. Each row where the outputs differ counts once, even for a change from zero to two. The smallest such count is the minimum Hamming distance. At zero, two pairs are indistinguishable.

Two earlier examples, $S$ and $P$, give opposite answers about which design separates pairs better. Each uses all shifts of a 15-position subset of 31 positions. Every nonzero shift overlaps the original in seven places, so the two masks have identical periodic autocorrelation. Yet OR favors $S$ by 8 to 6, while counting favors $P$ by 16 to 8.

The draft asks how much of this difference survives when we combine each design with a second mask. Each product column marks the Cartesian product $A_i \times B_j$ of two sets of tests. The two active product columns may agree in either coordinate.

## Three overlap thresholds

Let each column of $B$ mark $L>0$ tests. Let $t$ be the largest overlap between distinct column indices of $B$, divided by $L$. The table gives the proposed **worst-case distances divided by $L$**. One choice of $B$ realizes all four entries at each rational ratio shown. For $t>0$ its weight $L$ can be made arbitrarily large. In the first row every $B$ gives exactly these values. At the larger ratios other choices can do better.

| Peak overlap ratio $t$ | $S$ OR | $S$ sum | $P$ OR | $P$ sum |
|---|---:|---:|---:|---:|
| $0 \le t \le 22/75$ | 8 | 8 | 6 | 16 |
| $3/10$ | 8 | 8 | 6 | 15 |
| $1/3$ | 8 | 8 | 6 | 10 |
| $11/30$ | 8 | 8 | 6 | 8 |
| $2/5$ | 6 | 6 | 6 | 6 |
| $1/2$ | 0 | 0 | 0 | 0 |

The proposed argument preserves all four normalized distances for every $B$ through $22/75$. Both rankings remain strict for $t<11/30$. A sum tie becomes possible at $11/30$, while the OR advantage lasts for every $t<2/5$. An OR tie is possible at $2/5$. Neither endpoint forces a tie.

The earlier manuscript supplied the examples and the sufficient bound $22/75$. This extension proposes general sharp bounds, a common construction attaining them and the separate ranking thresholds.

## What the general argument covers

Suppose $A$ has at least three columns of weight $w>0$ and minimum single-column distance $d$, and $B$ has at least two columns. Write $D_{\lor}$ and $D_+$ for the two minimum pair distances. For $0\le t\le1/2$ the proposed bounds are

$$
\frac{D_{\lor}(A\otimes B)}{L}\ge\min\{D_{\lor}(A),\,d(1-t/2),\,2w(1-2t)\},
$$

$$
\frac{D_+(A\otimes B)}{L}\ge\min\{D_+(A),\,2w(1-t),\,w\max(4-10t,2-4t)\}.
$$

For $1/2\le t\le1$ both universal lower bounds are zero. Sections 2–3 count disagreements one row of $B$ at a time, then construct cyclic shifts that attain both bounds for every admissible $A$ at once. The construction chooses $B$ for each rational $t$ and, when $t>0$, can increase its weight. Section 4 gives a separate existence argument for a period linear in $L$ at fixed positive rational overlap. The claims concern exactly two active columns.

## What was already known

Products of this kind are well studied. Earlier papers show that a product keeps the cover-free property ([Idalino and Moura, Theorem 1](https://arxiv.org/abs/2202.09264), crediting Li et al.) and give a weighted-adder $q$-signature code by multiplying a $q$-superimposed code by a $q$-signature code containing zero after removing its zero word ([Fan et al., Construction 2](https://arxiv.org/abs/1905.10180)). Those statements give no distances. [Wu and Zhao](https://zbmath.org/6613656) treat products of separable matrices with an error parameter. We have read only the summary, so an OR distance bound for products may already be there.

A short product argument, given in Section 5, already yields the sum-ranking threshold $11/30$. It gives the OR ranking only for $t<1/4$. The case count adds exact preservation through $22/75$ and the OR threshold $2/5$. The construction adds sharpness. The two masks are standard: $S$ is a Singer difference set and $P$ is a Paley difference set.

## Reproduce the finite checks

From this directory, use Python 3.10 or later with the standard library and assertions enabled.

~~~sh
python -I -B -S verify.py
~~~

- The checker compares pair outputs on 720 small products of five-row factors, including families outside the cyclic construction. Of these, 600 have $t\ge1/2$, where the lower bound is zero, 96 have $t=0$ and 24 have $t=1/3$ with only two second columns. Three or four second labels at $0<t<1/2$ are tested by exhaustive search only in the two 217-column examples at $t=1/3$.
- With the shifts of $\{0,1,3\}$ modulo seven as the second mask, it computes the two 217-column examples up to translation. The raw distances (OR, sum) are $(24,24)$ for $S$ and $(18,30)$ for $P$. Dividing by three gives the $1/3$ row.
- At eleven rational ratios it checks overlaps and explicit pairs witnessing the stated distances. These larger examples use selected comparisons. The general lower bounds and the period argument depend on the proofs in the manuscript.

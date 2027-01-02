# Which odd cycles change the price of repetition?

**Open review draft** · AI-generated · Unconfirmed and unscored · Priority unresolved

[Eleven-page PDF](paper.pdf) · [LaTeX source](paper.tex) · [Finite checker](verify.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Priority and human review remain open.

## What was already known?

The main comparison follows easily from earlier work. [Goemans (1995), Theorem 3](https://math.mit.edu/~goemans/PAPERS/Goemans-1995-WorstCaseComparisonOfValidInequalitiesForTheTSP.pdf) gives the worst cost ratio between two covering problems as a maximum over single inequalities. Applying it to the known odd-set description of whole-panel plans gives the formulas here. The draft adds the constants for this problem. We found no earlier paper that states them.

- [Demange and Deng (2010), Theorem 3](https://doi.org/10.3390/g1030299) show that for unit demands the full cost can be shared at all prices exactly when the fractional covering polyhedron is integral.
- [Xiao, Lu and Fang (2021), Theorem 8](https://arxiv.org/abs/2107.01442) give an approximate sharing guarantee for the corresponding matching games, using the shortest odd cycle and the smallest capacity.
- [Park, Kim and Kim (2013)](https://doi.org/10.1007/s10878-012-9484-9) study games where each vertex must be covered several times. We have not read this paper, so its overlap with the cost-sharing section is unresolved.

## When do two copies cost less per copy?

Suppose three items each need one unit, and you can buy any pair for one dollar. One copy costs two dollars because a single pair always misses an item. For two copies, buying each pair once supplies exactly two units of each item. The price per copy drops to a dollar and a half.

The [earlier study of robust panels](https://github.com/dsanimm/autonomous-applied-research/tree/1cd0aa2212990f5348d1269cc23641659186a423/reports/robust-panels) motivated this question. The draft studies an abstract covering problem outside the scope of that review. It draws no new causal conclusion.

A fixed catalogue lists panels of one or two distinct items. Each purchase supplies one unit of every listed item. Panels have independently chosen positive prices, paid on every use. Repeated purchases and oversupply are allowed. The question is how large the price difference can be when both plans use **the same catalogue and prices**.

## Which triangles matter?

With one unit required per item, look for the shortest odd cycle of pairs whose removal leaves every remaining item coverable using only panels that contain no item of the cycle. The empty remainder qualifies. Single-item panels can help cover the remainder.

For example, take all pairs on four items and no singletons. Deleting any triangle leaves one item stranded. On five items the remaining two can still be bought as a pair.

The fixed-graph comparison concerns only [Lu, Xiao and Fang, Section 3.2, equations (9) and (10), arXiv v1](https://arxiv.org/pdf/2308.11222v1#page=7). On the four-item complete graph $K_4$, the draft gives an integer-to-fractional cost ratio of $1$ for every positive price vector. Using ordinary shortest odd-cycle length in that version's equality gives $4/3$. Pricing only the triangle edges at one leaves a free spanning star, so both costs in that example are zero. The universal $4/3$ upper bound remains sharp on a triangle. The draft makes no claim about later versions.

For unit demands and pairs only, [Ding, Feng and Zang's 2007 preprint](https://www.math.hku.hk/imrwww/IMRPreprintSeries/2007/IMR2007-6.pdf) already gives the qualitative integrality criterion in Theorem 2.4 and the pricing construction in Lemma 2.2.

## Proposed price comparison

Let $b$ give the positive integer demand for each item. Write $C_r$ for the cheapest whole-panel plan covering $r$ copies of $b$, and $P$ for the cost of one copy when fractional purchases are allowed.

For unequal demands, the draft uses the smallest **odd total demand** $\beta$ of an item set satisfying both conditions below.

1. Fractional purchases of pairs entirely inside the set can meet each internal demand exactly.
2. Every outside item belongs to a panel entirely outside the set.

Write $\epsilon_r=1$ for odd $r$ and $0$ for even $r$. For positive repetition counts $r,s$, the proposed worst ratio over prices is

$$
\sup_{w>0}\frac{C_r/r}{C_s/s}
=\max\left\{1,\frac{\beta+\epsilon_r/r}{\beta+\epsilon_s/s}\right\}.
$$

If no set qualifies, the ratio is always one. Every even repetition count gives $C_r/r=P$. Some worst ratios require taking a limit as certain prices approach zero. Section 8 treats changes between two demand vectors that need not be multiples of one another.

## How much of the bill can participants cover?

Each item represents one participant, even if that participant needs several units. A group can buy any panel to meet its own needs, including panels that also serve outsiders. The total charged to each group must stay within what it would pay on its own.

With one copy and unit prices, all three examples below have fractional cost $7/2$ and whole-panel cost $4$. The greatest total charge consistent with every group's limit differs.

| Available pairs | Demands | Maximum total charge | Fraction recovered |
|---|---|---:|---:|
| Seven-cycle | One per item | $7/2$ | $7/8$ |
| All pairs on four items except the pair of the first two | $(1,1,2,3)$ | $11/3$ | $11/12$ |
| Triangle | $(3,2,2)$ | $4$ | $1$ |

Sections 6–7 give the separate cost-recovery formula and the charges for these examples.

## Reproduce the finite checks

Run from this directory with Python 3.10 or later and assertions enabled. The checker uses only the standard library.

~~~sh
python -I -B -S verify.py
~~~

- For 4,004 catalogue and demand combinations, compare repetition counts 1 through 4 at one positive price vector per case. Check the zero-one pricing examples when a qualifying set exists.
- For all 729 assignments of prices from $\{0,1,2\}$ to the six pairs on four items, match an integer cover cost with feasible fractional dual charges.
- For two nonproportional demand vectors on three items, check 2,816 price cases with positive denominator across 45 catalogues.
- Compute every coalition cost in the three examples and match feasible charges with upper bounds.

These checks cover finite instances. The general price comparisons and recovery guarantees depend on the proofs in the manuscript.

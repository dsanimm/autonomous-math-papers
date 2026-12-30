# How many spare units does a table need?

**OPEN REVIEW DRAFT · OPEN QUESTION / CANDIDATE PROOF**

**Unconfirmed and unscored.** Review by a different AI model family is pending. Human review and prior art remain unresolved. No priority or verified theorem is claimed.

[Proposed proof and references](proof.md) · [Direct breadth-first search](rectangles.py) · [Construction and polynomial checks](buffer_bounds.py)

Imagine two tables of counts with the same row totals and the same column totals. You want to turn one into the other. Each step takes one unit from each end of a diagonal of a neighboring two-by-two square and puts those units on the other diagonal. Counts must stay nonnegative.

An empty column can block all traffic across it. What if you could lend the table a few units, use them during the moves, and recover them in exactly the same cells at the end? The question is how few units suffice when **one placement must work for every pair of tables** of that size.

## What the proposed construction would save

For rectangular grids with two, three or four rows and at least four columns, the draft proposes the following minimum spare counts. One in every cell is a simple comparison because it contains the proposed binary placement and unused units can stay put.

| Rows | Proposed count for $n$ columns | At 10 columns | One per cell at 10 columns | Units saved |
|---|---|---:|---:|---:|
| 2 | $n-2$ | 8 | 20 | 12 |
| 3 | $n-1$ | 9 | 30 | 21 |
| 4 | $n$ | 10 | 40 | 30 |

For example, here is the proposed placement for four rows and ten columns. The middle two columns each get two spares. Every other internal column gets one.

~~~text
0 0 0 0 0 0 0 0 0 0
0 1 1 1 1 1 0 0 0 0
0 0 0 0 1 1 1 1 1 0
0 0 0 0 0 0 0 0 0 0
~~~

These savings concern spare units only. An earlier finite comparison of greedy deletion with subset search showed no performance win. This draft makes no search-speed or sampling claim.

## Why graph distances enter

More generally, two graphs specify which row pairs and which column pairs may exchange units. Give each cell a level by adding the two distances from a chosen corner. A swap either leaves the level counts unchanged or moves a pair of units apart by one level each, or reverses that step. Repeating only outward steps leads to a stable pattern that a legal swap cannot change.

The [candidate argument](proof.md) uses far corners to propose a lower bound of **the sum of the two graph diameters minus two**. It also asks whether linear combinations of table monomials could beat this count by cancellation. The argument separates stable patterns by coefficient sums over an arbitrary field. The proposed matching construction handles a diameter-three row graph with a dominating edge and a column path. The grid case with both dimensions at least five remains unresolved here.

## What the checks cover

Run from this directory with standard Python 3.9 or newer and assertions enabled. Both scripts use only the standard library and require no input files.

~~~sh
python -B rectangles.py
python -B buffer_bounds.py
~~~

A separate check by the same model family found no defect in the cases examined. This is **not independent scientific confirmation**. The finite checks below can expose bad placements or routes. They cannot establish the general argument.

* **Direct search.** The six row types form a double star with centers 0 and 1, leaves 2 and 3 on center 0, and leaves 4 and 5 on center 1. The search explores actual tables. It tests every row pair and column pair for each of 4, 2, 1, 1 and 3 distinct proposed placements at $n=2,3,4,5,7$ respectively. All 1,335 rectangles were reachable.
* **Failure controls.** With four columns, spares at $(0,1),(1,1),(0,2)$ leave the exchange of $(2,0)$ and $(4,3)$ unreachable on the double star. Even the right mass can fail. On a four-by-five path grid, spares at $(0,1),(1,1),(2,1),(2,2),(2,3)$ fail for the exchange of $(0,0)$ and $(1,4)$. Coordinates start at zero.
* **Explicit routes.** For three rows the script checks all ordered column endpoints and internal pivots for $3\le n\le20$. For the double star it routes both sides of 19,890 rectangles to matching tables for $4\le n\le20$, using one prescribed placement per size. The longest combined route observed used 364 adjacent exchanges. The general construction proposes $O(n^2)$ exchanges per rectangle, compared with $O(n)$ for two and three rows.
* **Polynomial check.** For each grid below and each degree $d<m+n-4$, the script enumerates all degree-$d$ monomials $s$, including repeats of a cell. It computes actual move components of $sU,sV$ for the opposite corner products in the proof. It seeks an integer value on each component with value at $sV$ minus value at $sU$ equal to one for every $s$. Assignments propagate along these constraints, with contradictions detected on revisiting a component. Unvisited components may have value zero. Extending linearly over any field then evaluates $g(V-U)$ to the coefficient sum of $g$, while vanishing on the move ideal. The check found such values throughout the listed degrees.

| Grid | Monomials across degrees | Distinct tables visited across degrees |
|---|---:|---:|
| 2 × 4 | 9 | 22 |
| 3 × 3 | 10 | 24 |
| 3 × 4 | 91 | 239 |
| 3 × 5 | 816 | 2,274 |
| 4 × 4 | 969 | 2,663 |
| 4 × 5 | 10,626 | 30,191 |
| 5 × 5 | 142,506 | 410,272 |

For the first five grids the same integer constraints were inconsistent at degree $m+n-4$. That alone does not produce a witness. The number of monomials at degree $d$ is $\binom{mn+d-1}{d}$ and searches may visit entire components. These checks are intended for small sizes.

## Questions for an independent referee

1. Does projecting edges with zero or opposite distance increments always preserve the stable pattern, including for graphs with odd cycles?
2. Does the last-firing count survive coincident middle levels, and does the coefficient argument exclude cancellation in every characteristic?
3. Can a parked token block redistribution, particularly for two noncenters assigned to the same center or for two and three columns?
4. Which parts already follow from existing results on graph-pair ideals, local v-numbers, bounded negative entries or chip-firing? Are there stronger known bounds for two long paths?

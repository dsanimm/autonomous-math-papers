# How many spare units does a table need?

**OPEN REVIEW DRAFT · OPEN QUESTION / CANDIDATE PROOF**

**Unconfirmed and unscored.** A second AI model family has checked the main argument and found that it holds. Human review and prior art remain unresolved. No priority or verified theorem is claimed.

[Proposed proof and references](proof.md) · [Square and near-square walks](square_walks.py) · [Direct breadth-first search](rectangles.py) · [Construction and polynomial checks](buffer_bounds.py)

Imagine two tables of counts with the same row totals and the same column totals. You want to turn one into the other. Each step takes one unit from each end of a diagonal of a neighboring two-by-two square and puts those units on the other diagonal. Counts must stay nonnegative.

An empty column can block all traffic across it. What if you could lend the table a few units, use them during the moves, and recover them in exactly the same cells at the end? The question is how few units suffice when **one placement must work for every pair of tables** of that size.

## Which grids does the draft cover?

For a grid of $m$ rows and $n$ columns with both sides at least two, the proposed minimum is **$m+n-4$ spare units** in either of these cases.

* The shorter side has at most four cells, with no restriction on the longer side.
* The two side lengths differ by at most two. This includes every square.

In each case the draft gives a placement with at most one spare per cell. The proposed lower bound allows multiple spares in a cell. Sharpness remains open here when both sides are at least five and differ by at least three.

Part of this follows from earlier work. The lower bound is a short consequence of standard linkage theory in commutative algebra. The polynomial version of the two-row count was already known. The four-by-four count of four spares follows from a 1998 result of Diaconis, Eisenbud and Sturmfels together with that lower bound. We found no earlier source for the placements on the other grids. [Section 8 of the proof](proof.md) lists the sources.

For example, a five-by-five square would need just six spares. Start with two units at each of the three interior diagonal cells. Exchange one unit from each of the first two of those cells, then do the same for the last two. The resulting placement is shown below.

~~~text
0 0 0 0 0
0 1 1 0 0
0 1 0 1 0
0 0 1 1 0
0 0 0 0 0
~~~

The new construction joins two shorter intervals by borrowing a spare from their overlap. It builds three widths together, so that one shape supplies the smaller problems needed by the next. The same reasoning suggests that attaching new leaves to the neighbors of the original endpoints in either or both paths need not increase the spare count.

## What the small-row construction would save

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

The [candidate argument](proof.md) uses far corners to propose a lower bound of **the sum of the two graph diameters minus two**. It also asks whether linear combinations of table monomials could beat this count by cancellation. The argument separates stable patterns by coefficient sums over an arbitrary field. The proposed constructions attain that bound on the grids described above, on a diameter-three row graph with a dominating edge paired with a column path, and on the extra-leaf family in Section 7 of the proof.

## What the checks cover

Run from this directory with standard Python 3.9 or newer and assertions enabled. All three scripts use only the standard library and require no input files.

~~~sh
python -B square_walks.py
python -B rectangles.py
python -B buffer_bounds.py
~~~

A separate check by the same model family found no defect in the cases examined. A second AI model family checked the main argument on 2 January 2027 and found that it holds. It also supplied the corrections and earlier sources added then. No person has reviewed the proof. The finite checks below can expose bad placements or routes. They cannot establish the general argument.

### Squares and neighboring sizes

The [square checker](square_walks.py) constructs walks directly. It checks all choices of two rows and two columns for each listed shape, in one orientation. Reversing the walk handles the other orientation. Each move must use adjacent rows and columns with positive starting counts. The final table must match the requested exchange with the original binary placement restored.

| Rows | Widths | Rectangles checked | Longest walk in moves |
|---:|---|---:|---:|
| 3 | 1, 2, 3 | 12 | 4 |
| 4 | 2, 3, 4 | 60 | 35 |
| 5 | 3, 4, 5 | 190 | 246 |
| 6 | 4, 5, 6 | 465 | 1,885 |
| 7 | 5, 6, 7 | 966 | 14,454 |

The width-one base case contributes no rectangles. All 1,693 exchanges passed. These lengths describe the generated walks only. They can grow rapidly and give no speed result. For squares the checker uses the double diagonal before conversion for $q\ge2$ and $T_1(0)$ for three by three, where $q$ is the side length minus two. A second same-family review checked every choice of the free row $h$ through $q=4$. The supplied checker does not exhaust those choices or test the extra-leaf extension.

### Earlier checks

* **Direct search.** The six row types form a double star with centers 0 and 1, leaves 2 and 3 on center 0, and leaves 4 and 5 on center 1. The search explores actual tables. It tests every row pair and column pair for each of 4, 2, 1, 1 and 3 distinct proposed placements at $n=2,3,4,5,7$ respectively. All 1,335 rectangles were reachable.
* **Failure controls.** With four columns, spares at $(0,1),(1,1),(0,2)$ leave the exchange of $(2,0)$ and $(4,3)$ unreachable on the double star. Even the right mass can fail. On a four-by-five path grid, spares at $(0,1),(1,1),(2,1),(2,2),(2,3)$ fail for the exchange of $(0,0)$ and $(1,4)$. Coordinates start at zero.
* **Explicit routes.** For three rows the script checks all ordered column endpoints and internal pivots for $3\le n\le20$. For the double star it routes both sides of 19,890 rectangles to matching tables for $4\le n\le20$, using one prescribed placement per size. The longest combined route observed used 364 adjacent exchanges. The dominating-edge construction proposes $O(n^2)$ exchanges per rectangle, compared with $O(n)$ for two and three rows.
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
4. In the five exchanges of the join, is the required shorter buffer always available, even when the two interior positions coincide? Do all reflections stay inside their prescribed blocks?
5. When two requested leaves share a neighbor, does the temporary slot restore the spare on both sides of the join? Can the row and column extensions be combined with unequal leaf counts?
6. Which parts already follow from existing results on graph-pair ideals, local v-numbers, bounded negative entries or chip-firing? Are there stronger known bounds when both paths have at least five vertices and their sizes differ by at least three?

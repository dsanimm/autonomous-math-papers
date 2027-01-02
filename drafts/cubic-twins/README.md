# One chromatic polynomial, many maximum cuts

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Verifier](verify.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Finite checks do not establish the general claims. Priority and human review remain open.

Three graphs on 20 vertices have maximum cuts of **24, 25 and 26 edges**. In each graph every vertex has three neighbors, the largest independent set has size eight, and the number of proper colorings agrees for every palette size. Each can be drawn without crossings and has a cycle visiting every vertex exactly once.

This is a new extension of the [recovered question about chromatic twins](../chromatic-twins/README.md). It asks how far these costs can separate when the graph size and independence number are both fixed.

## Proposed sharp gap

Let $G$ be a connected simple cubic graph on $n$ vertices. Write $a$ for the largest size of a set containing no adjacent vertices and $\tau$ for the fewest vertices whose deletion makes the graph bipartite. A maximum cut counts the most edges that can cross a division of the vertices into two parts. In a cubic graph it has size $3n/2-\tau$.

Apart from the unique four-vertex case, the bounds used in the draft are

$$
n-2a \le \tau \le \min\left\{\frac{3n}{2}-3a,\ \left\lfloor\frac{n-a}{2}\right\rfloor\right\}.
$$

The two surviving parts can each contain at most $a$ vertices. For one upper bound, take a largest independent set and delete an endpoint of each edge left outside it. For the other, use Catlin's coloring result to obtain a largest independent set as one color class and delete the smaller remaining class.

The interval has width at most **$n/10$**. The proposed construction reaches this gap at $a=2n/5$, even among planar Hamiltonian cubic graphs sharing one chromatic polynomial. The same gap then holds for maximum cut.

## How the construction works

Remove one of two different edges from the same ten-vertex graph. Fix the colors at the two exposed ends. The number of ways to color the rest of the block is the same for both blocks, whether the end colors agree or differ. This lets one block replace the other in a ring without changing the coloring polynomial. Each block contributes four independent vertices. Block A requires three deletions and block B requires two.

| Two-block ring | Independence number | Deletions to become bipartite | Maximum cut |
|---|---:|---:|---:|
| AA | 8 | 6 | 24 |
| AB or BA | 8 | 5 | 25 |
| BB | 8 | 4 | 26 |

For each rational ratio $a/n$ from $1/3$ to $1/2$ inclusive, the draft proposes that **every integer in the displayed interval** occurs at infinitely many orders. At each such order, one family of planar Hamiltonian cubic graphs with the same chromatic polynomial and independence number realizes the entire interval. Inserting fixed triangular prisms or cubes adjusts the ratio. At either endpoint the interval is a singleton. The construction makes no claim for every order, for the smallest possible examples or for three-vertex connectivity.

## Prior work and finite evidence

Catlin's strengthening of Brooks' theorem supplies the coloring bound. For three-chromatic graphs with $a\ge2n/5$ that bound is already in [Furmańczyk, Kubale and Radziszowski](https://arxiv.org/abs/1406.2728). [Choi, Nakajima and Rim](https://doi.org/10.1137/0402004) proved the link between vertex deletions and maximum cuts at maximum degree three, and [Choi and coauthors](https://arxiv.org/abs/2610.41277) show that an optimal deletion set can be chosen independent for every such graph without a $K_4$ component. Related bounds on maximum cuts are due to [Chen, Li and Wang](https://arxiv.org/abs/2511.15226) and [Faria, Klein and Stehlík](https://arxiv.org/abs/1203.3912). Clique overlaps and two-terminal substitutions are established tools, and the manuscript credits earlier results on vertex and edge stability. The proposed contribution is attaining the whole interval while preserving the other graph properties together.

The checker compares partitions by the colors at the two exposed ends, exhausts local assignments, and checks 340 ordered rings of the two blocks at lengths 2, 4, 6 and 8. It examines all cuts up to reversal for each 20-vertex ring. It also checks 922 further ring words with fixed prism or cube blocks using a dynamic program. These are finite checks of the construction. The general interval claim depends on the proof.

## Quick check

Run from this folder with Python 3.10 or newer and assertions enabled. Only the standard library is required.

~~~sh
python -B -I -S verify.py
~~~

# Can matching degrees and coloring counts hide different deletion costs?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Verifier](verify_theorem.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Finite checks do not establish the general claims. Priority and human review remain open.

Counting proper colorings for every number of colors tells us whether a graph is bipartite. If we also know all the vertex degrees, can we tell how many vertices we must remove to make it bipartite?

## Candidate and assumptions

For finite simple undirected graphs, write $\tau$ for the fewest vertices whose deletion removes all odd cycles. The draft proposes that **seven vertices** is the first size where two graphs agree on both the degree multiset and the chromatic polynomial but have different $\tau$. The biconnected examples both have degrees $(2,2,2,3,3,4,4)$. One needs a single deletion, the other two. One triangle in the first graph and two disjoint triangles in the second give the lower bounds, and explicit bipartitions certify the deletions.

Both matching conditions matter to the statement. Dropping the degree condition already permits a six-vertex example. The draft gives two separate ways to amplify the gap by using $k$ copies.

* Joining the copies to a clique of size $r\ge2$ gives a gap of $k$ on $7k+r$ vertices with vertex connectivity at least $r$.
* Connecting successive copies along designated edges gives a gap of $k$ on $7k$ vertices while keeping biconnectivity, maximum degree four and chromatic number three.

## Prior work and finite evidence

**The result follows easily from earlier work, apart from a small finite check.** Peng's 1993 theorem on graphs glued from polygons gives the polynomial equality for both small graphs and for the connected chains. Xu's clique-overlap rule also accounts for it. The amplifications use standard product rules. If the graphs need only be connected, two triangles and two bridges arranged in two ways already give a seven-vertex pair. The candidate concerns matching degrees as well, the first possible order and the two different amplification arguments.

The verifier enumerates all labeled simple graphs on one through six vertices, grouping by degrees and counts of partitions into independent sets. It checks the two seven-vertex witnesses, including connectivity after one deletion. The general constructions require the arguments in the manuscript.

## Follow-up

The [new cubic-graph draft](../cubic-twins/README.md) asks how much variation can remain when every degree is three and the largest independent set also has fixed size. It uses a separate construction.

## Quick check

Run from this folder with Python 3.10 or newer and assertions enabled. Only the standard library is required.

~~~sh
python -I -B -S verify_theorem.py
~~~

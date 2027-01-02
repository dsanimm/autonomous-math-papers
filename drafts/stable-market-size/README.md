# How many people can a stable market leave unmatched?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Verifier](dumb_verifier.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Finite checks do not establish the general claims. Priority and human review remain open.

A market can have enough acceptable pairs for everyone to match, yet leave some people single once no two people may both prefer each other to their assigned outcomes. How much disagreement between the two sides' rankings is needed for that to happen?

## Candidate and assumptions

There are $n$ people on each side. Every person strictly ranks exactly $d$ distinct acceptable partners and prefers any of them to being single. Acceptability is mutual. The draft varies **both** the simple regular bipartite graph of acceptable pairs and the rankings. A fixed graph may impose stricter limits.

Suppose a **stable matching** leaves $u$ people on each side single, and put $m=n-u$. Each acceptable pair's two ranks differ by at most an integer $L\ge1$. For a cutoff $k$, count a disagreement when exactly one partner ranks the other in the top $k$. All acceptable pairs count, including unused ones.

The proposed feasibility conditions are $m\ge d$ and $du\le(d-1)m$. When they hold, the proposed minimum disagreement count at each cutoff is

$$
D_k^{\min}=2\max(0,ku-(k-1)m),\qquad 1\le k<d.
$$

The key claim is **simultaneous attainment**. For each feasible $u$ and each cap $L$, one market with a unique stable matching reaches all these minima. The market depends on the cap. The sum of the minima gives the minimum total absolute rank gap. Summing only at cutoffs $1,1+L,1+2L,\ldots$ below $d$ gives the proposed minimum number of pairs with unequal ranks. The construction assigns rank totals first, then uses two bipartite edge colorings to avoid repeated partners.

## Prior work and finite evidence

Eden, Feige and Feldman give the regular-graph degree bound and the extremal support at $n=2d-1$. Reciprocal rank gaps are also established statistics. The question here is how small all the cutoff counts can be together under the cap.

**Most of the result follows from earlier work in a short argument.** The degree bound was already known. A short count and a known theorem on equitable edge colorings (Bahmanian and Rodger, Theorem 2.1, credited there to de Werra) then give the feasible $u$, the minima of all $D_k$ and their sum. The part that needs more is the minimum number of pairs with unequal ranks when $L\ge2$. Gutin, Neary and Yeo ([arXiv:2505.24637](https://arxiv.org/abs/2505.24637)) study the same loss of pairs without equal list lengths or a measure of disagreement.

The quick check validates 336 explicit markets, including reciprocal lists, mutual first choices, the cap and the claimed counts. The Rust census checks 62,145,792 preference profiles on **two** degree-three supports. A separate Python test examines small markets and 275 rank-transport cases. These supports do not exhaust all market sizes or graphs.

## Quick check

Run from this folder with Python 3.10 or newer and assertions enabled. Only the standard library is required.

~~~sh
python -B -I -S dumb_verifier.py
~~~

## Optional larger checks

[Rust census](search.rs) · [Certificate builder](make_certificate.py) · [Additional tests](falsify.py)

Use a disposable copy of this folder. The certificate builder replaces the supplied JSON. The additional tests write `falsification.json`. See the [shared instructions](../README.md) before running these commands.

~~~sh
rustc --edition=2021 -O -C overflow-checks=yes search.rs -o search
./search
python -B make_certificate.py
python -B -I -S dumb_verifier.py
python -B falsify.py
~~~

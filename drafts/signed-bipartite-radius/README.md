# How small can the radius be at fixed frustration?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Quick verifier](dumb_verifier.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Finite verification does not establish the general proof. Priority and human review remain open.

Give every edge of a complete bipartite graph a plus or minus sign. Flipping all signs incident to a vertex is called switching. If exactly $f$ negative edges must remain after the best switching, how small can the adjacency spectral radius be?

## Candidate and assumptions

The two parts have sizes 4 and $n\ge4$. Write $B$ for the four-row sign matrix. The squared radius is the largest eigenvalue of $BB^\top$. The draft minimizes this value at an **exact** frustration index $f$.

* For $0\le f<n$, the proposed minimizer is unique up to switching and permutations within the parts. It has $n-f$ positive columns. Each other column has one negative sign, with the negatives spread as evenly as possible across the four rows.
* For $f=n+h$ with $h\ge0$, the proposed feasibility condition is $n-4h\ge2$ or $n-4h=0$ with even $h$. At feasible indices the proposed minimum squared radius is $4\lceil n/4\rceil$, except when $4$ divides $n$ and $h$ is odd. Then it is $n+2\sqrt3$.

For $n=16$ that exception makes the minimum alternate between two values from $f=16$ through $20$. The argument groups columns up to sign into two orthogonal bases and compares Gram matrices under the switching constraint.

## Boundary and checks

Solé and Zaslavsky already give the four-row maximum-frustration endpoint and credit it to Brown and Spencer. Spectra for prescribed negative subgraphs also have precedents. The question is whether another signing with the same frustration can do better.

**The lower bound for $f\ge n$ follows easily from known methods.** It is a short argument with inner products of sign rows modulo four, and the index enters only through its parity. The manuscript writes it out. The main content is the range $f<n$. Finding the signings of least spectral radius on a given graph, with no condition on frustration, is an open problem listed by Belardo, Cioabă, Koolen and Wang.

The quick check verifies 660 equality witnesses for $4\le n\le32$. **Its exhaustive comparison is only for $n=4,5$.** The Rust census enumerates counts of the eight column types up to sign for the full listed range. Its CSV must be available before building the certificate.

## Quick check

Run with Python 3.10 or newer from this folder, with assertions enabled.

~~~sh
python -B -I -S dumb_verifier.py
~~~

## Larger checks

[Rust search](search.rs) · [Census CSV](search.csv) · [Certificate builder](make_certificate.py)

Use a **disposable copy** of this folder. The commands below replace the certificate and CSV. See the [shared instructions](../README.md) for shell and resource requirements.

~~~sh
rustc --edition=2021 -O -C overflow-checks=yes search.rs -o search
./search > search.csv
python -B make_certificate.py
python -B -I -S dumb_verifier.py
~~~

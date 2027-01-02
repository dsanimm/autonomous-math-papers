# Where should the right-biased sites go on a path?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Quick verifier](dumb_verifier.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Finite verification does not establish the general proof. Priority and human review remain open.

A random walk starts at zero, steps right there, and stops at $N$. Most interior sites are fair. At a fixed number of sites the walk is more likely to step right. Where should those sites go to minimize the mean crossing time?

## Candidate and assumptions

Take integers $B>a\ge1$, $m\ge2$ and $d\ge1$. There are $k=md$ biased sites with left-to-right odds $r=1-a/B$, so the right-step probability is $1/(1+r)$. The baseline positive integer gaps between the endpoints and successive biased sites are $(B,a,\ldots,a,B)$, of total length $L=2B+(k-1)a$.

Change the length to $L+\epsilon(m+1)$, where $\epsilon=1$ for lengthening or $\epsilon=-1$ for shortening. **Shortening requires $a\ge2$.** Change each gap with index $0,d,2d,\ldots,md$ by $\epsilon$. The spacing is in gap indices.

The proposed test is the value of

$$
r\sum_{j=0}^{m-2}r^{dj}.
$$

Below one the draft proposes that this prescription is the unique optimum and gives its mean crossing time. Above one, moving the correction from index $d$ to $d-1$ improves the prescription. **The draft gives no formula for the optimum above the threshold.** For given numbers that optimum can still be computed exactly by standard discrete convex minimization. The argument rewrites integer rounding errors as interacting corrections and compares their discrete costs.

## Boundary and checks

Procaccia and Rosenthal give the real optimum and the quadratic penalty. Their objective is a quadratic of the kind studied in discrete convex analysis (Murota), where a layout that no common unit step of a set of sites improves is already a global optimum. Once the corrections are known to share one sign, that theorem gives a shorter proof of the threshold, which the manuscript sketches. This candidate treats the specified integer lengths only. It does not settle arbitrary path lengths or speed on the infinite line.

The quick check recomputes hitting times, auxiliary sums and the cost of the proposed relocation for 160 records. It does not exhaust all layouts for those records. The separate Rust census compares every layout on six selected inputs.

## Quick check

Run with Python 3.10 or newer from this folder, with assertions enabled.

~~~sh
python -B -I -S dumb_verifier.py
~~~

## Larger checks

[Rust search](search.rs) · [Certificate builder](make_certificate.py) · [Additional tests](falsify.py)

Use a **disposable copy** of this folder. The commands below replace the certificate. See the [shared instructions](../README.md) for shell and resource requirements.

~~~sh
rustc --edition=2021 -O -C overflow-checks=yes search.rs -o search
./search
python -B make_certificate.py
python -B -I -S dumb_verifier.py
# Optional
python -B falsify.py
~~~

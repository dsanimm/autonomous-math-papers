# How much memory does a sliding rank test need?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Verifier](dumb_verifier.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Finite checks do not establish the general claims. Priority and human review remain open.

Imagine receiving edges on four named vertices. After each arrival, do the last seven edges connect all four vertices? Two connected windows can give different answers as soon as the oldest edge expires. The draft predicts that the smallest deterministic machine needs **367 states**, or 931 if an idle symbol can also arrive.

The formula follows easily from known facts: the Myhill–Nerode theorem, truncation of a matroid, and the path summaries and recent-edge forests already used for sliding windows. A limited search did not find the exact count at each width in print.

## Candidate and assumptions

A stream can name any element of a finite matroid of rank $R$. After **every prefix**, including the empty one, a deterministic Moore machine reports whether the last $W$ symbols have rank at least $k$. Before the window fills, it uses exactly the history available, with no padding. There is no external clock or expiry signal. A loop is an input of rank zero and still advances the window.

Assume $1\le k\le\min(W,R)$. Scan backward, starting at age zero, and stop when rank reaches $k$. Whenever rank rises to $j\le k$, keep the age only if it is at most $W-k+j-1$. For each retained rise below $k$, keep its flat, the set of elements that would not raise rank further at that point. At rise $k$, **keep only the age and discard the flat**. The draft argues that two histories have identical answers under every continuation exactly when their records agree.

For $1\le k\le\min(W,R)$, let $f_j$ count chains of flats from the closure of the empty set through successive ranks up to $j$, with $f_0=1$. Let $z$ indicate whether any loop is available. The proposed minimum state count is

$$
1+\sum_{r=1}^{k} f_{\min(r,k-1)}
\binom{W-k+r-1+z}{r-1+z}.
$$

For $k=0$ or $k>\min(W,R)$ one state suffices. This counts reachable states, without charging for transition-table size or update time.

## Prior work and finite evidence

Ganardi and coauthors' path summaries already record changes in a reverse scan. Applied to the flats of the matroid truncated at rank $k$, they give the record above before the age cut. Their construction is stated for windows of variable size. Tracking recent distinct letters and maintaining recent forests for connectivity are established techniques. [Anderson, Blelloch and Tangwongsan](https://arxiv.org/abs/2002.05710) already report the exact number of components of a sliding window from such a forest. The candidate concerns the exact age cutoff and the minimum for each width, including short prefixes.

The quick check refines the output partition by successor states for 32 cases on three-dimensional binary vectors, with and without zero, comparing 34,456 history labels. The Rust scan covers 22,542,017 eight-symbol streams at width seven and threshold three. The separate continuation tests cover 843,661 histories in 272 cases.

## Quick check

Run from this folder with Python 3.10 or newer and assertions enabled. Only the standard library is required.

~~~sh
python -B -I -S dumb_verifier.py
~~~

## Optional larger checks

[Rust census](search.rs) · [Certificate builder](certificate.py) · [Additional tests](falsify.py)

Use a disposable copy of this folder. The certificate builder replaces the supplied JSON. The additional tests write `falsification.json`. See the [shared instructions](../README.md) before running these commands.

~~~sh
rustc --edition=2021 -O -C overflow-checks=yes search.rs -o search
./search
python -B certificate.py
python -B -I -S dumb_verifier.py
python -B falsify.py
~~~

[← All mathematics](../../README.md#research-notes)

# How joining two orders can raise dimension

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="With k equal to four, two pieces of dimension two can produce dimension four. Six shared points route the comparisons, each to a single target."></picture>

The dimension of a partial order is the fewest complete rankings whose common comparisons give exactly that order. Two pieces can each need just two rankings, yet joining them along shared, mutually incomparable points can require arbitrarily many.

**For any k ≥ 3, the construction has 4k − 2 points and dimension k.** Every interval is a chain of at most three points. The increase happens when the pieces are joined. Baker’s theorem says taking the Dedekind–MacNeille completion preserves dimension.

### How many shared points are necessary?

Put k sources in one piece and k targets in the other. Each source must precede every target except its own match. Route these comparisons through shared points, each below **at most one target**. If both pieces have dimension at most d, with 2 ≤ d < k, the minimum number of shared points is **2k − d**. At most d targets can use just one shared point each. The rest need at least two. The construction attains the bound.

For d = 2 equality forces the prefix and suffix pattern shown above, up to relabeling. Allowing one shared point to serve several targets changes the question. The sharp lower bound here requires the stated restriction.

### Check the construction

With Python 3.12 and assertions enabled, run in this directory.

```sh
python -m pip install python-sat==1.9.dev27
python -B verify.py
```

The script checks embeddings and intervals through k = 6, uses a SAT solver for small dimension tests and enumerates the equality cases for k = 3 and 4 at d = 2.

[Proof in LaTeX](paper.tex) · [Verification script](verify.py) · [Outside check and corrections](review.md)

The manuscript is supplied as uncompiled LaTeX. An AI model from another family reviewed the mathematics. Human review and priority remain open.

# How many local readings must change when phases disagree?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Verifier](dumb_verifier.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Finite checks do not establish the general claims. Priority and human review remain open.

Two complex signals can agree in magnitude at every site and still disagree in phase. After allowing one global phase rotation, how few local intensity readings can distinguish signals that still differ at $s$ or more sites?

## Candidate and assumptions

Place $n\ge3$ sites on a cycle. The magnitudes are **trusted and supplied separately**. Both signals have the same $m\ge2$ nonzero sites. Their positions can vary in the minimization. At each lag $1\le d\le r<n/2$, record both squared magnitudes

$$
\lvert x_i+x_{i+d}\rvert^2,\qquad
\lvert x_i+\mathrm{i}x_{i+d}\rvert^2.
$$

Each scalar and each repeated copy has its own address. The integer repetition counts satisfy $w_1\ge\cdots\ge w_r\ge1$. The cost counts exact scalar changes, with no noise tolerance.

For $1\le s\le\lfloor m/2\rfloor$, the proposed minimum comes from two intervals of sizes $s$ and $m-s$, each with a constant phase ratio. The $n-m$ zero sites split as evenly as possible between the two gaps. This main statement follows easily from earlier work: once the readings are rewritten as a partition problem, it takes only Pruss's rearrangement theorem on the discrete circle and a short concavity argument. For 14 occupied sites on a 17-site cycle, four lags and one copy each, the proposed counts at separations one, two and three are 5, 8 and 9.

For larger separations, group sites by phase ratio. No group can exceed $m-s$. The draft gives a second lower bound and a packing test for fitting whole groups between zeros. Passing the test suffices for equality. It is necessary when the first lag has strictly greater weight than the next, taking the next weight as zero for a single lag. With tied weights the test can fail even at equality. The draft covers all separations with zero or one missing site. Some larger separations with more missing sites remain open.

## Prior work and finite evidence

Iwen and coauthors describe the two-site masks. Pruss's circle rearrangement and known interval bounds supply geometric tools. The proposed step counts separately addressed changes over all support placements and phase partitions. Crossings between different ratios force a changed scalar, and conjugate signals can attain that cost.

[Ma and Zhang](https://doi.org/10.5281/zenodo.25434923) (20 December 2026) classify every set attaining the interval bound for unit weights, which bears on the tied-weight case left open here. [Makai and coauthors](https://arxiv.org/abs/2502.14515) have an earlier interval bound for fixed powers of long cycles. [Chen, Suh and Goldsmith](https://arxiv.org/abs/1504.01369) treat the same kind of graph, with read counts depending on separation, under random noise. [Buzzard and Shank](https://arxiv.org/abs/2111.04262) solve a related vertex and edge deletion problem that bounds component diameter. [Hand and Voroninski](https://arxiv.org/abs/1612.03547) and [Huang, Li and Xu](https://arxiv.org/abs/2312.06190) study corrupted readings with Gaussian measurements.

The quick check enumerates partitions for 206 cases on cycles of size three through eight with descending weights. The Rust scan tests 67,108,864 four-symbol words at length 13, allowing at most three nonzero phase classes. A separate subset calculation covers 2,196 cases through size 11 with unrestricted class counts.

## Quick check

Run from this folder with Python 3.10 or newer and assertions enabled. Only the standard library is required.

~~~sh
python -B -I -S dumb_verifier.py
~~~

## Optional larger checks

[Rust census](search.rs) · [Additional tests](falsify.py)

Use a disposable copy of this folder. The additional tests write `falsification.json`. See the [shared instructions](../README.md) before running these commands.

~~~sh
rustc --edition=2021 -O -C overflow-checks=yes search.rs -o search
./search
python -B falsify.py
~~~

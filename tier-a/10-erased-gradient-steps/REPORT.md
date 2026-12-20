# C18-01 · Gradient steps under adversarial erasures

[Five-page paper](paper.pdf) · [Source](paper.tex) · [Exact certificate](certificate.json) · [Verifier](dumb_verifier.py) · [Reviews](referee_rounds.md) · [Registry audit](prior_art.json)

## The result

Fix $2k$ positive gradient steps before seeing a symmetric positive definite quadratic with spectrum in $[1,K]$, $K>1$. Skipping an update consumes its slot. The adversary can erase exactly, or up to, $k-1$ whole updates. The loss is the worst ratio of final to initial Euclidean distance to the solution. Write $h=2/(K+1)$ and $B_0=((K-1)/(K+1))^{k+1}$.

* For $k=2$, a variable schedule always strictly improves on the best constant schedule.
* For $k=3$, strict improvement holds exactly for $K<K_*$. The unique threshold satisfies $1.233703757<K_*<1.233703758$. At equality there are two optimal multisets.
* For all $k\ge4$, the unique minimizer uses $h$ throughout, with value $B_0$. This also holds for $k=3$ above the threshold.

In the gain regime the unique optimal multiset has $k$ copies of $\alpha$ and $k$ copies of $\beta$. For $t=\alpha/\beta$ fix the scale by equalizing $(1-\alpha)(1-\beta)^k=(K\alpha-1)^k(K\beta-1)=E(t)$ on $1/K\le\beta\le\alpha\le1$. The exact optimum is $I(t_*)=k^k(t_*-1)^{k+1}/[(k+1)^{k+1}t_*]$ at the unique crossing $E=I$ after $E$ has returned to $B_0$ on its decreasing branch. The competing worst cases are scalar quadratics with curvatures $1,K,(k/\beta+1/\alpha)/(k+1)$ and suitable surviving multiplicities. The proof compresses arbitrary schedules, establishes the single maximum of $E$, then determines the sign at its return using a monotone parametrization. All claims are about fixed positive schedules on quadratics with exact surviving gradients.

The local [w03 paper](../c13_math_papers_w2/papers/w03_heavy_ball/paper.tex) concerns selection of period-three heavy-ball cycles for a scalar piecewise quadratic with a momentum state. Here the Hessian is fixed, the iteration has no momentum, and the question is a finite minimax over surviving subproducts. No cycling or interpolation construction is used.

## Evidence

* [Rust source](search.rs) and [output](search.txt) cover **54,765,315** distinct strict-split schedule multisets across four grids with **zero violations**. For $K=a/b$, offsets from $h$ are $\rho i/n$ with $i=1,\ldots,n$ and $-\rho j/n$ with $j=1,\ldots,\lfloor nb/a\rfloor$, $\rho=(K-1)/(K+1)$. The search takes all $k$-multisets on each side, checks counts against binomial products, and compares both endpoint witnesses and the compressed interior peak to available original products. It checks for strict gains of the compressed schedules, including their absence in the two predicted no-gain slices. Counts of gains refer to inputs after compression. These are finite checks of the reduction, not complete optimizations over continuous schedules. Rust 1.99.0 (b940084d7), checked i128 operations, 16 worker threads per grid. The i7-11800H host provides eight physical cores and sixteen logical processors.
* The independent [falsifier](falsify.py) enumerates survivor subsets, then brackets the maximum of each absolute product by isolating the root of its decreasing logarithmic derivative in every relevant root gap. It uses rational intervals, including exact endpoint values, without importing the optimizer. [Results](falsification.json) cover 16,548 schedule tests, 1,444 strict splits, 72 proposed pairs and 3,348 cached survivor polynomials including near-threshold cases. It tests ties, out-of-range steps and individual expansion. No violation was found. Interval comparisons include a tolerance of $10^{-16}B_0$ where indicated in the code.
* The [generator](make_certificate.py) uses decimal bisection only to propose rational pairs. The 36-line [verifier](dumb_verifier.py) checks exact lower and upper bounds from equation (5) at 72 fixed parameter points, with relative width at most $10^{-18}$. It also checks both short table rows by rational arithmetic. The paper proves the universal inequalities. This checker does not formalize the calculus proof. [Timing](timing.json) from [replay](replay.py) on Python 3.12.7 gave a median **0.0990594 s** across 15 new processes including startup. **57 distinct mutations** were rejected across every field and record deletion, duplication and reversal.
* Tectonic 0.15.0 built the PDF. Fontconfig warned about its default configuration. The final cached build had no missing characters, overfull boxes or unresolved references.
* [Three independent ephemeral Astra High assessments](referee_rounds.md) returned **ACCEPT / ACCEPT / ACCEPT** for the proof outline, manuscript and revised manuscript with code and selected evidence. The last referee checked the extended result and reviewed the algorithms without executing them. These are model assessments only. The [claim ledger](ledger.json) validated with no errors or warnings.

## Priority limits

The [search archive](prior_art.json) contains 148 distinct successful registry requests (56 Crossref, 92 DataCite), 136 nonempty responses, 2,575 hits and 2,102 distinct lowercased DOIs, including every cited DOI. It retains query, URL, receipt time, ordered hits and deduplicated metadata with available abstracts clipped to 2,500 characters. Rate-limited Crossref queries were retried, including one on a second pass. The [replay](prior_art.py) uses the public registries only. Neither OpenAlex nor the arXiv export API was queried.

[Adsuara et al.](https://doi.org/10.1016/j.jcp.2016.12.020) and [Takabe and Wadayama](https://doi.org/10.1587/transfun.2021EAP1139) give context for scheduled relaxation and gradient steps. The closest product comparison is [Agarwal, Goel and Zhang, Theorems 8–10](https://proceedings.mlr.press/v139/agarwal21a/agarwal21a.pdf), which bound ordered prefixes, suffixes and contiguous infixes. The adversary here may keep any subset of prescribed size. [Kalantzis et al.](https://doi.org/10.48550/arXiv.2407.01098) study random missing matrix-vector entries and expected convergence. [Wolfson-Pou and Chow](https://doi.org/10.1137/24M1669669) address asynchronous semi-iteration. The inspected material did not reveal this exact minimax classification. The search has false positives, version duplicates and a 25-hit cutoff. It cannot certify novelty.

## Reproduction

Run locally in this directory with Python 3, Rust and Tectonic on PATH.

~~~powershell
New-Item -Type Directory -Force .build
rustc -O -C overflow-checks=yes search.rs -o .build/search.exe
.build/search.exe
python make_certificate.py
python dumb_verifier.py
python replay.py
python falsify.py
tectonic paper.tex
~~~

The verifier, generator, timing harness and falsifier use the Python standard library. Optional live search replay needs requests and can change the archive. The [referee launcher](referee.py) uses the requested installed CLI. No changes to live scripts or databases, commits, pushes, publication submissions or paid purchases were made.

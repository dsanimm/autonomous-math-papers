# C19-03 · Paper 20

[Six-page PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Verifier](dumb_verifier.py) · [Referees](referee_rounds.md) · [Registry results](prior_art.json)

**Result.** The optimal approximate local privacy channel can strictly outperform every independent mixture of a pure channel with an arbitrary disclosure branch of probability $\delta$. The theorem gives an exact criterion, an explicit channel, and a matching two-row LP dual.

## Problem and exact solution

The alphabet has $r\ge2$ parts of $m\ge2$ symbols each. A channel observes one symbol and reports one symbol. Every ordered pair of inputs and every output event satisfies approximate local privacy. Correct reconstruction costs zero, cross-part errors cost one, and within-part errors cost $1+w$ for $0\le w\le1$. At $w=1$ this is shortest-path loss on a balanced complete multipartite graph. I checked [C17-01](../c17_paper_game_mech/paper.tex) directly. Its inputs are ballot profiles, its output is a binary winner, and its objective is worst metric social-cost distortion. This work uses no voting, profiles, block changes, support counts, or social-cost ratio. The two papers share the privacy definition.

Let $A=e^\varepsilon$, $h=m-1$, $k=(r-1)m$, $s=wh$, $F=h+(k+1)A$ and $B=(h-A)F+kA(A-1)$. Define

$$
c=\begin{cases}
(1-\delta)/(A+k+h) & A\ge s,\\
\max\{(1-\delta-k\delta/h)/F,\ (h-A)(1-\delta)/B\}& A<s.
\end{cases}
$$

The minimum worst-input expected loss is **$1-\delta+(s-A)c$**. Assign probability $a=\delta+Ac$ to the truth, $c$ to each other member of its part and $(1-a-hc)/k$ to each remaining symbol. The proof averages arbitrary channels over label symmetries. Four necessary event inequalities yield the exact dual without assuming sorted probabilities in the converse.

For $0<\delta<1$ the improvement over the best truthful mixture is strict exactly when $1<A<s$. In that regime it peaks at $\delta=hA(A-1)/(B+hA(A-1))$. With two parts of four symbols, graph distance, $A=2$ and $\delta=1/5$, optimal risk is $164/195$ versus $168/195$ for the mixture.

## Evidence

- [Rust source](search.rs) and [receipt](search.txt) use rustc 1.99.0 with overflow checks, signed 128-bit integers and 16 workers on 16 reported logical processors. The grid crosses $r=2,\ldots,17$, $m=2,\ldots,81$, $8A=8,\ldots,135$, $64\delta=0,\ldots,64$ and $w=0,1/2,1$. Each solve searches pairs of tight rows, verifies a feasible channel against both complete event divergences, matches nonnegative dual weights, and compares the value with the formula. All **31,948,800** configurations passed with zero violations in 1.8604 seconds. Formula branch counts were 14,110,720 randomized response, 767,569 block and 17,070,511 union, assigning event ties to the block. The initial graph-only sweep passed. A normalization transcription error in the three-weight extension triggered an immediate failed search. Restoring $kb=1-a-hc$ fixed it before the complete rerun.
- [Falsifier](falsify.py) and [results](falsification.json) cover 600 comparisons with a floating-point SciPy HiGHS LP over unrestricted row-stochastic channels. Only the candidate risk comes from the formula generator. The LP separately builds all ordered-pair positive-part constraints with no symmetry reduction. Maximum absolute error was $5.22\times10^{-15}$ against tolerance $10^{-8}$. Small alphabets also gave 1,653,120 exact pair/event checks. Cases include privacy endpoints, branch ties and perturbations of the switch. The independent optimization is numerical, while the infinite-family proof is analytic.
- [Replay generator](replay.py) and [timings](timing.json) cover 1,215 exact witnesses. Each row holds $r,m,A,\delta,w,a,b,c,R$ and four dual weights as canonical rational strings. The 35-line verifier uses only the Python standard library and fixes the parameter grid independently of the file. It checks normalization, all-event privacy, risk, and exact dual equality. Median wall time across 11 fresh interpreter runs was **0.468 s** including startup, with one run above one second. All **65/65** distinct one-cell perturbations by $1/97$ were rejected, covering every field. The certificate verifies the panel only.
- [Blind reports](referee_rounds.md) record **ACCEPT → ACCEPT → ACCEPT** from three fresh Astra High contexts. The first reviewed the graph-distance outline, the second the full variable-cost manuscript and the third the manuscript and checking code. The last referee also ran the verifier. These are same-model evaluations. No referee independently established priority or reran the full Rust and SciPy sweeps.

## Priority screen

[Collector](prior_art.py) and [query log](prior_art.json) record 58 distinct searches per registry, 116 successful requests and 97 nonempty result sets, with 1,839 returned records and **1,041 distinct normalized DOIs**. One DataCite timeout succeeded on retry with zero results. The log includes source, query, URL, UTC time and returned metadata. The collector uses Crossref and DataCite only, up to 25 hits each. No OpenAlex or arXiv export API was queried.

I screened titles and available abstract excerpts for distortion, optimality, approximate local privacy and multipartite structure, then checked the closest results using primary texts. Only 324 deduplicated entries had nonempty abstract excerpts in the last-record-per-DOI view. No title or excerpt in that view contained “multipartite”. This is a limited search with incomplete abstracts and unrelated hits. **Priority remains provisional.**

- [Zhong and Bu, Proposition 8(2)](https://arxiv.org/pdf/2204.12057#page=8) already gives the Hamming endpoint after inversion, including the full set of priors.
- [Kairouz, Oh and Viswanath, Theorem 18](https://jmlr.org/papers/volume17/15-135/15-135.pdf#page=24) establishes binary-input optimality of a flagged mixture for utilities satisfying data processing. The paper also develops pure local privacy staircase and LP methods.
- [Kalantari, Sankar and Sarwate](https://doi.org/10.1109/TIFS.2018.2831619) treat robust Hamming distortion under pure privacy. [Alvim et al.](https://doi.org/10.3233/JCS-150528) use graph symmetries and identity gain. Here the proposed contribution is the two-cost minimax formula and exact mixture gap for all-pairs privacy.

## Local reproduction

Run from this directory with Python 3.10 or later, SciPy for the unrestricted LP, Rust, and Tectonic. The verifier itself needs no dependencies. The live registry archive is separate from offline replay. The collector uses Requests and skips successful entries already present.

~~~powershell
python dumb_verifier.py
python replay.py
rustc --edition 2021 -O -C overflow-checks=yes search.rs
.\search.exe
python falsify.py
tectonic paper.tex
~~~

Tectonic 0.15.0 fetched two missing fonts after cached-only compilation failed. It warned about the default Fontconfig configuration. All six pages rendered, with no missing glyphs, unresolved references or overfull boxes in the final TeX log. Work stayed local to this directory on perf/research-pipeline. No external submission, paid run, commit, push or change to live scripts or the idea database.

### SHA-256 of delivered outputs

~~~text
6508cc8ae5e48ea345f3ad8b5867c7779abe7190674e67998b39b426ba60e4d7  paper.pdf
a18217b2ec1477868031b574f24c8f205bf84d3a2fd734db22d258050b230049  certificate.json
094d709fc071868dd499115c1f315a305ecfa6c7fcec2a180de3ea2f3c911ab1  prior_art.json
2ccf2a1f55b23ceb4a63800dad18920339a8de2dd7874e7d3cb470dc3aa1213b  falsification.json
aa8742cf0f9d1ab8cad22613a0f37eb867d81fb4d5469bb55dd5dd18ed07a167  timing.json
207fea5da55db81b143b55a8de6cf01c4516bb7d9e6f3c1d2d745a6efebf4685  search.txt
~~~

# C16-03 | When six layers hide their positions

[Six-page paper](paper.pdf) | [TeX](paper.tex) | [Certificate](certificate.json) | [Verifier](dumb_verifier.py) | [Referees](referee_rounds.md)

## What can be recovered

For a periodic binary cell, fix the two material labels and count each elementary layer separately. Two cells are twins if their signed transfer traces agree for every pair of phases and all positive impedance ratios, yet no rotation or reflection identifies them. The result therefore preserves both Floquet multipliers, all band boundaries and the pass/stop set along any frequency path. It does not assert equal transmission through a finite sample, allow arbitrary subdivisions, or guarantee recovery from noisy data or band labels alone.

With at most five B layers, the trace determines the bracelet. With exactly six B layers and m A layers, list the numbers of A layers preceding successive B layers, allowing zero. All exceptional pairs are

    (u,v,h,u,h,z)    and    (u,v,h,z,u,h)
    u+h = v+z = t,   u<h,   v<=z,   u!=v

with nonnegative integer entries. The number of unordered pairs is zero unless m = 3t, when it is floor(t^2/4). Each member is primitive and has just one twin. The proof establishes the converse to a substitution construction in this multiplicity range. It also gives a finite signed-trace sampling test for arbitrary fixed counts.

The known minimum length with labels fixed is 12. If a global material exchange is also forbidden as an explanation, the minimum is 15, or 18 for equal material counts. At length 18 the words AAABABBAABABBABABB and AAABABBABABBAABABB work. Multiplying all run lengths by any positive integer gives primitive balanced examples of every length divisible by 18. Material exchange is an extra exclusion on the pair. It need not itself preserve trace at independent phases.

## Discovery boundary and disjointness

The [C12 W2 result](../c12_science_applied/REPORT.md) concerned equal phase only. The original 16-layer witness fails the independent-phase test in [falsify.py](falsify.py). Rotation and reflection are retained. The new classification allows arbitrary imbalance and unbounded gap sizes. No threshold here is a claim about the number of interfaces after merging like materials.

- [s02 and w08](../c12_challenge_sweep/REPORT.md) ask about instability of variable-step Verlet words at fixed autocorrelation, and modular versus ordinary momentum for Fourier interactions. Here the two layer phases vary independently and the target is universal trace identity. The shared transfer-matrix algebra with s02 does not entail the same property or census.
- [p06](../c11_cert_proofs/REPORT.md) optimizes a scalar multistep Schur interval. [a08](../c10_open_problems/REPORT.md) optimizes positivity of a rational exponential approximation of order three. Neither discretization or objective is used.

## Evidence and limits

The [49-line verifier](dumb_verifier.py) redoes the finite proof over integer linear forms. A mismatched formal sum forces a match with one of the other side's uncancelled sums, reducing the dimension by one. This covers specializations with repeated gaps and arbitrary integer sizes. Across 18 permutation representatives it visits 798 nodes. Only three leaves survive without formal dihedral agreement, all in dimension three at six gaps. Every such leaf must pass the stated parametric identity. The verifier also directly excludes nonexchange collisions at balanced lengths 12, 14 and 16 by integer products. The [certificate](certificate.json) stores visit, dihedral-leaf and family-leaf counts by root and dimension, plus balanced orbit and specialization counts. The short program checks the exhaustive part of the proof. The reduction to those decks, construction and counting arguments are mathematical proofs in the paper.

[Replay](replay.py) measured the final checker in 13 clean Python 3.12.7 processes, including startup. The [median](timing.json) was **0.431695 seconds**. It rejected 66 of 66 altered files, covering one count per root and array, each balanced count, and deletion of each top-level group. The target was below one second and at least 25 rejections.

[Rust 1.99.0](search.rs) with checked arithmetic used 16 workers on 8 physical cores and 16 logical processors. The complete run took 23.0333 seconds excluding compilation. It visited every labelled cell with 2 <= n <= 38 and 1 <= k <= min(6, floor(n/2)), plus (14,7) and (16,8). Across [194 count regimes](search.csv) that is **19,326,672 cells**, 298,443 bracelets, 100 coincident pairs at the exact integer specialization and 94 surviving the exchange exclusion. There were zero violations. It checks each word against its canonical representative, binomial populations, and the complete predicted pair sets through six. The two additional balanced regimes test only the exchange exclusion. Equality at one point alone cannot establish a universal identity.

An initial loop also applied the balanced exclusion to unbalanced (16,7) and failed. This was outside the balanced claim. The 7 and 9 composition has an actual universal pair, AAABABBABABBBABB and AAABABBBABBABABB. The corrected search explicitly limits the two supplemental tests to balance. Both the paper and independent falsifier preserve this counterexample to extrapolation.

The [Python falsifier](falsify.py) uses a separate polynomial encoding by carry-free matrix multiplication. It checks every rooted gap list for 1 through 6 B layers and 0 through 20 A layers, including all-zero gaps. [Results](falsification.json) cover 296,009 lists, 27,732 bracelets and 22 exceptional pairs, plus independent balanced censuses finding 0, 0 and 10 exchange-inequivalent pairs at lengths 14, 16 and 18. It also checks 50 dilations, nine local perturbations, the original C12 example and six block realizations. Zero violations. This is exact enumeration, with no stochastic or physical simulation.

## Priority audit

[Registry archive](prior_art.json) records 122 successful distinct registry/query combinations, 74 Crossref and 48 DataCite across 74 query texts, between 11:38:53 and 11:49:01 UTC on 19 December 2026. Three additional Crossref 429 records are retained and each affected search later succeeded. There were 29 empty successful responses. The 2,073 DOI occurrences represent **1,711 distinct case-folded DOIs**, 438 with abstract text in the last record for each DOI. Every result on each requested first page is preserved with duplicates. The cap was 25 hits per query, eight authors and 3,500 abstract characters per hit. No OpenAlex or arXiv export API calls. Search texts and URLs are recorded. The [collector](prior_art.py) adapts the C15-03 utility, with follow-up searches consolidated into its query list. Title and abstract screening was supplemented by targeted primary-text reading. All six manuscript DOIs occur in the archive.

- [Lawton, Louder and McReynolds, p. 181](https://ems.press/content/serial-article-files/29814#page=17) explicitly give the length-12 positive non-reversal pair and ask for classification, generating families and growth. Their example is recovered here. The unrestricted problem remains open in this work.
- [Bochi and Laskawiec, sections 3.2-3.3](https://arxiv.org/pdf/2301.12574#page=11) give the substitution mechanism and length-12 construction. [Vladimirov, p. 3](https://arxiv.org/pdf/2406.17524#page=3) also notes this minimum. The six-copy result proves necessity and gives the exact count. It does not claim discovery of the mechanism.
- [Southcott, Theorem 6.6](https://doi.org/10.1017/S1446788700012544) constrains the syllables of trace-equivalent words. [Horowitz](https://doi.org/10.1002/cpa.3160250602) is foundational for trace characters. [Greene, Theorem 1.1](https://doi.org/10.13001/1081-3810.1999) establishes reversal invariance. [Huang](https://www.d.umn.edu/~jgreene/masters_reports/Zhanwen%20Huang_s%20Thesis.pdf) discusses counting classes via rotation and reversal. Counting those orbits alone misses the exceptional identifications.
- [Shmuel and Band](https://doi.org/10.1016/j.jmps.2016.04.001) study the phase representation and band-gap structure for laminates. The inverse question here concerns full signed traces of reordered binary cells. [Laskawiec](https://doi.org/10.1016/j.laa.2025.04.014) classifies regions for maximizing matrix products, a different objective.

I found no matching six-copy converse and count in this audit. **Priority remains unresolved.** Limited metadata, finite result pages and terminology across word combinatorics, trace characters and inverse spectral theory prevent a claim of historical novelty.

## Review outcome

Three fresh Astra High sessions returned **MINOR -> MINOR -> ACCEPT**. The [review record](referee_rounds.md) contains all comments and resolutions. These were model reviews by inspection. The optional final clarification follows by cutting a repeated binary cell at corresponding copies of B in successive periods, which repeats the cyclic gap list. The accepted manuscript is unchanged.

## Reproduction

Run in this directory on Windows. Only the optional metadata collector needs requests. It skips previously successful queries. For a fresh live audit run it in an empty directory.

~~~powershell
rustc --edition 2021 -O -C overflow-checks=yes search.rs
.\search.exe | Set-Content -Encoding ascii search.csv
python dumb_verifier.py
python replay.py
python falsify.py
tectonic --keep-logs paper.tex
~~~

Built with Tectonic 0.15.0. A host fontconfig warning remained. The final log showed no missing glyphs, unresolved references or overfull boxes. All six pages were rendered and inspected. Branch perf/research-pipeline, observed base e42752d542c4e7529b12068c4429f113d89e8d7e. All authored files are local to this directory. No live scripts or idea database edits, commit, push, external submission or purchases. Model sessions used the configured Codex CLI. Billing telemetry was unavailable.

# C15-04 | Monochromatic rectangles at fixed even height

[Six-page anonymous paper](paper.pdf) | [LaTeX source](paper.tex) | [Blind assessments](referee_rounds.md) | [Certificate](certificate.json) | [Verifier](dumb_verifier.py)

**All three blind Astra High assessments returned ACCEPT.** The first reviewed the proof plan, the second reviewed the complete draft and the third reviewed the revised manuscript and certificate. No mathematical objection remains open in these reports.

## Result

For a red-blue grid with $2k$ rows ($k\ge2$), take the number of columns of each color on each unordered pair of rows. A single grid minimizes the sum of any nondecreasing convex function of these counts, for every sufficiently large width at fixed height. This gives simultaneous minima for all constant two-row submatrices of any given width. Repeated columns are allowed. Only the two-row orientation is counted.

Let $M=2k(2k-1)$, $a=(k-1)/2$, $b$ the nearest integer to $na/(2k-1)$ with ties down, $d=na-(2k-1)b$, $S=2kd$. Set $L=|S|$ except when $n$ is odd and $|d|<a$, in which case $L=k(k-1)+2\mathbf1_{\{k(a+d)\text{ odd}\}}$. The optimal list has $(L-S)/2$ copies of $b-1$, $M-L$ of $b$ and $(L+S)/2$ of $b+1$. The minimum number of monochromatic rectangles is

$$M\binom b2+bS+(L-S)/2.$$

The same expression is a lower bound at every width. The main obstruction is that differences between red and blue pair counts equal sums of row imbalances. Odd width forces extra absolute deviation, and degree parity can add one further rectangle. Integer clique trades and addition of complete block families prove attainment. The paper gives a coarse explicit sufficient threshold. No sharp general threshold is claimed.

**Eight rows.** For $n\ge8$, write $12n=56q+h$ with $0\le h<56$. The minimum is $56\binom q2+hq+4\mathbf1_{\{h=4\text{ or }52\}}$. Every rectangle minimizer has the optimal list and minimizes all the other costs. Widths one through seven give 0, 0, 2, 4, 12, 18, 30. Width seven rules out an earlier uniform onset. A uniform 14-column block adds three to every count, so 14 base cases suffice.

## Computational evidence

* Rust 1.99.0 (b940084d7), 16 logical processors and 16 worker threads. [search.rs](search.rs) ran 16 streams, 42 widths, six restarts and 6,000 proposals per restart, or 24,192,000 proposals. These may repeat. Twelve streams use balanced columns and four allow unrestricted proposals. [discovery.txt](discovery.txt) lists width, remainder, best observed cost, excess over plain rounding and column bytes. The raw search met the exact minimum through 41 and returned 2,020 at 42. Three copies of the width-14 block give the true 2,016. Assertions added after discovery checked every proposal against the bound and verified lifted optimizers at all 42 widths. The replay reproduced the original output byte for byte.
* [exhaustive.rs](exhaustive.rs) independently enumerated all 62,020,671 distinct row multisets combined at widths 1 through 5. At 6 and 7 it pruned only partial sums strictly above the witness, leaving 600 and 30,660 complete minimizers respectively. [exhaustive.csv](exhaustive.csv) records width, complete leaves, pruned prefixes, minimum and workers returning a leaf. The rerun matched byte for byte. The larger widths have constructive proofs and sampled search, without an exhaustive enumeration claim.
* [falsify.py](falsify.py) tested every alternative byte in every column of the selected eight-row grids at widths 8 through 35. All 153,510 replacements obeyed every descending partial-sum inequality. An independent enumeration of 2,324,784 six-row width-five multisets found 120 minimizers of cost four, ruling out the tempting cost three. Independent degree-sequence realizations and actual signed-block lifts covered 1,272 residue representatives at heights 4, 6, 8, 10 and 12, including 30 extra parity cases. [Results](falsification.json) show zero failures.
* The 35-line standard-library verifier checks actual bytes, all 56 pair counts, the small transposed lower bounds, target profiles and the translation block. The lower inequality and general signed construction are proved on paper. The certificate covers the finite witnesses. The general proof has no proof-assistant formalization. [Replay](replay.py) rejected 62/62 mutations, including 20 balanced replacements of the right lengths. [Timing](timing.json) gives 0.112 s median and 0.125 s maximum over 15 fresh Python 3.12.7 processes including startup.
* Tectonic 0.15.0 produced six pages. Fontconfig reported a missing default configuration. The final TeX log had no unresolved references, missing glyphs or overfull boxes. All pages were visually checked and the printed witnesses matched the JSON.

## Prior art and scope

The [archive](prior_art.json) has 112 successful live registry queries, 56 per registry, including 83 nonempty responses, 1,528 returned items and 1,059 distinct case-folded DOIs. Five Crossref queries initially returned HTTP 429 and succeeded on retry. [Collector](prior_art.py) logs query URLs, retrieval times and selected metadata with abstracts truncated to 3,500 characters. Searches covered grid multiplicity, bipartite Ramsey numbers, designs, two-level arrays, integral decompositions and specific titles. All seven manuscript DOIs were checked against the archive. No OpenAlex or arXiv export API requests were used.

The closest full-text comparison is [Alm and Miller, Section 3 and Table 2](https://arxiv.org/pdf/2611.19635). They define the same rectangle parameter, give the eight-row values for widths 3 through 8, and use convex pair counting. We claim no priority for those values or that method. [Cooper et al.](https://doi.org/10.1137/080740702) address box counts, and the [nine-row square classification](https://doi.org/10.5281/zenodo.24596137) concerns a different fixed board. [Regular graph designs](https://doi.org/10.1016/0378-3758%2895%2900091-7) and the classical integral design results of [Graver and Jurkat](https://doi.org/10.1016/0097-3165%2873%2990037-X) and [Wilson](https://doi.org/10.1016/S0195-6698%2813%2980046-7) supply design context. We found no matching general formula in the inspected sources. The proposed contribution is the complementary-color optimization with the parity correction and sharp eight-row onset. Registry matches include irrelevant hits and overlapping versions. Metadata and selected full texts cannot establish priority, especially for paywalled results or equivalent formulations in design theory.

The six requested earlier collections were checked. This concerns grid submatrix multiplicity, distinct from the earlier spectral and transient problems, chromatic deletion, pattern cycles, testing, online scheduling, stability, moments, lattice geometry, discrete dynamics and board coverage. Work remained local to this package on perf/research-pipeline at base e42752d542c4e7529b12068c4429f113d89e8d7e. No live pipeline or idea database edits, commit, push, external submission or new paid service. The referees are model assessments. Authorship and publication priority remain open.

## Local reproduction

Use a Windows shell in this directory with rustc, Python and Tectonic on PATH. The registry collector optionally needs requests. It reuses successful records in place. Run in an empty directory for a fresh snapshot.

~~~powershell
rustc --edition 2021 -O search.rs
.\search.exe | Set-Content discovery.txt -Encoding ascii
rustc --edition 2021 -O -C target-cpu=native exhaustive.rs
.\exhaustive.exe | Set-Content exhaustive.csv -Encoding ascii
python -B make_certificate.py
python -B dumb_verifier.py
python -B replay.py
python -B falsify.py
tectonic paper.tex
~~~

## SHA-256 of delivered evidence

~~~text
83144d27c118217d9bca3069ae0dce1889db0d0703cb01cbf8b2dcb2f37dcacc paper.pdf
b2ab6dadaebbcdba9b8b81246c7a292e23d799f2d2347b6a8fba943306dea86c certificate.json
a5a585e6f6bfdb94262922ed97595d5511c06c3d708f829426181fa104298c1b prior_art.json
34162f7da7af4801378c23e7b0fe0305f7efafaeb7a1b3aefc76d192577a78a6 discovery.txt
98e6c69d7398f387f41a184d420b5e3488624152770310e2bfd13a3c17494eb1 exhaustive.csv
be24e5568974ac0d17a3a0d7468d078993512b4af8e152dd400523a06d0ce75f falsification.json
d91435b2f47943131e590e3a007acedc1bfc88ddd50d5667dd2858d2ebbbc219 timing.json
~~~

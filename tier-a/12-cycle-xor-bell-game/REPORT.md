# C19-08 · Dimension transitions in a two-range XOR game on a cycle

[Six-page manuscript](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Verifier](dumb_verifier.py) · [Referee reports](referee_rounds.md) · [Priority records](prior_art.json)

**Result.** On every cycle of length $n=4m\ge8$, the optimal quantum bias strictly exceeds the classical bias at every positive weight. There is one classical transition but exactly $m-1$ disjoint open intervals on which exact optimal play requires local complex dimension four. Everywhere else two suffices and is necessary. The dimension bound covers both parties, mixed states and binary POVMs in the finite tensor-product model. It is an exact statement without a noise tolerance. The topic is a two-player Bell game, separate from a census or deletion-channel problem.

## Exact formula

Pick a uniform tail $i$ and step $s=1,2$ with weights $1,w$. Bob learns the edge and Alice receives a uniform endpoint. Their answers multiply to $+1$ at the tail and $-1$ at the head. With bias equal to twice the win probability minus one, put
$$x_k=2-2\cos(2\pi k/n),\quad y_k=x_k(4-x_k),\quad a_k=x_k+x_{k+1}-4,\quad b_k=x_k x_{k+1}.$$
For $m\le k<2m$, clip $b_k/(a_k+a_k^2w^2)$ to $[x_k,x_{k+1}]$ to obtain $X_k$. Then
$$\beta_C=\frac{\max(1,1/2+w)}{1+w},\qquad
\beta_Q=\frac{\max_k(\sqrt{X_k}+w\sqrt{b_k-a_k X_k})}{2(1+w)}.$$
Dimension four occurs precisely on the union, for $m\le k\le 2m-2$, of
$$\left(\frac{\sqrt{4-x_{k+1}}}{a_k},\frac{\sqrt{4-x_k}}{a_k}\right).$$
The additional interval adjacent to zero mixes a circle with an alternating sign, giving real rank three and local dimension two. The apparent distinction between rank and local dimension is essential.

Classical sign transitions give both optimal branches. Parseval bounds the two mean squared chords by a polygon. Orthogonal circles realize its upper boundary. Tightness fixes five consecutive entries of each Gram row supported on at most four frequencies. The same interpolation extends neighboring operator anticommutators to all pairs on Schmidt support. The resulting Clifford relations prove necessity, with matching Pauli constructions.

## Evidence

* [Rust search](search.rs) and [receipt](search.txt) used rustc 1.99.0 with overflow checks and 16 threads on **8 physical cores and 16 logical processors**. A physical 16-core run was unavailable. Every 24-bit word is assigned exactly once by its low four bits in each of two spaces. At $n=24$ all 16,777,216 classical Alice assignments were tested at three weights, counted once per assignment. Maximizer counts were 2, 103,684 and 4. At $n=12$ all 16,777,216 fourth-root labelings with the third-root circle fixed and equal masses were tested. These are labeled configurations, some equivalent by symmetry. Twice the squared chord is an integer. The upper bound is $X+Y\le6$ and the optimum at $w^2=7/5$ requires the two squared chords to be constantly $5/2,7/2$. There were 16 supporting-line ties and eight optima. **33,554,432 configurations, zero violations.** The finite vector search does not exhaust unrestricted quantum strategies.
* [Independent falsifier](falsify.py) and [results](falsification.json) enumerate Bob's 65,536 assignments at $n=8$ and optimize Alice directly at five weights. Exact matrix calculations verify the 12 Alice and 24 Bob reflections on a maximally entangled four-dimensional pair at $n=12$, with squared raw score $72/5$. The full $3n$-vector SDP imposes only unit diagonal and positive semidefiniteness. SCS ran 58 solves for 56 distinct settings including endpoints at $n=8,12,16,20$. Weight one occurred twice up to rounding at 8 and 12. The maximum observed absolute bias error was $1.554\cdot10^{-8}$ against a predeclared $2\cdot10^{-6}$ tolerance. Those comparisons are numerical only.
* [Generator](make_certificate.py) emits 33 finite witnesses at $n=12$. Each row gives $j$, squared weight, squared raw score, Gram rank and the first row of $64G$. Raw score means $2(1+w)\beta_Q$. The [30-line verifier](dumb_verifier.py) checks all rows with exact rational Schur complements, the fixed supporting matrix $H=6I-L_1-L_2$, and complementary slackness. It validates a lower and upper bound for each sampled weight. The manuscript proves the general result and the dimension bound.
* [Replay harness](replay.py) and [timings](timing.json) measured **0.183852 seconds median** over 15 fresh Python 3.12.7 processes including startup. All **168 distinct mutations** failed in-process, covering input order, count, indices, weights, scores, ranks and symmetric Gram edits. Optimized Python also passed the valid certificate.
* Tectonic 0.15.0 built six pages. Fontconfig reported a missing default configuration. There were no final TeX box or reference warnings. All pages were rendered and checked with PyMuPDF. [Decision record](ledger.json) passed its structural validator.
* [Blind assessments](referee_rounds.md) by three fresh Astra High delegates gave **REVISE → ACCEPT → ACCEPT** on the proposal, paper and paper with evidence. The first report corrected a quantifier. Each point selects one weight while an interval covers a segment. The last report identified the two near-duplicates now disclosed on page 5. These are independent model sessions, not journal review.

## Priority audit

[Audit code](audit.py) and [metadata archive](prior_art.json) cover **65 Crossref and 65 DataCite searches** on 19 December 2026. All 130 final responses succeeded. Up to 25 hits per query yielded 1,920 DOI occurrences and 1,507 distinct lowercase DOI keys. Twenty-seven DataCite queries returned no hits. The final receipts record 31 HTTP 429 retries and three timeout errors. One earlier DataCite parse failed on an absent description type and was rerun after correcting the parser. There were 522 nonempty abstract snippets. The metadata includes versions and irrelevant hits. Distinct DOIs do not count distinct relevant papers.

I screened titles and available abstract text for game and Bell terms paired with cycle, chain, incidence, distance, spectral and dimension terminology, then checked targeted sources. All seven cited DOIs occur in the archive.

* The closest structural match is [Vértesi and Pál (2008)](https://doi.org/10.1103/PhysRevA.77.042106) and [their 2009 paper, Eq. 19](https://arxiv.org/pdf/0812.1572#page=5). At zero extra coefficient it sums differences over the complete graph. The present game keeps two cyclic ranges and varies their ratio.
* [Wehner](https://doi.org/10.1103/PhysRevA.73.022110) treats chained inequalities, and [Epping, Kampermann and Bruß](https://doi.org/10.1103/PhysRevLett.111.240404) study spectral tightness and dimension witnesses. [Tsirelson](https://doi.org/10.1007/BF01663472) and [Slofstra](https://doi.org/10.1063/1.3652924) establish the relevant operator and entanglement background.
* [Eriksson's Zenodo record](https://doi.org/10.5281/zenodo.25305979) describes signed-Laplacian collapse criteria and weighted chained-game transitions. This comparison relies on the repository abstract. The dimension changes studied here take place while the advantage remains strict.

The proposed contribution is the exact joint value and dimension classification for this sparse family. No matching full theorem was identified in the screening. Priority is provisional given the finite result windows, incomplete metadata and selective reading. No external submission, commit, push or paid service was used.

## Replay

Run inside this directory. The certificate, generator and mutation replay need only Python's standard library. The falsifier also uses NumPy, SymPy, CVXPY and SCS. The recorded versions include SymPy 1.14.0 and CVXPY 1.9.4.

~~~powershell
python -B dumb_verifier.py
python -B replay.py
rustc -O -C overflow-checks=yes search.rs -o search.exe
.\search.exe
python falsify.py
tectonic paper.tex
~~~

For independent regeneration, run the generator and verifier in a fresh directory. The optional live audit needs requests and an empty .build directory for fresh requests. When the archived JSON already exists, results go to prior_art_replay.json. No arXiv export or OpenAlex API was used.

### SHA-256 of delivered outputs

~~~text
bb10d3e9d618c0b8024b44095d057471721468fce0898910cd8aab81cfef461e  paper.pdf
b3ade80316cc99e832f386c283a41be0a9b9cb8d92884992c5f0271814802a80  certificate.json
1a5ca2d14cb6f6f5a5f4e048041cdbb0228cc4f3ad5c39ef04376b304f032623  prior_art.json
~~~

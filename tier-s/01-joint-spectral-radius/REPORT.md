# C11-04 | How much growth can a short periodic test miss?

**Result.** The five-page anonymous manuscript gives two sharp theorems with no known unresolved logical defects after three independent Astra High passes. It is a candidate research note. Bibliographic priority, external peer review and scientific impact remain open. No submission was made.

## Finding

Consider finite nonnegative alphabets of jointly upper triangular background letters whose union support permits at most $h$ strict moves, plus at most $r$ rank-one resets. Let $J$ be joint spectral radius, $P_N$ the best rooted spectral radius through length $N$ and $D$ the largest background diagonal. With $b=D/P_N$ and $q_L=\lfloor(L-1)/r\rfloor$, for $N\ge r(h+1)$ and $P_N>0$ the exact maximum over all such alphabets at fixed $b$ is

$$
\max J/P_N=\max_{T\ge N}\left(\prod_{L=N+1}^T \frac{bq_L}{q_L-h}\right)^{1/T}.
$$

Below that horizon no uniform factor exists. For $J>D$, the largest shortest maximizing period at fixed $\alpha=D/J$ is $r\max\{h+1,\lceil h/(1-\alpha)\rceil\}$. The results allow arbitrary dimension, with attainment in $r(h+1)$ dimensions. They do not assert optimality at each smaller fixed dimension.

The key proof step charges each positive path to the positions where its coordinate is unchanged. Deleting one such letter in the longest background interval bounds an arbitrary cycle by a shorter one. Balanced intervals on disjoint Jordan chains saturate the bound. At height two and horizon 17, with $b=1$, increasing the reset budget from one to three raises the sharp factor from $(473/60)^{1/45}$ to $(19773/25)^{1/42}$. The latter has a nine-dimensional rational witness. The 17-step test becomes uniformly exact for three resets at $b\le3/5$.

## Search and priority

The branch was perf/research-pipeline at e42752d542c4e7529b12068c4429f113d89e8d7e on entry. Prior campaign reports and the C10 topic list were checked. The tested target differs from the earlier delay and word-stability probes, matched transient peaks, finite probability and scheduling problems, and spectral expansion questions.

Crossref and DataCite returned 50 successful query responses before the first compiled search, 32 and 18 respectively. The final archive has 66 successful registry queries (33 per registry, 42 distinct strings, seven empty responses), 1,101 returned records, 635 distinct case-folded DOIs and 260 distinct DOIs with some abstract text. Each search requested up to 25 hits. The archive stores selected metadata, request URLs, UTC times and abstract excerpts up to 3,500 characters. The focused supplements include a direct DOI query suggested in round one. The count excludes any private referee exploration. No other prior-art service was used.

The closest general precedent is [Morris on rank-one matrices](https://doi.org/10.48550/arXiv.1109.4648), which already implies periodic attainment. [Liu and Xiao](https://doi.org/10.48550/arXiv.1109.1356) cover the single-background setting containing the extremizers. [Morris on quantitative approximation](https://doi.org/10.48550/arXiv.0906.0260) is relevant to the rate question. The reviewed metadata did not identify the sharp formula or waiting-time law. These registries cannot establish that the problem was previously open. Full theorem-level comparison with these works and their follow-up literature is the main outstanding publication check. All seven manuscript DOIs were matched to returned records.

## Exact evidence and limits

The autonomous investigation proposed a deletion argument and searched the corresponding candidate extremizers. Rust enumerated ordered allocations including zero gaps for heights and reset counts 1 through 4 and total lengths from the reset count to 96. All 13,877,984 allocations across 1,512 rows agreed with balanced optimal scores and predicted tie counts. The search discovered the finite optimizing periods. It did not enumerate all real matrices. The analytic argument supplies the upper bound for every alphabet and horizon. This is a mathematical proof with finite machine checks, not a formal proof-assistant derivation.

On this Windows 11 i7-11800H, rustc 1.99.0 with -C target-cpu=native -O used 16 workers on eight physical cores and 16 logical processors. The first build took 1.216 s and the Rust search 0.411 s. The Python driver checks counts and scores and compares roots by exact powering. The certificate builder selects rational normalizers and supporting inequalities from the search. No LP relaxation or numerical eigenvalue calculation is used.

The 45-line independent standard-library checker reconstructs all 15 cases without the Rust output or generator. It computes endpoint entries by matrix recurrence and uses exact max-product convolution over gaps. Adjacent multipliers bound all untested lengths by Section 2. It compares canonical JSON bytes, so even reformatting is rejected. This is intentional. There are no additional LP duals or inductive base cases. The general lemmas are proved in the paper.

The target was below one second per fresh process, with two seconds the hard ceiling. Python 3.12.7 passed nine of nine starts, including launch, file read and exit. Median 397.775 ms, range 285.946 to 544.103 ms. OS caches may be warm, with no frequency or affinity pinning. All 14 malformed or altered files were rejected under optimized Python. See timing.json. No claim of a speedup or portable wall-clock guarantee.

## Reproduce in this directory

Run the following commands in order on Windows with Python and Rust installed. The packaged certificate needs only the first command.

~~~powershell
python dumb_verifier.py
python discover.py
python auto_certifier.py
python replay.py
python typeset.py
tectonic paper.tex
~~~

The existing prior_art.json is sufficient for typesetting. The optional prior_art.py uses requests and fills missing registry responses. For a fresh search run a copy of that script in an empty directory. The included paper.tex also builds independently of Python and the metadata. Tectonic 0.15.0 compiled the final PDF using cached TeX resources after fetching a missing math font. A fontconfig configuration warning remained, with no missing characters, undefined references or overfull boxes in the final TeX log. PDF text extraction confirmed five pages, seven DOI links and the final formula. The author field is anonymous pending attribution.

See referee_rounds.md for the three reviews and repairs. No live research records or other wave files were edited.

## SHA-256 of delivered evidence

~~~text
4472f735076f58f556ce3b5cc0593c4881e29cff13240dbe54ee49b10b01fd31  search.csv
c726c5d167054c0d34b0c164bf71ea430700088aba81bb709f5d46f813578e24  certificate.json
6caa241a09a6fc9fd9f609fb13f5b03ae938eb66982eb081cc5832d85d10dc17  paper.pdf
2ac85ed46cf0dabae5e47653d1ba604cc5e91db60a66729126381b7d0197c8b1  prior_art.json
50d4ee1022d019e98d0c9a6c6a37321b82cd056e0b0df45270a6aeffd24cb1b1  timing.json
~~~

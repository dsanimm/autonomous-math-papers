# C16-01 | Sharp load radii for closing a Kuramoto path

[Six-page manuscript](paper.pdf) · [LaTeX](paper.tex) · [Model referee record](referee_rounds.md) · [Proof instances](certificate.json) · [Checker](dumb_verifier.py)

**A six-edge path is the hardest length to close** if we require at least one strictly cohesive equilibrium, for every fixed closing weight $b\ge1$. The worst load at unit closing weight is $0.7079199931\ldots$, excluded at equality. Uniformly over all finite $b\ge1$ and all lengths the sharp inclusive load is $1-\eta=0.6728725615\ldots$, where $16\eta^4-8\eta^2-\eta+1=0$ and $0<\eta<1/2$. Equality works in the uniform statement because the limiting weight is infinite.

## The result

A unit-weight path with $m\ge2$ edges carries signed flows $f_i$ with $|f_i|\le r<1$. Fix the nodal injections at the oriented path divergence and close the path with one edge of weight $b\ge1$. Count equilibria modulo common rotation with every principal difference strictly inside $(-\pi/2,\pi/2)$. Their relative-phase linearizations are exponentially stable. The result leaves open other stable solutions, basins and post-switch trajectories.

For every integer $p\ge1$ and $m\ge6p$ set $q=m-2$, $\delta=0$ for even $p$ and $\delta=\pi$ for odd $p$. Write $B(h)=p\pi-\arccos(1-2h)-\arcsin(h/b)$. Every profile retains at least $p$ windings exactly when $r<1-h_*$, where $h_*$ is the unique root in $(0,1)$ with $B\ge0$ of

$$h_*=\cos(\delta/q)\sin(B(h_*)/q).$$

At equality, all failures have opposite extremes $\pm(1-h_*)$ and $q$ copies of $\sin(\delta/q)\cos(B(h_*)/q)$, up to order and sign. They retain exactly $p-1$ windings. For $p=1$ and $3\le m\le5$ the root instead obeys $(m-1)\arcsin(1-2h_*)=\pi/2+\arcsin(h_*/b)$, with one opposite edge among equal-magnitude flows. Two edges always succeed. The paper makes no claim for $p>1$ with $m<6p$ or for $b<1$.

The proof uses the known monotone winding interval. A deficient interval has to fit between two lattice points $p$ steps apart. Its length forces distinct path extrema. Removing those edges leaves a strictly convex map between the lower and upper endpoint angles. Jensen's inequality forces a common residual flow at equality. The closest permissible lattice center is zero or $\pi$, which explains the parity effect. The displayed profile attains the bound and remains in every larger box.

## Evidence and qualifications

* [Rust 1.99.0 search](search.rs) used 16 workers on 16 logical processors. [Six ordered grids](search.csv) give **465,807,844** distinct labeled configurations. Of these 517,092 are strictly below the relevant first failure and 621,146 are deficient. No deficient configuration was below its bound. The grids were chosen using the candidate law to target the boundary. The search is exhaustive over those alphabets. Permutations do not change the winding count. The largest grid accounts for 387,420,489 ordered cases and only 190 multisets.
* [Independent numerical attack](falsify.py) rebuilt offsets from nodal injections and used atan2 at 80 decimal digits. [Results](falsification.json) cover all **22,979** multisets, 42 boundary solves and 600 adversarial checks. Radial perturbations of $10^{-36}$, split and single-coordinate perturbations of $10^{-25}$ and $10^{-6}$, and constant profiles gave zero violations. Initially a symmetric split of $10^{-36}$ had a quadratic effect smaller than the $10^{-65}$ endpoint tolerance. It was unresolved at that tolerance. The reported split test uses the larger perturbations to resolve this difference.
* Rust uses a $10^{-11}$-turn endpoint tolerance. A separate [integer classification](grid_check.py) uses the checker's arcsine enclosures and exact multiples of $\pi/6$. [Every grid endpoint](grid_check.json) was resolved. Exactly 120 labeled ties arise from permutations and sign reversals of $(-1/2,-1/2,-1/2,0,0,1/2)$. All minima and deficiency totals agree.
* The **38-line standard-library verifier** checks 42 strict rational brackets for $h_*$ of width $1/(10^{12}+1)$ with directed integer bounds. The odd denominator keeps $1/8$ inside a bracket. [Generation](make_certificate.py) uses floating point only to propose these intervals. The proof of the infinite family is analytic and has no proof-assistant formalization. [Fresh-process replay](replay.py) on Python 3.12.7 gave a [median 0.14747 s](timing.json) over 15 launches including startup, maximum 0.16750 s. All **49/49** distinct mutations failed, including 42 adjacent-bracket replacements.
* [Blind Astra High reports](referee_rounds.md) were **ACCEPT → MINOR → MINOR**, followed by **ACCEPT** on an extra independent blind recheck. The first assessment covered the proof outline. Round 2 prompted explicit alphabets and exact tie classification. Round 3 caught reversed cosine rounding in a denominator. Correcting it left every bracket unchanged. The revised checker, grid tests and mutation suite passed before the separate recheck. This used four ephemeral CLI sessions in total. These are same-model assessments, not journal acceptance. [Runner](referee.py) records the brief and invocation.
* Tectonic 0.15.0 produced six visually checked pages. Fontconfig reported a missing default configuration. The initial TeX pass warned about a box before references were resolved. The final log had no overfull boxes, missing glyphs or unresolved references.

## Priority and disjointness

The [registry archive](prior_art.json) contains 112 successful live requests on 19 December 2026, 57 Crossref and 55 DataCite, with 102 nonempty responses and 2,006 returned records. Its deduplicated index has **1,382** lowercased DOIs including all seven cited in the paper. [Collector](prior_art.py) stores query URLs, times, retry messages, DOI, selected metadata and up to 3,500 abstract characters. There were 22 HTTP 429 responses before successful retries. Searches include targeted title and DOI lookups. Results contain unrelated matches and overlapping versions. No OpenAlex or arXiv export API calls were used.

* [Ottino-Löffler and Strogatz](https://arxiv.org/pdf/1610.00296) compare the same chain and ring geometries, including a locking-threshold ratio bound and recovery at large size. This is the closest topology comparison. Our box guarantee counts all strict windings at finite size and does not require monotonicity along individual rays.
* [Manik, Timme and Witthaut](https://grk2767.tu-dresden.de/files/user/chair_nd/CFND_Publications/Manik_Chaos_2017.pdf) give the winding interval and multiplicity bounds. Their Eq. (104) implies a sufficient $r<1-2\pi/13$ at $m=12,b=1$. The sharp two-state boundary here is $0.572576\ldots$. [Ochab and Góra](https://doi.org/10.48550/arXiv.0909.0043) and [Delabays et al.](https://doi.org/10.1063/1.4943296) precede the ring-winding analysis. We claim no priority for the counting method.
* [Witthaut and Timme](https://doi.org/10.1088/1367-2630/14/8/083036) describe the oscillator Braess phenomenon. [Coletta and Jacquod](https://arxiv.org/pdf/1505.07998) analyze perturbative additions to a chain with one source. [Arches et al.](https://arxiv.org/pdf/2608.03594) derive a local sensitivity predictor and test finite additions. The proposed contribution is the joint optimization over all signed path flows, the equality profiles and the six-edge worst case. Metadata and selected full texts cannot establish priority. Full-text priority remains provisional.

The requested C9, C11, C13, C14 and C15 paper collections were checked, including the C15 frontier and certificate groups. Their topics include transient peaks, delay stability, switched resets, discrete optimization, geometry, online algorithms, graph spectra, coding and grid counts. None uses this Kuramoto closure problem. The starting example was the unpapered C12 S1 five-node obstruction. No source material from those packages was changed.

## Local replay

Run in this directory with Python, mpmath, rustc and Tectonic. The collector uses requests and reuses successful entries. Run it in a separate empty directory to obtain a fresh snapshot. The reviewer requires the existing Codex login. The scoped [ledger](ledger.json) records the tested claims.

~~~powershell
New-Item -ItemType Directory -Force .build
rustc --edition 2021 -O search.rs -o .build/search.exe
.\.build\search.exe | Set-Content -Encoding ascii search.csv
python -B make_certificate.py
python -B dumb_verifier.py
python -B grid_check.py
python -B falsify.py
python -B replay.py
tectonic paper.tex
~~~

Work stayed in this package on perf/research-pipeline at base e42752d542c4e7529b12068c4429f113d89e8d7e. No live pipeline edits, idea database changes, commits, pushes, paid API purchases or external submissions.

## Final evidence SHA-256

~~~text
5948b7320582189aeed947391fd6d7d1e470d8cb8589ea64a3dd3d5468f9c8cf paper.pdf
5ef7e4c438f8bebb07f72b8b64e7072b4d22178d5b2ca0be9175ae0218d1de8f certificate.json
a02ea6a3c80a76b26cb24bdfec11a71579d6967edf7ee845c87e36f7ea80f9e9 search.csv
db765a47c9b8020ba8540b6cb061ae65299f49a588a8c2fc759e3defe0d021b5 grid_check.json
878d38ce6e684d05402c8385e4a1d1a7b0d3d5f61f957180b6e7ed5af9dfc478 falsification.json
37abf99c3a87ba2fb5792030ed0e0a6b281995fe8cf03d185b17bd8c7ba0b4ad timing.json
98e9c2901006315bedb7d424d552bd88aa38d270d47068df169083b27d2224e3 prior_art.json
~~~

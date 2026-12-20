# C14-03 | Quantized departure ranks in online load balancing

The anonymous five-page note [paper.pdf](paper.pdf) gives a finite minimax characterization and a sharp asymptotic capacity law. The source files are [paper.md](paper.md) and [paper.tex](paper.tex). No external submission was made. The authorship line awaits attribution.

## Mathematical results

In each of $n$ rounds, one divisible unit must be assigned before the next machine leaves. The $k$ advice labels encode consecutive intervals of departure ranks, with truthful membership announced before play. Their lengths are fixed before the adversary selects the permutation. The competitive ratio equals the maximum load because offline achieves one.

For any capacity $c\ge1$, prepend a bucket of size $b$ to a suffix that can absorb $x$ extra units. Its new allowance is $b(c-H_b+H_t-1+x/t)$ with $t=\min(b,1+\lfloor x\rfloor)$. Starting at zero, all allowances must be nonnegative. Keeping only the best allowance per suffix length and population gives an exact $O(kn^2)$ decision procedure. This holds for every $1\le k\le n$, including randomized schedulers against oblivious permutations. For $n\ge2$, $C_{n,n-1}=1+1/(2(n-1))$ and only the initial pair attains it.

With capacity $c>1$ fixed, the largest feasible size satisfies $N_k(c)=AL e^{(c-1)k}+O_c(e^{(c-1)k/2})$, with explicit convergent recursions for $A,L>0$ in Theorem 3. Equal sizes give only $k\max\{b:H_b\le c\}$. The comparison holds at equal numbers of rank intervals. The bit costs may differ. For $n=24,k=4$ the optimum $98638663/61261200$ uses $(17,4,2,1)$ against $49/20$ for equal sizes.

## Evidence and priority

The checkout was on perf/research-pipeline at e42752d542c4e7529b12068c4429f113d89e8d7e. The topic is disjoint from the earlier two-machine scheduling, sale-price ski rental, finite observation ordering, secretary cutoff, online bidding and spectral-radius problems. A preliminary ski-rental query batch was abandoned after identifying w07. Its partial log and script in .build are excluded from the counts. A local write error interrupted that log. The final-topic queries were collected separately and consolidated after verifying coverage.

The [registry archive](prior_art.json) contains 97 distinct registry/query pairs. Of those, 95 succeeded across 65 distinct strings, with 46 Crossref and 49 DataCite successes, 21 empty responses, 1,348 returned records, 898 distinct case-folded DOIs and 327 distinct DOIs with abstract text. One Crossref rate limit and one DataCite timeout are retained. Success 50 was recorded at 11:08:17 UTC on 2026-12-19. There were 55 successes before the Rust source was created at 11:08:40 UTC. Parallel query batches continued after that point. Searches were limited to the first 25 results per request, with abstract excerpts up to 3,500 characters. [prior_art.py](prior_art.py) reproduces the query set when run in a fresh folder with requests installed.

The closest information model was [Aamand, Chen and Indyk](https://doi.org/10.48550/arxiv.2110.11439). A deletion rank equals an offline degree. Their abstract discusses predicted degrees under stochastic assumptions. Here the true degree lies in an announced interval and the within-interval permutation is adversarial. The records for [fractional hierarchical scheduling](https://doi.org/10.1016/j.cor.2019.104778) and [unit restricted assignment](https://doi.org/10.1007/s00224-021-10037-w) lacked abstracts. The metadata did not disclose the same threshold or optimized growth law. Full theorem-level priority remains open. All six cited titles matched registry records and all six DOI strings were recovered from the compiled PDF.

## Search and replay

Rust 1.99.0 enumerated 16,777,215 compositions through 24 machines in 1.146 seconds of internal elapsed time on one run, excluding compilation. The host i7-11800H exposes eight physical cores and sixteen logical processors. The search used sixteen worker threads. The timing is descriptive. Each bit in the mask after position $i$ records a cut after machine $i+1$ for zero-based $i$. The search uses floating point. [exact.py](exact.py) reconstructed feasible rational primal and dual rows for all 300 winning candidates, checked equality, and excluded strictly better designs by exact dynamic programming. The standalone [certificate](certificate.json) retains the three examples at $n=24$ and $k=3,4,8$. The proofs establish the infinite families. This is not a proof-assistant formalization.

The [34-line checker](dumb_verifier.py) requires only Python's standard library. Nine isolated fresh starts of Python 3.12.7 with optimization enabled passed in 92.104 to 125.230 ms, median 110.951 ms, including interpreter startup, parsing and exit. The ceiling was two seconds. All 18 altered files were rejected, including opposite $10^{-20}$ changes to each capacity, probability-preserving price and allocation changes, shifted boundaries and missing rows. See [timing.json](timing.json). The checker and constructor share the mathematical recurrence. See [referee_rounds.md](referee_rounds.md) for the independent enumeration and review limits.

Run from this folder in PowerShell. The first line alone replays the standalone certificate.

~~~powershell
python -I -S -B -O dumb_verifier.py certificate.json
rustc -C target-cpu=native -O search.rs
.\search.exe | Set-Content search.csv -Encoding ascii
python exact.py
python replay.py
python typeset.py
tectonic paper.tex
~~~

The build used the existing Tectonic executable with a local cache copy. Missing math fonts were fetched after a cached-only attempt. A fontconfig warning remained. The final TeX log had no missing characters, undefined citations or overfull boxes.

## Evidence digests

SHA-256 values for the delivered run follow. Timing will change on replay.

~~~
7c96a82b531066955368bfc52090e6fd932db8002fb7f214dbbc2b22b21b5928  search.csv
efa76976afef47482edac8cc3eb801c3e3551a006f7ee637b8da8e387dabdfbb  prior_art.json
0e62d7f5bf9c2b4eddbbbf2148415b27f15087ae7acbcc2f4fab22c6ff997402  certificate.json
f4c906962f808ff0c50adf0fd325283e27cbcb63ca63c0c535fc1e3770a574c2  paper.pdf
c31c94294fc2f36b7396776dd3c8e9bb744186f8699184a93dfc9847a5de713b  timing.json
~~~

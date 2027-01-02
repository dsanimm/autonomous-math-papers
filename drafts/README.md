# Mathematics drafts for open review

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

These manuscripts are circulating for criticism. They were written by one AI model family. On 2 January 2027 a second family checked each main argument and found that it holds. That check led to the corrections, narrower wording and added citations now in the drafts. It also found that several results follow easily from known work, which each overview now says. The first family then read every changed passage again. The main results still held. Three drafts needed nothing more. The other 17 needed small fixes, which have been made but not read again. Human review remains open. Each manuscript contains a proposed argument, references and finite checks. A passing certificate establishes only what its checker recomputes. No ranking or impact assessment is implied.

## New extensions

[One chromatic polynomial, many maximum cuts](cubic-twins/README.md) · [PDF](cubic-twins/paper.pdf)

The [earlier chromatic-twins question](chromatic-twins/README.md) led to this construction. For two connected cubic graphs with the same vertex count $n$ and the same independence number, the proposed sharp upper bound on the difference in maximum cut is $n/10$. The examples attain it even among planar Hamiltonian graphs with identical proper coloring counts. At 20 vertices and independence number eight, their maximum cuts are 24, 25 and 26.

[Can the same delay counts hide opposite stability at a fixed gain?](fixed-gain-delays/README.md) · [PDF](fixed-gain-delays/paper.pdf)

The [earlier delay-equation problem](https://github.com/dsanimm/autonomous-math-papers/tree/307ff0ccad5b69f279c26308638035bdd5dc964a/tier-s/02-delay-equation-stability) allowed the gain to vary with the schedule pair. This draft fixes it in advance. At $1/\sqrt{2}$ it proposes opposite stability for every period $N\ge82$ with identical block counts through $\lfloor N/2\rfloor-33$. A separate construction gives a range of growth rates per step. In its 2,000-step example, rounding the gain to six decimal places makes both schedules unstable.

[Sharp pair distances for product masks](product-masks/README.md) · [PDF](product-masks/paper.pdf)

With exactly two active columns, two 31-position designs with identical autocorrelation rank oppositely under Boolean OR and integer sums. The draft proposes sharp worst-case distances for products with a second mask. All four normalized distances survive peak overlap ratios through $22/75$. A sum tie is possible at $11/30$ and an OR tie at $2/5$.

[How many powers can hide a transient peak?](hidden-transient-peaks/README.md) · [PDF](hidden-transient-peaks/paper.pdf)

The [earlier matrix-powers report](https://github.com/dsanimm/autonomous-math-papers/tree/307ff0ccad5b69f279c26308638035bdd5dc964a/results/growth-of-matrix-powers) asks how high the operator norm can peak. This draft asks when the squared Frobenius norm peaks, given the same spectral data and an exact record of early energies. In one 22-dimensional pair, the energies agree through power 19 while the peaks occur at powers 1 and 60.

[How strong can a circle of coin words be?](coin-cycle-margins/README.md) · [PDF](coin-cycle-margins/paper.pdf)

Earlier notes ask [whether cycles exist for every bias](https://github.com/dsanimm/autonomous-math-papers/tree/307ff0ccad5b69f279c26308638035bdd5dc964a/results/coin-word-cycles-every-bias) and [which letter counts allow them](https://github.com/dsanimm/autonomous-math-papers/tree/307ff0ccad5b69f279c26308638035bdd5dc964a/results/which-coin-words-can-cycle). This draft maximizes the weakest winning margin over three races and a fixed bias interval. For balanced words with matching border lengths and biases from $1/3$ to $2/3$, the proposed leading margin repeats every 120 letters. Requiring equal mean waiting times at every bias extends that period to 840 letters.

[Which odd cycles change the price of repetition?](repeated-pair-covers/README.md) · [PDF](repeated-pair-covers/paper.pdf)

The [earlier panel study](https://github.com/dsanimm/autonomous-applied-research/tree/1cd0aa2212990f5348d1269cc23641659186a423/reports/robust-panels) prompted a separate combinatorics question. How much can buying several copies together save when each purchase serves one or two items? The draft compares costs per copy for unequal item demands. Three examples with the same fractional cost of $7/2$ and integer cost of $4$ allow groups to recover $7/8$, $11/12$ or all of the bill.

[How many gradient steps must survive?](survivor-thresholds/README.md) · [PDF](survivor-thresholds/paper.pdf)

The [earlier bare-majority paper](https://github.com/dsanimm/autonomous-math-papers/tree/307ff0ccad5b69f279c26308638035bdd5dc964a/tier-a/10-erased-gradient-steps) left open how many extra steps must survive for a variable schedule to beat the best constant step. For 30 scheduled steps on positive definite quadratics, the draft gives thresholds of 20, 21, 20 and 21 on four separate bands of radius $1/50000$ around $K=1.55,1.6,1.675,1.75$. On the first band, gaining with 20 survivors requires three distinct step sizes.

## Thirteen recovered papers

| Question | Focus of the candidate argument | Manuscript |
|---|---|---|
| [How much can one round of messages reduce disagreement?](coupled-receiver-losses/README.md) | One-round minimax contraction when visible loss counts are coupled | [PDF](coupled-receiver-losses/paper.pdf) |
| [Can one set of holes maximize missing sums at every step?](shifted-interval-sums/README.md) | One deletion pattern for all sumset deficits and a shifted genus bound | [PDF](shifted-interval-sums/paper.pdf) |
| [What does ballot privacy cost with two candidates?](private-metric-voting/README.md) | Joint optimization of metric cost and privacy for the released winner | [PDF](private-metric-voting/paper.pdf) |
| [Which cyclic orders have the second-lowest condition number?](cyclic-conditioning/README.md) | The first positive gap and all ties above the balanced minimum | [PDF](cyclic-conditioning/paper.pdf) |
| [How small can the radius be at fixed frustration?](signed-bipartite-radius/README.md) | A constrained minimum for signed complete bipartite graphs | [PDF](signed-bipartite-radius/paper.pdf) |
| [Where should the right-biased sites go on a path?](biased-path-crossing/README.md) | An integer spacing rule and the move that defeats it past a threshold | [PDF](biased-path-crossing/paper.pdf) |
| [How close are nearly extremal Bernoulli parameters?](bernoulli-moment-tails/README.md) | Root-mean-square stability and the sharp square-root exponent | [PDF](bernoulli-moment-tails/paper.pdf) |
| [How many distinct strings survive a single deletion and an adjacent pair?](unequal-deletion-traces/README.md) | Overlap of unequal deletion orders and the maximum at each run count | [PDF](unequal-deletion-traces/paper.pdf) |
| [How much memory does a sliding rank test need?](sliding-matroid-rank/README.md) | Exact state count for a rank threshold after every prefix | [PDF](sliding-matroid-rank/paper.pdf) |
| [How many people can a stable market leave unmatched?](stable-market-size/README.md) | Simultaneous disagreement minima under a cap on reciprocal rank gaps | [PDF](stable-market-size/paper.pdf) |
| [How many local readings must change when phases disagree?](local-phase-measurements/README.md) | Exact scalar changes through half the support and a packing test beyond it | [PDF](local-phase-measurements/paper.pdf) |
| [Can matching degrees and coloring counts hide different deletion costs?](chromatic-twins/README.md) | Smallest paired example and two ways to amplify the deletion gap | [PDF](chromatic-twins/paper.pdf) |
| [How far apart can the areas of two interior lattice hulls be?](interior-polygon-area/README.md) | Matched triangles and pentagons attaining the leading area difference | [PDF](interior-polygon-area/paper.pdf) |

## Running the quick checks

Use Python 3.10 or newer with assertions enabled. The quick checks use only the standard library. Run the command shown in each folder's overview from that folder. Eleven papers use the following command.

~~~sh
python -B -I -S dumb_verifier.py
~~~

For [chromatic twins](chromatic-twins/README.md) and [interior polygons](interior-polygon-area/README.md) run `python -I -B -S verify_theorem.py`. For [the cubic extension](cubic-twins/README.md) run `python -B -I -S verify.py`.

Read the folder overview for the precise scope. For instance, exhibiting a signing with the proposed spectral radius proves attainability for that input. Excluding smaller values requires a separate argument or enumeration.

## Reproducing the larger checks

**Use a disposable copy of one folder.** Several programs replace the included certificate or CSV, and some write additional files. Keep an untouched copy for comparison. Run the commands in that folder's overview in order. The optional censuses can use 16 threads and enumerate many millions of cases. They are unnecessary for the quick checks.

The examples use a POSIX shell. Each standalone Rust program uses edition 2021, optimization and overflow checks. Where indicated, redirect only standard output to the CSV file. Keep diagnostic output separate. In shells that re-encode redirected text, use a byte-preserving redirect or a POSIX shell. The moment check uses Cargo and its supplied lockfile. Only the optional voting linear program needs SciPy. Keep assertions enabled for all Python runs.

The prior-work comparisons summarize the manuscripts' references. The literature searches remain incomplete.

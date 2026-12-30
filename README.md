<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" alt="Autonomous mathematics: 12 papers and 16 confirmed results"></picture>

Mathematics found and checked by AI models working on their own: **12 full papers** with PDFs, and **16 newer results** from December 2026, plus **[8 reviewed research notes](#research-notes)**. Every item has a plain-language page with a figure and a script that checks it.

**Jump to:** [Research notes](#research-notes) · [Highlights](#highlights) · [The 12 papers](#the-12-papers) · [Newer results](#all-results) · [How they were checked](#how-the-results-were-checked) · [Limits](#before-you-rely-on-a-result) · [Results in other fields](https://github.com/dsanimm/autonomous-applied-research)

<a id="research-notes"></a>

## Research notes

These eight notes include proofs, portable checks and summaries of independent AI reviews. Priority remains open. The original cohorts and scores below and in the banner are unchanged. Seven notes include a PDF and its LaTeX source.

| Note | What it shows | Manuscript |
|---|---|---|
| [One depth bound for every Stokes instability band](notes/stokes-common-depth/README.md) | At finite depth ≥ 1.9854 each band opens for sufficiently small amplitude. The amplitude bound can depend on the band and depth. | [PDF](notes/stokes-common-depth/paper.pdf) · [LaTeX](notes/stokes-common-depth/paper.tex) |
| [Which vertices leave a perfect matching?](notes/cubic-graph-matchings/README.md) | One maximum matching and at most two repairs per deletion suffice in a cubic graph. There is a faster arithmetic bound for bridgeless planar graphs. | [PDF](notes/cubic-graph-matchings/paper.pdf) · [LaTeX](notes/cubic-graph-matchings/paper.tex) |
| [How joining two orders can raise dimension](notes/order-dimension/README.md) | Two dimension-two pieces can yield arbitrarily high dimension. The sharp shared-point count requires single-target routing. | [PDF](notes/order-dimension/paper.pdf) · [LaTeX](notes/order-dimension/paper.tex) |
| [The same steps can decay or grow](notes/douglas-rachford-steps/README.md) | A Douglas–Rachford method can grow under longer cycles even with arbitrarily tight bounds on successive step ratios. | [Proof](notes/douglas-rachford-steps/proof.md) |
| [When adaptive batching raises regret](notes/adaptive-batches/README.md) | With a delay budget of three, choosing batches in response to past labels first raises worst-case regret at ten rounds. | [PDF](notes/adaptive-batches/paper.pdf) · [LaTeX](notes/adaptive-batches/paper.tex) |
| [Saving a mark for the last arrival](notes/weighted-last-arrival/README.md) | With at most K arrivals and K − 1 marks, time barriers describe all attainable conditional loss bounds. | [PDF](notes/weighted-last-arrival/paper.pdf) · [LaTeX](notes/weighted-last-arrival/paper.tex) |
| [Unequal paths can give more small cuts](notes/near-minimum-cuts/README.md) | For seven vertices and three disjoint terminal paths, lengths 2, 2, 4 beat lengths 2, 3, 3. | [PDF](notes/near-minimum-cuts/paper.pdf) · [LaTeX](notes/near-minimum-cuts/paper.tex) |
| [How many machines can sustain a bad equilibrium?](notes/unit-graph-balancing/README.md) | A makespan ratio above two first appears at 14 machines in a simple graph and at 16 in a forest. | [PDF](notes/unit-graph-balancing/paper.pdf) · [LaTeX](notes/unit-graph-balancing/paper.tex) |

## Highlights

<table>
<tr>
<td width="50%" valign="top"><a href="tier-s/02-delay-equation-stability/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="tier-s/02-delay-equation-stability/figure-dark.svg"><img src="tier-s/02-delay-equation-stability/figure-light.svg" alt="Same local patterns, opposite stability"></picture></a><br><b><a href="tier-s/02-delay-equation-stability/README.md">Same local patterns, opposite stability</a></b><br>Counting short patterns can never decide whether a repeating delay schedule is stable.</td>
<td width="50%" valign="top"><a href="tier-s/05-periodic-media-trace-twins/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="tier-s/05-periodic-media-trace-twins/figure-dark.svg"><img src="tier-s/05-periodic-media-trace-twins/figure-light.svg" alt="Different layer stacks, same dispersion relation"></picture></a><br><b><a href="tier-s/05-periodic-media-trace-twins/README.md">Different layer stacks, same dispersion relation</a></b><br>With six copies of one material, different periodic stacks can have exactly the same dispersion relation.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="results/growth-of-matrix-powers/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="results/growth-of-matrix-powers/figure-dark.svg"><img src="results/growth-of-matrix-powers/figure-light.svg" alt="Growth of matrix powers"></picture></a><br><b><a href="results/growth-of-matrix-powers/README.md">Growth of matrix powers</a></b><br>Matrices with the same eigenvalues and singular values peak at similar heights up to 3×3, but can differ without limit from 4×4.</td>
<td width="50%" valign="top"><a href="results/coin-word-cycles-every-bias/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="results/coin-word-cycles-every-bias/figure-dark.svg"><img src="results/coin-word-cycles-every-bias/figure-light.svg" alt="Coin patterns that beat each other in a circle"></picture></a><br><b><a href="results/coin-word-cycles-every-bias/README.md">Coin patterns that beat each other in a circle</a></b><br>From length 5, three fixed patterns can beat each other in a circle whatever the coin's bias.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="tier-s/06-monochromatic-rectangles/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="tier-s/06-monochromatic-rectangles/figure-dark.svg"><img src="tier-s/06-monochromatic-rectangles/figure-light.svg" alt="The fewest one-colour rectangles"></picture></a><br><b><a href="tier-s/06-monochromatic-rectangles/README.md">The fewest one-colour rectangles</a></b><br>An exact count for two-coloured grids, and one colouring that is best for many costs at once.</td>
<td width="50%" valign="top"><a href="tier-a/12-cycle-xor-bell-game/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="tier-a/12-cycle-xor-bell-game/figure-dark.svg"><img src="tier-a/12-cycle-xor-bell-game/figure-light.svg" alt="A game that needs bigger quantum systems"></picture></a><br><b><a href="tier-a/12-cycle-xor-bell-game/README.md">A game that needs bigger quantum systems</a></b><br>The size of the quantum system needed goes up and down as one weight changes.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="results/short-pinwheel-schedules/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="results/short-pinwheel-schedules/figure-dark.svg"><img src="results/short-pinwheel-schedules/figure-light.svg" alt="Short schedules for pinwheel problems"></picture></a><br><b><a href="results/short-pinwheel-schedules/README.md">Short schedules for pinwheel problems</a></b><br>Up to density 5/6 there are repeating schedules whose length grows only in line with the number of tasks.</td>
<td width="50%" valign="top"><a href="results/designs-imitating-random-sampling/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="results/designs-imitating-random-sampling/figure-dark.svg"><img src="results/designs-imitating-random-sampling/figure-light.svg" alt="Designs that imitate simple random sampling"></picture></a><br><b><a href="results/designs-imitating-random-sampling/README.md">Designs that imitate simple random sampling</a></b><br>Matching simple random sampling to any fixed order does not force a normal total.</td>
</tr>
</table>

## The 12 papers

Full manuscripts with proofs. The score is an internal rating by AI models out of 10. Papers marked ✓ were also confirmed from first principles by a second model family ([report](docs/RECOVERY_WAVE1_REPORT.md)).

### Dynamics and waves

| Paper | What it shows | Score | Second family | PDF |
|---|---|:---:|:---:|:---:|
| [**How much a short growth test can miss**](tier-s/01-joint-spectral-radius/README.md) | The exact worst-case error when a switching system is tested only up to a fixed length. | 8.9 | – | [PDF](tier-s/01-joint-spectral-radius/paper.pdf) |
| [**Same local patterns, opposite stability**](tier-s/02-delay-equation-stability/README.md) | Counting short patterns can never decide whether a repeating delay schedule is stable. | 8.8 | – | [PDF](tier-s/02-delay-equation-stability/paper.pdf) |
| [**Different layer stacks, same dispersion relation**](tier-s/05-periodic-media-trace-twins/README.md) | With six copies of one material, different periodic stacks can have exactly the same dispersion relation. | 8.5 | – | [PDF](tier-s/05-periodic-media-trace-twins/paper.pdf) |
| [**Closing a chain of oscillators into a ring**](tier-a/08-kuramoto-path-closure/README.md) | The exact load at which adding a link can destroy synchrony. | 8.2 | ✓ | [PDF](tier-a/08-kuramoto-path-closure/paper.pdf) |

### Combinatorics and probability

| Paper | What it shows | Score | Second family | PDF |
|---|---|:---:|:---:|:---:|
| [**The fewest one-colour rectangles**](tier-s/06-monochromatic-rectangles/README.md) | An exact count for two-coloured grids, and one colouring that is best for many costs at once. | 8.4 | – | [PDF](tier-s/06-monochromatic-rectangles/paper.pdf) |
| [**How good can the k-th best outcome be?**](tier-a/07-martingale-extreme-ranks/README.md) | The exact long-run gap between the squares of the best and the k-th best payoff. | 8.3 | – | [PDF](tier-a/07-martingale-extreme-ranks/paper.pdf) |
| [**When telling the truth wastes privacy**](tier-a/11-approximate-local-dp/README.md) | The best way to spend a small privacy allowance is not always to reveal the input now and then. | – | ✓ | [PDF](tier-a/11-approximate-local-dp/paper.pdf) |
| [**A game that needs bigger quantum systems**](tier-a/12-cycle-xor-bell-game/README.md) | The size of the quantum system needed goes up and down as one weight changes. | – | ✓ | [PDF](tier-a/12-cycle-xor-bell-game/paper.pdf) |

### Approximation and optimisation

| Paper | What it shows | Score | Second family | PDF |
|---|---|:---:|:---:|:---:|
| [**The exact positivity limit at one setting**](tier-s/04-order-three-positivity/README.md) | An exact optimum, about 16.91836, for a family of time-stepping formulas. | 8.6 | – | [PDF](tier-s/04-order-three-positivity/paper.pdf) |
| [**Heavy-ball optimisation that never settles**](tier-a/09-heavy-ball-period-three/README.md) | One simple function on which the method keeps circling through three points. | 8.0 | – | [PDF](tier-a/09-heavy-ball-period-three/paper.pdf) |
| [**Planned steps when almost half are lost**](tier-a/10-erased-gradient-steps/README.md) | When varying the step size helps, if an adversary may erase almost half the steps. | – | ✓ | [PDF](tier-a/10-erased-gradient-steps/paper.pdf) |

### Scheduling and allocation

| Paper | What it shows | Score | Second family | PDF |
|---|---|:---:|:---:|:---:|
| [**Coarse advance notice, used well**](tier-s/03-quantized-departure-ranks/README.md) | Where you draw the group boundaries matters exponentially. | 8.7 | – | [PDF](tier-s/03-quantized-departure-ranks/paper.pdf) |

A longer guide to all 12 is in [docs/PAPERS_GUIDE.md](docs/PAPERS_GUIDE.md).

<a id="all-results"></a>

## Newer results (December 2026)

Shorter results, each with an exact statement, a proof, a checking script and the report of an outside check. Ordered by impact within each field.

### Optimisation

| Result | What was found | Impact |
|---|---|:---:|
| [**Gradient descent with delayed gradients**](results/delayed-gradient-descent/README.md) | The exact step-size limit for quadratics also holds for smooth non-convex functions. | 5.5 |
| [**One gradient step under the PL condition**](results/one-gradient-step-under-pl/README.md) | A popular weaker assumption can make a single gradient step strictly slower. | 5.5 |
| [**The PDLP solver's step-size rule**](results/pdlp-step-size-rule/README.md) | A first convergence guarantee for a rule used in a popular solver, if its iterates stay bounded. | 5.0 |

### Numerical analysis

| Result | What was found | Impact |
|---|---|:---:|
| [**Conjugate gradients in floating point**](results/conjugate-gradients-floating-point/README.md) | When a standard solver provably converges on a real computer. | 5.5 |
| [**Lanczos approximation of matrix functions**](results/lanczos-matrix-functions/README.md) | The Lanczos method is close to the best approximation in its search space for a common family of functions. | 5.5 |
| [**Step growth in BDF4 and BDF5 solvers**](results/variable-step-bdf/README.md) | How fast steps may grow in two standard solvers, right up to the true limit. | 5.0 |
| [**Growth of matrix powers**](results/growth-of-matrix-powers/README.md) | Matrices with the same eigenvalues and singular values peak at similar heights up to 3×3, but can differ without limit from 4×4. | 4.0 |
| [**Division by a rounded reciprocal**](results/division-by-reciprocal/README.md) | Computing x/y as x × (1/y) is wrongly rounded for 27.1% of random inputs, as conjectured two decades ago. | 3.0 |

### Algorithms and combinatorics

| Result | What was found | Impact |
|---|---|:---:|
| [**Short schedules for pinwheel problems**](results/short-pinwheel-schedules/README.md) | Up to density 5/6 there are repeating schedules whose length grows only in line with the number of tasks. | 5.0 |
| [**Bin covering in random order**](results/bin-covering-random-order/README.md) | In random order, the simplest online rule fills on average at least 57% of the best possible number of bins, for large inputs. | 4.5 |
| [**Word-representable graph products**](results/word-representable-products/README.md) | Two graphs that cannot be described by a word can have a product that can. | 4.0 |

### Probability and coins

| Result | What was found | Impact |
|---|---|:---:|
| [**Designs that imitate simple random sampling**](results/designs-imitating-random-sampling/README.md) | Matching simple random sampling to any fixed order does not force a normal total. | 5.0 |
| [**Local minima in a random order**](results/local-minima-variance/README.md) | A floor on how much the number of local minima varies. | 4.0 |
| [**Coin patterns that beat each other in a circle**](results/coin-word-cycles-every-bias/README.md) | From length 5, three fixed patterns can beat each other in a circle whatever the coin's bias. | 3.0 |
| [**Which numbers of heads and tails allow such circles**](results/which-coin-words-can-cycle/README.md) | At least two of each and at least five in total. | 3.0 |

### Signals and geometry

| Result | What was found | Impact |
|---|---|:---:|
| [**Measurements needed for stable phase retrieval**](results/stable-phase-retrieval/README.md) | Stable recovery needs a surplus of measurements that grows with the dimension, whatever the design. | 5.5 |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/impact-map-dark.svg"><img src="assets/impact-map-light.svg" alt="Average impact score of the 16 newer results, grouped by field"></picture>

## How the results were checked

**The 16 newer results** went through five steps:

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/how-it-was-checked-dark.svg"><img src="assets/how-it-was-checked-light.svg" alt="Five steps from 130 research runs to 48 confirmed results"></picture>

A result is called **confirmed** only if three things hold:

1. Both blind judges called the final judged text new.
2. Neither judge called it incorrect.
3. A model of another family checked the proof or data and found that the main result holds, after corrections where needed.

The outside reports are published next to each result, including the faults they found. [More about the process](docs/HOW_IT_WAS_CHECKED.md)

**The 12 papers** came earlier. All have a checking script, eleven also have a separate certificate file, and ten include the reports of an AI referee. Four of them (chains of oscillators, planned steps, approximate privacy and the quantum game) were also confirmed by a second model family.

## Before you rely on a result

- **No human expert has reviewed any of this**, and nothing here has been published in a journal.
- **"New" means that two AI judges and our searches found no earlier version.** Some older papers could not be opened. For the 16 newer results, each `claim.md` names the closest earlier work and says where our reading was incomplete.
- Some texts were corrected after their last scoring. These were mostly clarifications.
- Most results are theorems with a modest practical effect. No average impact among the newer results is above 6 out of 10.

## What is in this repository

```text
tier-s/, tier-a/     the 12 papers: README, PDF, LaTeX, checking script and, for most, a certificate
notes/<name>/        reviewed research notes, proofs, outside checks and scripts
results/<name>/      the 16 newer results: README, claim, proof, checking script, outside check
docs/                guide to the papers, check reports, how the results were checked
assets/              overview pictures
MANIFEST.json        SHA-256 checksums of all files in the paper, result and note folders
```

Results about systems and practices in other fields, such as databases, traffic or weather, are in [the sister repository](https://github.com/dsanimm/autonomous-applied-research).

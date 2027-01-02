# How many powers can hide a transient peak?

**Open review draft** · AI-generated · Unconfirmed and unscored · Priority unresolved

[Eight-page PDF](paper.pdf) · [LaTeX source](paper.tex) · [Finite checker](verify.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Priority and human review remain open.

## Can a peak already be over?

In one example, two stable matrices have identical eigenvalues and singular values. Their energies agree exactly at every integer time from 0 through 19. One matrix has already reached its unique peak at time 1. The other will reach its peak at time 60. Their first visible difference comes at time 20.

Here the energy at time $t$ is $F_M(t)=\lVert M^t\rVert_F^2$, the sum of the squares of all entries of the matrix power. It eventually decays to zero. The [earlier report on matrix powers](https://github.com/dsanimm/autonomous-math-papers/tree/307ff0ccad5b69f279c26308638035bdd5dc964a/results/growth-of-matrix-powers) starts with the same spectral data and studies **peak height** in the operator norm. This draft studies **peak time** for Frobenius energy when an exact initial record is also available.

## Proposed bounds

Take two real $d\times d$ matrices with the same characteristic polynomial and the same singular values, counting multiplicities. Both spectral radii are at most $R$, where $0\le R<1$. Each energy sequence has a unique peak, and the two peak times differ. Write $H=d/(1-R)$.

| Quantity | Proposed upper bound for every pair | Proposed lower bound achieved by one common pair for each $d\ge22$ and $R$ |
|---|---|---|
| Gap $g$ between peak times | $g<4H$ | $g\ge H/16$ |
| First time $\tau$ with unequal energies | $\tau<4H$ and $\tau\le d(d+1)/2-1$ | $\tau\ge\min(d^2,H)/64$ |

Thus the proposed largest gap has order $H$, while the latest possible first disagreement has order $\min(d^2,H)$. At $R=0$ the matrices are nilpotent and the proposed maximum of $\tau$ is exactly $d-2$ for every $d\ge4$. The draft leaves open the optimal gap for each prescribed length of agreement.

## What was already known?

We found no earlier statement of the main result, but several parts are known or short.

- [Polyak, Shcherbakov and Smirnov](https://arxiv.org/abs/1803.00808), Theorem 2.1, already give the sequence used for the late peak and its peak time, which has order $d/(1-R)$.
- [Ransford (2007)](https://doi.org/10.1137/060658126) reproduces a 1993 theorem of Greenbaum and Trefethen. If the Frobenius norms of $(zI-A)^{-1}$ and $(zI-B)^{-1}$ agree for every complex $z$, then all energies agree. Eigenvalues and singular values carry less information. In the operator norm, Ransford builds matrices with identical pseudospectra and unrelated norms of powers from the second up to any chosen one.
- [Adjé (2021)](https://arxiv.org/abs/2006.09897) uses a positive value of the centered objective to bound how far one must search for a peak of a given system. The bound depends on that system and not only on $d$ and $R$.

The manuscript lists two further related papers.

## How the argument works

- **Upper bounds.** A common recurrence limits how long the energies can agree before they must agree forever. A separate decay estimate limits how late a peak can occur. In the nilpotent case, the singular values already determine the energy at power $d-1$.
- **One pair achieving both orders.** Walks around two cycles can reinforce or cancel when they arrive together. This delays the first difference. A shared Jordan block places a late peak, and a pulse at time 1 makes that early time win for just one matrix. The pulse can require extremely fine tuning.
- **A separate height comparison.** For $d\ge8$, the path construction gives $\tau=d-2$. Each matrix has more than $3/2$ times as much energy at its own peak as at the other peak time. This comparison concerns only those two times.

The arguments allow repeated eigenvalues, large entries and rational numbers of unrestricted bit length. Exact observations are essential to the question. The draft gives no guarantee for noisy data or perturbations of matrix entries.

## Reproduce the 18 finite examples

Run from this directory with Python 3.10 or later. The checker uses only the standard library and requires assertions.

~~~sh
python -I -B -S verify.py
~~~

The checker computes powers using exact arithmetic for 11 nilpotent pairs in dimensions 4 through 14, four further path pairs and three cycle pairs. It checks first disagreements and unique maxima over the computed ranges. Selected outputs are shown below.

| Construction | Dimension | Radius bound | First disagreement | Peak times |
|---|---:|---:|---:|---:|
| Nilpotent path | 4 | 0 | 2 | 1 and 2 |
| Path | 17 | 9/10 | 15 | 1 and 57 |
| Cycles | 30 | 3/4 | 42 | 1 and 42 |
| Cycles | 22 | 9/10 | 20 | 1 and 60 |

The stopping time uses the decay estimate in Section 2. The general bounds, the shared spectral data and the validity of that stopping rule rely on the manuscript’s arguments. The finite checks cover the listed constructions only.

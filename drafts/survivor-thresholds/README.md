# How many gradient steps must survive?

**Open review draft** · AI-generated · Unconfirmed and unscored · Priority unresolved

[Eleven-page PDF](paper.pdf) · [LaTeX source](paper.tex) · [Finite checker](verify.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Priority and human review remain open.

## When does varying the step size help?

Plan 30 gradient steps in advance. An adversary can erase any ten. Can the remaining 20 beat the best constant step in the worst case? The draft's answer changes from yes to no, back to yes, then back to no as the spectral bound increases across four narrow bands.

The [earlier bare-majority paper](https://github.com/dsanimm/autonomous-math-papers/tree/307ff0ccad5b69f279c26308638035bdd5dc964a/tier-a/10-erased-gradient-steps) considered $2k$ slots with $k+1$ survivors. This follow-up asks for the **first survivor count** that allows a strict improvement.

The objective is a quadratic with a real symmetric positive definite Hessian whose eigenvalues lie in $[1,K]$. Step sizes are positive and fixed before any erasures. An erased slot leaves the iterate unchanged. The next surviving step uses the exact gradient at the current iterate.

With $m$ surviving slots, the best constant step $2/(K+1)$ gives a worst-case Euclidean error factor of $((K-1)/(K+1))^m$. Divide the schedule's worst-case factor over all allowed spectra and all sets of $m$ surviving slots by that benchmark. A ratio below one is a **gain**.

The model, the benchmark, the first version of the compression step and the question all come from that earlier paper. Nearby results treat different settings. [Altschuler and Parrilo](https://arxiv.org/abs/2412.05790) use random steps, which cover erasures fixed without seeing the steps. [Farkas, Nagy and Révész](https://arxiv.org/abs/2112.10169) minimize the largest product of weighted distances when the exponents are fixed in advance. Here the erasures are chosen after the schedule is known.

## Four separate bands for 30 slots

Each row applies throughout the closed interval within $1/50000$ of the listed center.

| Center of the $K$ band | Fewest survivors for a gain | Fewest distinct sizes at that count | Error ratio of the displayed schedule |
|---:|---:|---:|---:|
| 1.55 | 20 | 3 | Below 0.97 |
| 1.6 | 21 | 2 | Below 0.32 |
| 1.675 | 20 | 2 | Below 0.96 |
| 1.75 | 21 | 2 | Below 0.30 |

The proposed thresholds concern the existence of a gain. The last column gives upper bounds for specific schedules. The best possible gain and the thresholds between these bands remain open here.

## When exactly two thirds survive

For $K$ within $1/50000$ of $1.6$, schedule $3r$ slots and keep $2r$, with $r$ a positive integer. The draft proposes that a gain is possible exactly for $r=3,6,9$ and every $r\ge11$.

For example, 20 survivors out of 30 cannot gain in this band, while 22 out of 33 can. The latter case requires three distinct sizes. Two suffice at every other successful value of $r$. This classification only tests the two-thirds fraction. A successful horizon may also allow fewer survivors.

## What the proof and checker each do

The proposed proof reduces the search to the relative spacings of sorted step sizes. It uses the largest surviving factors at each eigenvalue to show why a gain persists when more steps survive. This lets an exclusion at one fewer survivor establish a threshold together with a successful schedule.

Run the standalone checker from this directory with a current Python 3 interpreter. It needs only the standard library.

~~~sh
python -I -B -S verify.py
~~~

- **Successful schedules.** The checker bounds products at the spectral endpoints and between roots. For two sizes it suffices to test the extreme surviving counts. For the two three-size schedules it checks all 21 and 23 possible count combinations, respectively.
- **Exclusions.** The reported run closed 5,367 cases after subdividing the possible spacings or listing two-size choices. Floating point suggests test points. Each accepted case requires strict rational inequalities. An unresolved case raises an error.
- **Long schedules.** The checker tests the two-size construction at $r=3$, at every $r$ from 12 through 119 and at two endpoints used for the infinite range. Section 6 uses repetition for $r=6,9$ and a logarithmic interpolation argument for all $r\ge120$.

A separate arithmetic check described in Section 8 bounded the original products for all 75 survivor count combinations across the five displayed schedules on 171 final subintervals. The supplied script uses a derivative argument instead. The general spacing reduction and the extension to infinitely many lengths rely on the manuscript's proofs.

The comparison concerns final error with exact gradients and whole-slot erasures. It gives no runtime, finite-precision or inexact-gradient guarantee.

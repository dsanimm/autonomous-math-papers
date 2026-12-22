[← All papers](../../README.md#the-12-papers) · Combinatorics and probability

# How good can the k-th best outcome be?

**The exact long-run gap between the squares of the best and the k-th best payoff.**

Paper: *Extreme payoff ranks of dyadic martingales with a pathwise square budget* · [**Read the PDF**](paper.pdf) · [LaTeX source](paper.tex)

| Internal model score | Second model family | Checking script |
|---|---|---|
| 8.3 / 10 | Not yet. Checked by separate sessions of one model family | `dumb_verifier.py` passes |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="How close the k-th best outcome can come to the best one. Gap between the squares of the largest and the k-th largest outcome of a fair betting game with a fixed total budget"></picture>

## The question

In a fair betting game the sum of squared stakes may never exceed one. How high can the k-th largest final payoff be?

## The result

For every fixed k the paper finds the limiting gap between n and the square of that payoff: 0, 1, 25/16 and so on, rising to 4 with a distance that shrinks like 16/k. It also shows that ten rounds is the first length at which the chance of exceeding √2 can pass one quarter.

## Why it matters

It describes extreme outcomes that general tail bounds miss.

## Limits

The limits hold for a fixed k as the game gets longer. Nothing uniform is claimed when k grows.

## Files

| File | What it is |
|---|---|
| [paper.pdf](paper.pdf), [paper.tex](paper.tex) | The full paper |
| [dumb_verifier.py](dumb_verifier.py) | Checking script: `python -B dumb_verifier.py` in this folder |
| [certificate.json](certificate.json) | Exact numbers used by the script |
| [referee_rounds.md](referee_rounds.md) | Reports of the model referees |

> No human expert has reviewed this paper yet, and priority is provisional.

---

← [The fewest one-colour rectangles](../../tier-s/06-monochromatic-rectangles/README.md) · [Closing a chain of oscillators into a ring](../../tier-a/08-kuramoto-path-closure/README.md) →

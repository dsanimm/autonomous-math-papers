[← All papers](../../README.md#the-12-papers) · Approximation and optimisation

# Heavy-ball optimisation that never settles

**One simple function on which the method keeps circling through three points.**

Paper: *Selection of a period-three orbit by scalar heavy-ball dynamics* · [**Read the PDF**](paper.pdf) · [LaTeX source](paper.tex)

| Internal model score | Second model family | Checking script |
|---|---|---|
| 8.0 / 10 | Not yet. Checked by separate sessions of one model family | `verify_theorem.py` passes |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Heavy-ball optimisation can circle forever. Position after each step, starting at 9.84 with no speed, on one fixed strongly convex function"></picture>

## The question

Heavy-ball is a classic way to speed up gradient descent. Can it fail to converge on a well-behaved one-variable function, and which cycle does it end in?

## The result

There is one strongly convex function with a whole interval of three-point cycles. A range of ordinary starting points with no initial speed each leads to a different cycle. The distance to the cycles shrinks by 64/729 every three steps.

## Why it matters

The failure is not a rare accident of one starting point.

## Limits

One specific function and one specific step and momentum. No new threshold for acceleration is claimed.

## Files

| File | What it is |
|---|---|
| [paper.pdf](paper.pdf), [paper.tex](paper.tex) | The full paper |
| [verify_theorem.py](verify_theorem.py) | Checking script: `python -B verify_theorem.py` in this folder |
| [certificate.json](certificate.json) | Exact numbers used by the script |

> No human expert has reviewed this paper yet, and priority is provisional.

---

← [Closing a chain of oscillators into a ring](../../tier-a/08-kuramoto-path-closure/README.md) · [Planned steps when almost half are lost](../../tier-a/10-erased-gradient-steps/README.md) →

[← All papers](../../README.md#the-12-papers) · Approximation and optimisation

# The exact positivity limit at one setting

**An exact optimum, about 16.91836, for a family of time-stepping formulas.**

Paper: *A sharp order-three positivity bound at a fixed ratio of endpoint to pole* · [**Read the PDF**](paper.pdf) · [LaTeX source](paper.tex)

| Internal model score | Second model family | Checking script |
|---|---|---|
| 8.6 / 10 | Not yet. Checked by separate sessions of one model family | `dumb_verifier.py` passes |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="The exact step limit at one fixed setting. Largest radius on which a degree-8, order-3 approximation to the exponential keeps all signs right"></picture>

## The question

Some formulas for simulating physical systems keep quantities positive only up to a certain step size. How large can that limit be for order-three formulas of degree 8?

## The result

At a fixed ratio of 19/20 between the end point and the pole, the largest radius is **r ≈ 16.91836**, a root of an explicit cubic. An explicit family attains it.

## Why it matters

The earlier benchmark for repeated-pole formulas of this degree was 15. The exact value invites optimising over the ratio as well.

## Limits

The ratio is fixed. The bound does not cover choosing it freely, and it is a scalar result, not a full time-stepping method.

## Files

| File | What it is |
|---|---|
| [paper.pdf](paper.pdf), [paper.tex](paper.tex) | The full paper |
| [dumb_verifier.py](dumb_verifier.py) | Checking script: `python -B dumb_verifier.py` in this folder |
| [certificate.json](certificate.json) | Exact numbers used by the script |
| [referee_rounds.md](referee_rounds.md) | Reports of the model referees |

> No human expert has reviewed this paper yet, and priority is provisional.

---

← [Coarse advance notice, used well](../../tier-s/03-quantized-departure-ranks/README.md) · [Different layer stacks, same dispersion relation](../../tier-s/05-periodic-media-trace-twins/README.md) →

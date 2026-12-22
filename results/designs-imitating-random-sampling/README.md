[← All results](../../README.md#all-results) · Probability and coins

# Designs that imitate simple random sampling

**Matching simple random sampling to any fixed order does not force a normal total.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **5.0 / 10** (GPT-6.3 Astra 5, Gemini Neon 5) | GPT-6.2 Sol: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Matching pairs and singles is not enough to get a bell curve. Distribution of the total for a design that matches simple random sampling for every single unit and pair (r = 2)"></picture>

## The question

If a sampling design matches simple random sampling in all inclusion probabilities up to order r, must its total be approximately normal too?

## The result

- **For fixed r, no.** For every population where the normal limit would normally apply, some matching design has a total that never approaches normal.
- **If r grows with the population, at any rate, yes:** the total then has the same limit as under simple random sampling, which is normal whenever that limit is normal. An explicit error bound is given.
- For populations with only two values, the exact set of possible limits for fixed r is given, provided the variance of the count under simple random sampling grows without limit.

## Why it matters

Checking low-order inclusion probabilities is not enough to justify normal confidence intervals.

## Evidence

Proofs and exact enumeration of small designs.

## Limits

The growing-r bound is informative only from r of about 5 million. A computer-checked proof on GitHub had already settled the original conjecture for one sequence of populations, and is credited.

## Files

| File | What it is |
|---|---|
| [claim.md](claim.md) | The exact statement, with all conditions and the closest earlier work |
| [proof.md](proof.md) | The proof |
| [verify.py](verify.py) | The checking script |
| [outside_check.md](outside_check.md) | Report of the outside check |

To run the check: `python verify.py` in this folder. It passed on 22 December 2026 on exactly these files.

> No human expert has reviewed this result yet. [How it was checked](../../docs/HOW_IT_WAS_CHECKED.md)

---

← [Word-representable graph products](../word-representable-products/README.md) · [Local minima in a random order](../local-minima-variance/README.md) →

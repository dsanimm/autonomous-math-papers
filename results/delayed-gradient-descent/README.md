[← All results](../../README.md#all-results) · Optimisation

# Gradient descent with delayed gradients

**The exact step-size limit for quadratics also holds for smooth non-convex functions.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **5.5 / 10** (GPT-6.3 Astra 6, Gemini Neon 5) | GPT-6.2 Sol: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Delayed gradients allow a longer step than was proved before. Largest safe step size times the delay, for long delays (with smoothness constant 1)"></picture>

## The question

In parallel training, each step may use a gradient that is τ steps old. How large may the step size η then be?

## The result

For every function that is bounded below and whose gradient has Lipschitz constant L, convex or not, the gradients are sure to die out when `ηL < 2·sin(π/(4τ+2))`, roughly π/(2τ). The squared gradients even have a finite sum. The limit is exact: at or above it the method fails on a simple quadratic.

## Why it matters

This limit was known for quadratics since 1976. The new part is that non-convexity does not make it worse.

## Evidence

Hand proof. In 10,750 non-convex runs the bound was never exceeded.

## Limits

It needs a constant delay, exact gradients and a start in which the first τ+1 points are equal. With varying delays the limit fails, and a weaker condition is given instead. The standard argument already gives about 1.41/τ, against 1.57/τ here.

## Files

| File | What it is |
|---|---|
| [claim.md](claim.md) | The exact statement, with all conditions and the closest earlier work |
| [proof.md](proof.md) | The proof |
| [verify.py](verify.py) | The checking script |
| [outside_check.md](outside_check.md) | Report of the outside check |
| [heldout.py](heldout.py), [heldout1.json](heldout1.json), [heldout2.json](heldout2.json) | Helper scripts and stored numbers used by the check |

To run the check: `python verify.py` in this folder. It passed on 22 December 2026 on exactly these files.

> No human expert has reviewed this result yet. [How it was checked](../../docs/HOW_IT_WAS_CHECKED.md)

---

[One gradient step under the PL condition](../one-gradient-step-under-pl/README.md) →

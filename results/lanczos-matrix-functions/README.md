[← All results](../../README.md#all-results) · Numerical analysis

# Lanczos approximation of matrix functions

**The Lanczos method is close to the best approximation in its search space for a common family of functions.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **5.5 / 10** (GPT-6.3 Astra 5, Gemini Neon 6) | GPT-6.2 Sol: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Lanczos stays close to the best possible answer. How many times worse than the best error in the same search space the method can be, for the inverse square of a matrix"></picture>

## The question

The Lanczos method approximates f(A)b for large matrices. How close is it to the best approximation in the same search space (the Krylov space)?

## The result

For f(z) = 1/((z+t₁)…(z+t_q)), which includes inverse powers and repeated implicit Euler steps, the error is at most **√q** times the best error in that space, measured in the natural norm, whatever the condition number. In the ordinary norm the factor is **√(qκ)**. Here A is Hermitian, every shifted matrix A + tᵢI is positive definite, and κ is the condition number of A plus the smallest shift. Both growth rates are sharp.

## Why it matters

The earlier bound was q times a product of q condition numbers.

## Evidence

Full proof. No violation in several thousand exact instances, 914 high-precision ones and three matrices from a public collection.

## Limits

It holds in exact arithmetic only. In double precision without extra orthogonalisation, one hard example was 7 million times worse than the best error. Functions with numerators are not covered.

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

← [Conjugate gradients in floating point](../conjugate-gradients-floating-point/README.md) · [Step growth in BDF4 and BDF5 solvers](../variable-step-bdf/README.md) →

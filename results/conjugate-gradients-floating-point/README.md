[← All results](../../README.md#all-results) · Numerical analysis

# Conjugate gradients in floating point

**When a standard solver provably converges on a real computer.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **5.5 / 10** (GPT-6.3 Astra 6, Gemini Neon 5) | GPT-6.2 Sol: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Where conjugate gradients are safe on a real computer. Condition numbers in double precision for which the updated residual provably becomes negligible"></picture>

## The question

Conjugate gradients is a standard method for large linear systems. Problem 2.15 of a 2025 Simons Institute list asks when its updated residual provably becomes negligible in real computer arithmetic.

## The result

The matrix must be symmetric positive definite with condition number κ, and the usual (Hestenes–Stiefel) formulas must run without overflow or underflow. Let ω bound the relative rounding errors of matrix-vector products and inner products. If `15000·ω·κ·J ≤ 1` for a whole number J ≥ 1, the updated residual falls to 2^(−J)·√κ times its starting size within 8.1·κ·J steps.

Explicit double-precision matrices show that the method can break down at the first step when κ times the rounding unit is between 0.027 and 0.46.

## Why it matters

Accuracy analyses that simply assume the residual becomes negligible can use this condition instead.

## Evidence

Full proof, with the breakdown matrices checked exactly.

## Limits

This settles only part of the question. The constant is pessimistic: for a million unknowns it covers κ up to 10⁴ with ordinary summation and 4.2·10⁸ with pairwise summation. It concerns the updated residual, not the true one. A 1979 report by Bollen has a similar result for a variant of the method, and his 1980 thesis could not be opened.

## Files

| File | What it is |
|---|---|
| [claim.md](claim.md) | The exact statement, with all conditions and the closest earlier work |
| [proof.md](proof.md) | The proof |
| [verify.py](verify.py) | The checking script |
| [outside_check.md](outside_check.md) | Report of the outside check |
| [breakdowns.json](breakdowns.json) | Helper scripts and stored numbers used by the check |

To run the check: `python verify.py` in this folder. It passed on 22 December 2026 on exactly these files.

> No human expert has reviewed this result yet. [How it was checked](../../docs/HOW_IT_WAS_CHECKED.md)

---

← [The PDLP solver's step-size rule](../pdlp-step-size-rule/README.md) · [Lanczos approximation of matrix functions](../lanczos-matrix-functions/README.md) →

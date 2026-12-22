[← All results](../../README.md#all-results) · Numerical analysis

# Growth of matrix powers

**Matrices with the same eigenvalues and singular values peak at similar heights up to 3×3, but can differ without limit from 4×4.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **4.0 / 10** (GPT-6.3 Astra 4, Gemini Neon 4) | GPT-6.2 Sol: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Same eigenvalues, same singular values, very different growth. Size of the powers of two 4×4 matrices that share all eigenvalues (0.75) and all singular values"></picture>

## The question

Take two matrices with the same eigenvalues (all below 1 in size) and the same singular values. How different can the peak size of their powers be?

## The result

For 2×2 matrices the peaks are equal. For 3×3 they differ by at most a factor of 267/(1−ρ), where ρ is the largest eigenvalue size, and that growth rate is the best possible. From 4×4 up no such limit in terms of the size and ρ exists.

## Why it matters

These two standard summaries of a matrix cannot predict temporary growth in larger systems.

## Evidence

Complete proof, with the example pairs confirmed in exact arithmetic.

## Limits

The constant 267 is far from tight. The 3×3 bound concerns the peak only, not a fixed power.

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

← [Step growth in BDF4 and BDF5 solvers](../variable-step-bdf/README.md) · [Division by a rounded reciprocal](../division-by-reciprocal/README.md) →

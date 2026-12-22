[← All results](../../README.md#all-results) · Optimisation

# One gradient step under the PL condition

**A popular weaker assumption can make a single gradient step strictly slower.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **5.5 / 10** (GPT-6.3 Astra 5, Gemini Neon 6) | GPT-6.2 Sol: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="A weaker assumption really can slow down one gradient step. How fast one step is guaranteed to make progress: larger is better"></picture>

## The question

The Polyak–Łojasiewicz (PL) condition is a weaker substitute for strong convexity. A paper from 16 December 2026 showed that one gradient step has the same worst case under both, except for a middle range of step sizes that it left open.

## The result

In one dimension the two agree for every step size. In two or more dimensions they do not: for any step between 1/L and 2/L, and a small enough PL constant μ, some function makes strictly slower progress.

With L = 1, no constant step can guarantee a one-step factor below about 1 − 3.373μ, compared with about 1 − 4μ under strong convexity.

## Why it matters

Convergence rates proved for strongly convex functions cannot simply be reused under PL.

## Evidence

Hand proofs for the first two statements, exact computer-checked certificates for the numbers.

## Limits

The exact factor in the middle range is still open. The result covers a single step, and repeated steps may do better.

## Files

| File | What it is |
|---|---|
| [claim.md](claim.md) | The exact statement, with all conditions and the closest earlier work |
| [proof.md](proof.md) | The proof |
| [verify.py](verify.py) | The checking script |
| [outside_check.md](outside_check.md) | Report of the outside check |
| [cert_125.json](cert_125.json), [cert_15.json](cert_15.json), [cert_17.json](cert_17.json), [cert_19.json](cert_19.json) | Helper scripts and stored numbers used by the check |

To run the check: `python verify.py` in this folder. It passed on 22 December 2026 on exactly these files.

> No human expert has reviewed this result yet. [How it was checked](../../docs/HOW_IT_WAS_CHECKED.md)

---

← [Gradient descent with delayed gradients](../delayed-gradient-descent/README.md) · [The PDLP solver's step-size rule](../pdlp-step-size-rule/README.md) →

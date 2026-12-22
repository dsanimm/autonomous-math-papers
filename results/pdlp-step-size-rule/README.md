[← All results](../../README.md#all-results) · Optimisation

# The PDLP solver's step-size rule

**A first convergence guarantee for a rule used in a popular solver, if its iterates stay bounded.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **5.0 / 10** (GPT-6.3 Astra 5, Gemini Neon 5) | Gemini Neon: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="The step rule is safe while iterates stay bounded, and can blow up otherwise. Share of starts in which Google's OR-Tools solver grew past one million on a small 3×3 test problem"></picture>

## The question

PDLP is a widely used solver for large linear programs. Its authors write that they have no proof of convergence for its adaptive step-size rule.

## The result

With a fixed primal weight and iterates that stay bounded, the averaged solution converges, in the sense that its primal-dual gap against any fixed comparison point shrinks like K^(−0.6) after K accepted steps. When all primal and dual variables have finite bounds, the full gap shrinks at that rate.

Boundedness matters. On an explicit 3×3 problem, the rule without restarts grows from size 1 past 10³⁰. The default run of `verify.py` stops at 10²⁰; `python verify.py --full` goes all the way.

## Why it matters

Users get a guarantee for the rule as it is really implemented, and a test case that shows why the condition is needed.

## Evidence

Hand proof and an interval-arithmetic certificate. In a separate experiment on the test problem, which `verify.py` does not repeat, Google's OR-Tools, with scaling and restarts off, exceeded 10⁶ from 38 of 40 starts, against none with a constant step.

## Limits

Partial answer. General problems with unbounded dual variables remain open. **Default scaling removed the problem in every start tried.** The growth example is certified for finite time, not proved to diverge forever.

## Files

| File | What it is |
|---|---|
| [claim.md](claim.md) | The exact statement, with all conditions and the closest earlier work |
| [proof.md](proof.md) | The proof |
| [verify.py](verify.py) | The checking script |
| [outside_check.md](outside_check.md) | Report of the outside check |
| [cert.json](cert.json) | Helper scripts and stored numbers used by the check |

To run the check: `python verify.py` in this folder. It passed on 22 December 2026 on exactly these files.

> No human expert has reviewed this result yet. [How it was checked](../../docs/HOW_IT_WAS_CHECKED.md)

---

← [One gradient step under the PL condition](../one-gradient-step-under-pl/README.md) · [Conjugate gradients in floating point](../conjugate-gradients-floating-point/README.md) →

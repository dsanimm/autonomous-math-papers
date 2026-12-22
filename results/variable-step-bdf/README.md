[← All results](../../README.md#all-results) · Numerical analysis

# Step growth in BDF4 and BDF5 solvers

**How fast steps may grow in two standard solvers, right up to the true limit.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **5.0 / 10** (GPT-6.3 Astra 5, Gemini Neon 5) | GPT-6.3 Astra: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Steps may grow much faster than earlier proofs allowed. Largest growth from one step to the next for which the solver provably stays stable, whatever the order of steps"></picture>

## The question

BDF formulas are standard solvers for differential equations. If the step size changes at every step, how fast may it grow before errors blow up?

## The result

Each step may grow by any factor below **1.2807** for BDF4 and **1.1270** for BDF5, in any order of step sizes. Above those limits the method can fail, which was already known.

## Why it matters

Earlier proofs reached only 1.101 and about 1.01. Limits for a weaker kind of stability are also given for BDF3 to BDF5.

## Evidence

Computer-assisted proof, and an outside check that reran every case. The default run of `verify.py` covers BDF3 and BDF4 completely and only samples BDF5.

## Limits

Stiff problems and BDF6 are not covered. A paper by Guglielmi and Zennaro (2001) could not be opened.

## Files

| File | What it is |
|---|---|
| [claim.md](claim.md) | The exact statement, with all conditions and the closest earlier work |
| [verify.py](verify.py) | The checking script |
| [outside_check.md](outside_check.md) | Report of the outside check |
| [cert_3.json](cert_3.json), [cert_4.json](cert_4.json), [cert_5.json](cert_5.json), [dcert_3.json](dcert_3.json), [dcert_4.json](dcert_4.json), [dcert_5.json](dcert_5.json), [independent.py](independent.py), [relaxation.md](relaxation.md) | Helper scripts and stored numbers used by the check |

The proof is computer-assisted: `verify.py` carries out the certified checks and [relaxation.md](relaxation.md) explains one step. The default run is complete for BDF3 and BDF4 and samples BDF5. For the complete BDF5 check, which takes much longer, also run `python verify.py --five classical` and `python verify.py --five weighted`.

To run the check: `python verify.py` in this folder. It passed on 22 December 2026 on exactly these files.

> No human expert has reviewed this result yet. [How it was checked](../../docs/HOW_IT_WAS_CHECKED.md)

---

← [Lanczos approximation of matrix functions](../lanczos-matrix-functions/README.md) · [Growth of matrix powers](../growth-of-matrix-powers/README.md) →

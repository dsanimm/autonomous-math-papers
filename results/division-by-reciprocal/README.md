[← All results](../../README.md#all-results) · Numerical analysis

# Division by a rounded reciprocal

**Computing x/y as x × (1/y) is wrongly rounded for 27.1% of random inputs, as conjectured two decades ago.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **3.0 / 10** (GPT-6.3 Astra 3, Gemini Neon 3) | GPT-6.2 Sol: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Dividing by a rounded reciprocal is wrong for 27.1% of random inputs. Share of number pairs for which x × (1/y) is not the correctly rounded x/y"></picture>

## The question

Computers sometimes replace a division by multiplying with the reciprocal. How often does that change the correctly rounded result?

## The result

For independent, uniformly random inputs the share tends to **13/48, about 27.1%**, as the precision grows. The proof adds the rate of convergence and the exact count for single precision: 27.0877%.

## Why it matters

Muller gave this limit in 2002, and Brisebarre, Muller and Raina published it as a conjecture in 2004. We found no earlier proof, though our citation search was incomplete.

## Evidence

Full proof, with exact counts for 2 to 24 bits. `verify.py` uses a stored 24-bit count. To recompute it, run `python counts.py 24 0 2` and `python counts.py 24 1 2`.

## Limits

Binary arithmetic with rounding to nearest, averaged over both inputs. Fixed divisors are not covered. The constant itself is due to the earlier authors.

## Files

| File | What it is |
|---|---|
| [claim.md](claim.md) | The exact statement, with all conditions and the closest earlier work |
| [proof.md](proof.md) | The proof |
| [verify.py](verify.py) | The checking script |
| [outside_check.md](outside_check.md) | Report of the outside check |
| [asym.py](asym.py), [counts.py](counts.py) | Helper scripts and stored numbers used by the check |

To run the check: `python verify.py` in this folder. It passed on 22 December 2026 on exactly these files.

> No human expert has reviewed this result yet. [How it was checked](../../docs/HOW_IT_WAS_CHECKED.md)

---

← [Growth of matrix powers](../growth-of-matrix-powers/README.md) · [Short schedules for pinwheel problems](../short-pinwheel-schedules/README.md) →

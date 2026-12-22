[← All results](../../README.md#all-results) · Signals and geometry

# Measurements needed for stable phase retrieval

**Stable recovery needs a surplus of measurements that grows with the dimension, whatever the design.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **5.5 / 10** (GPT-6.3 Astra 5, Gemini Neon 6) | GPT-6.2 Sol: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Stable recovery without phases costs far more than the bare minimum. Best stability any design can reach in high dimension (1 would be perfect, higher is worse)"></picture>

## The question

Recovering a d-dimensional signal from magnitudes alone needs at least 2d−1 measurements. How many are needed for the recovery to be stable?

## The result

For real signals and every possible design with m ≥ 2d−1 measurements, the instability ratio β satisfies `β² ≥ (2/π²)·(m−d+2)³ / [(m−2d+2)²·(m−2d+3)]`.

So stability that does not worsen with d needs a surplus m − 2d that grows in proportion to d. By a sharper version in the proof, β ≤ 2 for large d needs more than 6.17 measurements per dimension.

## Why it matters

No clever choice of measurements can avoid this cost.

## Evidence

Hand proofs and numerical checks.

## Limits

The bound is weak at ordinary sizes. At d = 50 and m = 150 the formula above gives about 1.2 and the sharper version about 2.0, while most random designs had β near 10 or more. Balan and Wang (2015) had already reported the growth rate at m = 2d−1, and are credited. The outside check took the first three theorems of the proof as given and tested the rest, including the formula above.

## Files

| File | What it is |
|---|---|
| [claim.md](claim.md) | The exact statement, with all conditions and the closest earlier work |
| [proof.md](proof.md) | The proof |
| [verify.py](verify.py) | The checking script |
| [outside_check.md](outside_check.md) | Report of the outside check |
| [bounds.py](bounds.py), [large_d.py](large_d.py), [verify_general.py](verify_general.py) | Helper scripts and stored numbers used by the check |
| [data/](data) | Data used by the check |

To run the check: `python verify.py` in this folder. It passed on 22 December 2026 on exactly these files.

> No human expert has reviewed this result yet. [How it was checked](../../docs/HOW_IT_WAS_CHECKED.md)

---

← [Which numbers of heads and tails allow such circles](../which-coin-words-can-cycle/README.md)

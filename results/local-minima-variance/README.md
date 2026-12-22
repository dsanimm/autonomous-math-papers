[← All results](../../README.md#all-results) · Probability and coins

# Local minima in a random order

**A floor on how much the number of local minima varies.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **4.0 / 10** (GPT-6.3 Astra 4, Gemini Neon 4) | Gemini Helium: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="How little the count of local minima can vary. Variance of the count × (Δ+1)² / t for complete graphs with one missing edge, against the proved floor"></picture>

## The question

Order the vertices of a network at random and count those that come before all their neighbours. How small can the variance of that count be?

## The result

It is at least `(11/36)·t/(Δ+1)²`. Here Δ is the largest number of neighbours and t is the largest number of non-overlapping three-vertex paths whose end points are not neighbours. As Δ grows, the best constant tends to 2.

## Why it matters

Earlier work showed when the variance is zero and gave upper limits. This adds a lower limit.

## Evidence

Complete proof, checked exactly on all 1,252 graphs with up to 7 vertices.

## Limits

The constant 2 is proved only for very large Δ and is false for small ones. For a 1989 paper by Baldi, Rinott and Stein only a summary was read.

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

← [Designs that imitate simple random sampling](../designs-imitating-random-sampling/README.md) · [Coin patterns that beat each other in a circle](../coin-word-cycles-every-bias/README.md) →

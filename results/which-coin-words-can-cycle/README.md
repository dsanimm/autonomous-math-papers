[← All results](../../README.md#all-results) · Probability and coins

# Which numbers of heads and tails allow such circles

**At least two of each and at least five in total.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **3.0 / 10** (GPT-6.3 Astra 3, Gemini Neon 3) | GPT-6.2 Sol: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Which numbers of heads and tails allow such circles. Patterns in a circle must share the same counts. Coloured cells allow a circle that works for every coin bias"></picture>

## The question

Some coin patterns beat each other in a circle for every coin bias. Which numbers of heads and tails make that possible?

## The result

Such circles exist exactly when the patterns share the same counts of heads and tails, with at least 2 of each and at least 5 in total.

For patterns that do not overlap themselves, the rule is at least 3 of each and at least 8 in total.

## Why it matters

It completely describes when circles that work for every bias exist.

## Evidence

Complete hand proof with explicit families, and exact computation of every case up to length 8.

## Limits

Winning margins can be tiny: one pattern wins with probability only 0.500016. It overlaps with [the result on length 5](../coin-word-cycles-every-bias/), and the two are best seen as one finding.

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

← [Coin patterns that beat each other in a circle](../coin-word-cycles-every-bias/README.md) · [Measurements needed for stable phase retrieval](../stable-phase-retrieval/README.md) →

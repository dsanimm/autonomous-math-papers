[← All papers](../../README.md#the-12-papers) · Dynamics and waves

# Same local patterns, opposite stability

**Counting short patterns can never decide whether a repeating delay schedule is stable.**

Paper: *Opposite stability with matching cyclic histories in a scalar delay equation* · [**Read the PDF**](paper.pdf) · [LaTeX source](paper.tex)

| Internal model score | Second model family | Checking script |
|---|---|---|
| 8.8 / 10 | Not yet. Checked by separate sessions of one model family | `verify_theorem.py` passes |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Same local pattern counts, opposite fate. Two delay schedules of 26 steps. Every pattern of up to 11 consecutive delays appears equally often in both"></picture>

## The question

Take a simple feedback rule whose delay switches between one and two steps in a repeating schedule. Do the counts of all short patterns in that schedule decide whether the system is stable?

## The result

No. An explicit infinite family of schedule pairs has identical counts of all patterns up to nearly half the period, yet one schedule is stable and the other unstable, for a whole interval of gains.

## Why it matters

It limits what can be predicted about stability from local statistics or fixed-order Markov features.

## Limits

The result concerns one scalar equation and individual periodic schedules, not uniform stability over a class.

## Files

| File | What it is |
|---|---|
| [paper.pdf](paper.pdf), [paper.tex](paper.tex) | The full paper |
| [verify_theorem.py](verify_theorem.py) | Checking script: `python -B verify_theorem.py` in this folder |

> No human expert has reviewed this paper yet, and priority is provisional.

---

← [How much a short growth test can miss](../../tier-s/01-joint-spectral-radius/README.md) · [Coarse advance notice, used well](../../tier-s/03-quantized-departure-ranks/README.md) →

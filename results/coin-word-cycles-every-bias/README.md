[← All results](../../README.md#all-results) · Probability and coins

# Coin patterns that beat each other in a circle

**From length 5, three fixed patterns can beat each other in a circle whatever the coin's bias.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **3.0 / 10** (GPT-6.3 Astra 3, Gemini Neon 3) | Gemini Helium: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Rock, paper, scissors with a coin, whatever the coin's bias. Each pattern of 1s and 0s is more likely than not to appear before the next one in the circle"></picture>

## The question

Two players each pick a pattern of heads and tails, and the pattern that appears first wins. Can fixed patterns beat each other in a circle for every possible coin bias?

## The result

Yes, exactly when patterns have length 5 or more. For example, 10100 beats 01100, which beats 01010, which beats 10100.

At length 4 every bias has such a circle, but no single circle works for all biases.

## Why it matters

Such circles are a classic surprise for a fair coin. This shows they can survive any bias.

## Evidence

Written proof, with exact algebra that rechecks everything.

## Limits

Some winning margins are tiny. It overlaps with [which numbers of heads and tails allow such circles](../which-coin-words-can-cycle/), and the two are best seen as one finding. Part 3 was already in our own unpublished work. Guibas and Odlyzko (1981) was not opened.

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

← [Local minima in a random order](../local-minima-variance/README.md) · [Which numbers of heads and tails allow such circles](../which-coin-words-can-cycle/README.md) →

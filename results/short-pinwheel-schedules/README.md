[← All results](../../README.md#all-results) · Algorithms and combinatorics

# Short schedules for pinwheel problems

**Up to density 5/6 there are repeating schedules whose length grows only in line with the number of tasks.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **5.0 / 10** (GPT-6.3 Astra 6, Gemini Neon 4) | GPT-6.3 Astra: the main result holds | Passes, but needs public data not copied here |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Pinwheel schedules never need exponential length. Guaranteed length of the shortest repeating schedule at total density up to 5/6"></picture>

## The question

In pinwheel scheduling, one task is served per day and each must recur within its own period. A November 2026 paper (arXiv 2611.10624) asks whether the schedule length can be bounded by a polynomial in the number of tasks n.

## The result

Yes, and linearly. For n ≥ 2 tasks with total density up to 5/6, a repeating schedule of at most **26,892 × (n−1)** days exists. Similar bounds hold at densities 17/20 and 13/15 when periods are at least 4 and 5.

## Why it matters

The paper that asked had only an exponential bound. Linear growth is the best possible.

## Evidence

Full proof. An outside check tried 375,410 states without finding a counterexample.

## Limits

For 17 tasks or fewer the old bound is just as good. With realistic periods, ordinary merging is already linear, and the new schedules are shorter by median factors of 1.08 to 8. The proof relies on computer cases from the earlier paper, of which only one was rechecked. `claim.md` says the proof lacks independent review because it was written before the outside check.

## Files

| File | What it is |
|---|---|
| [claim.md](claim.md) | The exact statement, with all conditions and the closest earlier work |
| [proof.md](proof.md) | The proof |
| [verify.py](verify.py) | The checking script |
| [outside_check.md](outside_check.md) | Report of the outside check |
| [facts.py](facts.py), [result.json](result.json) | Helper scripts and stored numbers used by the check |
| [data/](data) | Data used by the check |

To run the check: `python verify.py` in this folder. The full run also needs one case list from the cited paper's repository, saved as `data/repo/P8.txt`, which we do not republish. The script passed on 22 December 2026 with that data in place.

> No human expert has reviewed this result yet. [How it was checked](../../docs/HOW_IT_WAS_CHECKED.md)

---

← [Division by a rounded reciprocal](../division-by-reciprocal/README.md) · [Bin covering in random order](../bin-covering-random-order/README.md) →

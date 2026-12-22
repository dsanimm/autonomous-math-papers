[← All results](../../README.md#all-results) · Algorithms and combinatorics

# Bin covering in random order

**In random order, the simplest online rule fills on average at least 57% of the best possible number of bins, for large inputs.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **4.5 / 10** (GPT-6.3 Astra 5, Gemini Neon 4) | GPT-6.2 Sol: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="The simplest bin-covering rule is better than half of optimal. Share of the best possible number of filled bins that Dual Next-Fit is guaranteed to reach"></picture>

## The question

Items must be grouped into as many bins of total size at least 1 as possible. How well does the simplest rule, which just fills one bin after another, do when items arrive in random order?

## The result

Dual Next-Fit reaches on average at least 0.57 of the optimum as the optimum grows. The best earlier constant found was 0.501, and the upper limit is 2/3.

## Why it matters

It is the first clear step above one half for this basic rule.

## Evidence

Written proof plus an independent exact checker, and 3,000 random distributions without a violation.

## Limits

Large instances only, on average. A 2019 dissertation by Fischer that might contain a better constant could not be opened, which is the main risk.

## Files

| File | What it is |
|---|---|
| [claim.md](claim.md) | The exact statement, with all conditions and the closest earlier work |
| [proof.md](proof.md) | The proof |
| [verify.py](verify.py) | The checking script |
| [outside_check.md](outside_check.md) | Report of the outside check |
| [cert.py](cert.py), [phi_majorant.json](phi_majorant.json), [referee_recheck.py](referee_recheck.py) | Helper scripts and stored numbers used by the check |

To run the check: `python verify.py` in this folder. It passed on 22 December 2026 on exactly these files.

> No human expert has reviewed this result yet. [How it was checked](../../docs/HOW_IT_WAS_CHECKED.md)

---

← [Short schedules for pinwheel problems](../short-pinwheel-schedules/README.md) · [Word-representable graph products](../word-representable-products/README.md) →

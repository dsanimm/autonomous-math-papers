[← All papers](../../README.md#the-12-papers) · Dynamics and waves

# How much a short growth test can miss

**The exact worst-case error when a switching system is tested only up to a fixed length.**

Paper: *Sharp periodic truncation bounds for triangular switching with rank-one resets* · [**Read the PDF**](paper.pdf) · [LaTeX source](paper.tex)

| Internal model score | Second model family | Checking script |
|---|---|---|
| 8.9 / 10 | Not yet. Checked by separate sessions of one model family | `dumb_verifier.py` passes |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="How much a growth-rate test of limited length can miss. Largest possible ratio of true growth to the best value seen in all products up to length N"></picture>

## The question

The joint spectral radius measures how fast a system can grow when it may switch between several matrices. Testing all products up to length N gives only a lower estimate. How far off can that estimate be?

## The result

For nonnegative matrices that are upper triangular in common coordinates, apart from at most r rank-one resets, the paper gives the **exact worst-case factor** at every length N ≥ r(h+1), where h limits the upward moves. Below that length the error has no limit. It also gives the exact condition under which the test is already exact: `D/P_N ≤ 1 − h/⌊N/r⌋`.

## Why it matters

It turns a known qualitative fact (Morris, 2011) into a stopping rule for numerical tests.

## Limits

The result holds for this structured class of matrices. No claim to priority is made for the question itself.

## Files

| File | What it is |
|---|---|
| [paper.pdf](paper.pdf), [paper.tex](paper.tex) | The full paper |
| [dumb_verifier.py](dumb_verifier.py) | Checking script: `python -B dumb_verifier.py` in this folder |
| [certificate.json](certificate.json) | Exact numbers used by the script |
| [referee_rounds.md](referee_rounds.md) | Reports of the model referees |
| [REPORT.md](REPORT.md) | Notes on how the result was found |

> No human expert has reviewed this paper yet, and priority is provisional.

---

[Same local patterns, opposite stability](../../tier-s/02-delay-equation-stability/README.md) →

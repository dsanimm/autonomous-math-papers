[← All papers](../../README.md#the-12-papers) · Combinatorics and probability

# The fewest one-colour rectangles

**An exact count for two-coloured grids, and one colouring that is best for many costs at once.**

Paper: *Monochromatic rectangles at fixed even height and simultaneous convex minimization* · [**Read the PDF**](paper.pdf) · [LaTeX source](paper.tex)

| Internal model score | Second model family | Checking script |
|---|---|---|
| 8.4 / 10 | Not yet. Checked by separate sessions of one model family | `dumb_verifier.py` passes |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="The fewest one-colour rectangles in an 8-row grid. An optimal colouring of the 8×8 grid, and the exact minimum for every width"></picture>

## The question

Colour a grid with two colours. How few rectangles with four corners of the same colour can it contain?

## The result

For 8 rows the paper gives the exact minimum at every width. For every fixed even number of rows it gives an exact formula at all sufficiently large widths. One colouring minimises **every increasing convex cost** of the pair counts at the same time.

## Why it matters

One design is best for a whole family of goals, which links the problem to balanced experimental design.

## Limits

Even heights only. For heights other than 8, how large the width must be is not stated. Priority is provisional.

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

← [Different layer stacks, same dispersion relation](../../tier-s/05-periodic-media-trace-twins/README.md) · [How good can the k-th best outcome be?](../../tier-a/07-martingale-extreme-ranks/README.md) →

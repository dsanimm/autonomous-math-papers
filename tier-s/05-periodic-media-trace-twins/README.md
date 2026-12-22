[← All papers](../../README.md#the-12-papers) · Dynamics and waves

# Different layer stacks, same dispersion relation

**With six copies of one material, different periodic stacks can have exactly the same dispersion relation.**

Paper: *When six layers hide their positions: Universal trace coincidences in binary periodic media* · [**Read the PDF**](paper.pdf) · [LaTeX source](paper.tex)

| Internal model score | Second model family | Checking script |
|---|---|---|
| 8.5 / 10 | Not yet. Checked by separate sessions of one model family | `dumb_verifier.py` passes |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Two different layer stacks with the same dispersion relation. Repeating cells with 9 layers of material A and 6 of B, drawn as rings"></picture>

## The question

A periodic stack of two materials, such as a photonic crystal, has a dispersion relation that can be measured. Does it reveal the order of the layers?

## The result

Yes, up to rotation and mirror image, if one material appears at most **five** times. At **six** copies the first pairs with the same dispersion relation appear. The paper classifies all of them: with m layers of the other material there are ⌊t²/4⌋ pairs when m = 3t, and none otherwise.

## Why it matters

It draws an exact line between layer orders that this relation reveals and those it cannot.

## Limits

Both phases and the impedance contrast must be variable. Nothing is claimed about finite stacks or about pass bands alone.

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

← [The exact positivity limit at one setting](../../tier-s/04-order-three-positivity/README.md) · [The fewest one-colour rectangles](../../tier-s/06-monochromatic-rectangles/README.md) →

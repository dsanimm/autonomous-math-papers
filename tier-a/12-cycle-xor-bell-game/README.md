[← All papers](../../README.md#the-12-papers) · Combinatorics and probability

# A game that needs bigger quantum systems

**The size of the quantum system needed goes up and down as one weight changes.**

Paper: *Dimension-four transition intervals in a two-range cycle XOR Bell game* · [**Read the PDF**](paper.pdf) · [LaTeX source](paper.tex)

| Internal model score | Second model family | Checking script |
|---|---|---|
| Not scored | Confirmed by Gemini Neon from first principles, see the [report](../../docs/RECOVERY_WAVE1_REPORT.md) | `dumb_verifier.py` passes |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="A game that needs bigger quantum systems only at certain settings. Best score in a two-player game on a 16-cycle. Shaded weights need four-dimensional quantum systems, all other positive weights two"></picture>

## The question

In a cooperative game two separated players share an entangled quantum system. How large must it be to reach the best possible score, as the weight of one kind of question changes?

## The result

On a cycle of length 4m the needed local dimension rises from two to four and back on **exactly m−1 separate intervals** of the weight. The best classical strategy changes type only once.

## Why it matters

It shows a rich quantum pattern in a game whose classical side is simple.

## Limits

The result concerns exactly optimal play. Nothing is claimed about noise.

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

← [When telling the truth wastes privacy](../../tier-a/11-approximate-local-dp/README.md)

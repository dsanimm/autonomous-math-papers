[← All papers](../../README.md#the-12-papers) · Approximation and optimisation

# Planned steps when almost half are lost

**When varying the step size helps, if an adversary may erase almost half the steps.**

Paper: *Variable gradient steps under bare-majority erasures* · [**Read the PDF**](paper.pdf) · [LaTeX source](paper.tex)

| Internal model score | Second model family | Checking script |
|---|---|---|
| Not scored | Confirmed by Gemini Neon from first principles, see the [report](../../docs/RECOVERY_WAVE1_REPORT.md) | `dumb_verifier.py` passes |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="When mixing step sizes beats a constant step. Best achievable final error when almost half the steps can be lost, relative to the best constant step"></picture>

## The question

You plan 2k gradient steps in advance, and up to k−1 of them may be lost. Is it better to vary the step size than to use one constant step?

## The result

With 4 steps varying always helps. With 6 it helps only when the condition number is below about **1.2337**. With 8 or more it **never** helps, and the constant step is the only best choice.

## Why it matters

It settles when a planned schedule can be made robust to lost updates.

## Limits

Quadratic functions, and exactly this level of loss. A separate check showed that the simple structure breaks down when one more step survives.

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

← [Heavy-ball optimisation that never settles](../../tier-a/09-heavy-ball-period-three/README.md) · [When telling the truth wastes privacy](../../tier-a/11-approximate-local-dp/README.md) →

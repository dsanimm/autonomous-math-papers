[← All papers](../../README.md#the-12-papers) · Combinatorics and probability

# When telling the truth wastes privacy

**The best way to spend a small privacy allowance is not always to reveal the input now and then.**

Paper: *Optimal approximate local differential privacy channels* · [**Read the PDF**](paper.pdf) · [LaTeX source](paper.tex)

| Internal model score | Second model family | Checking script |
|---|---|---|
| Not scored | Confirmed by Gemini Neon from first principles, see the [report](../../docs/RECOVERY_WAVE1_REPORT.md) | `dumb_verifier.py` passes |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Simply telling the truth sometimes wastes the privacy allowance. How much less error the optimal private channel makes than the simple mixture, as the allowance δ grows"></picture>

## The question

Under approximate local privacy a small allowance δ may be spent freely. A common recipe reveals the true input with probability δ. Is that optimal?

## The result

Not always. For inputs in equal groups of size m, where confusing two inputs costs 1 across groups and 1+w within a group, and for 0 < δ < 1, the recipe is strictly worse **exactly when 1 < e^ε < w(m−1)**. The paper gives the best channel and its exact error.

## Why it matters

Designers of private data collection can check in one line whether the simple recipe is good enough.

## Limits

A specific family of loss functions with 0 ≤ w ≤ 1 and a single private report.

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

← [Planned steps when almost half are lost](../../tier-a/10-erased-gradient-steps/README.md) · [A game that needs bigger quantum systems](../../tier-a/12-cycle-xor-bell-game/README.md) →

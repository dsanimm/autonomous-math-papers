[← All papers](../../README.md#the-12-papers) · Dynamics and waves

# Closing a chain of oscillators into a ring

**The exact load at which adding a link can destroy synchrony.**

Paper: *How much load survives closing a Kuramoto path? Sharp radii for multiple windings* · [**Read the PDF**](paper.pdf) · [LaTeX source](paper.tex)

| Internal model score | Second model family | Checking script |
|---|---|---|
| 8.2 / 10 | Confirmed by Gemini Neon from first principles, see the [report](../../docs/RECOVERY_WAVE1_REPORT.md) | `dumb_verifier.py` passes |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="How much load an oscillator chain can carry when it is closed into a ring. Largest load per link that always leaves at least p steady synchronised states"></picture>

## The question

Adding a link to a network of coupled oscillators, such as a simple power grid model, can destroy synchrony. How much load can a chain carry and still be safe when it is closed into a ring?

## The result

For chains of m ≥ 6p links the paper gives the exact load limit below which at least p tightly synchronised states always survive, and all load patterns at the first failure. Over all lengths, and for any closing link at least as strong as the others, at least one state survives up to a load of about **0.672873**.

## Why it matters

It is a simple safety number for a well-known paradox, in which an extra line makes a network worse.

## Limits

Only states whose phase differences stay below 90 degrees are counted. Others may exist. Priority is provisional.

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

← [How good can the k-th best outcome be?](../../tier-a/07-martingale-extreme-ranks/README.md) · [Heavy-ball optimisation that never settles](../../tier-a/09-heavy-ball-period-three/README.md) →

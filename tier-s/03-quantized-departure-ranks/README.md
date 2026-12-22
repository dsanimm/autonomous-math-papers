[← All papers](../../README.md#the-12-papers) · Scheduling and allocation

# Coarse advance notice, used well

**Where you draw the group boundaries matters exponentially.**

Paper: *Quantized departure ranks in online load balancing* · [**Read the PDF**](paper.pdf) · [LaTeX source](paper.tex)

| Internal model score | Second model family | Checking script |
|---|---|---|
| 8.7 / 10 | Not yet. Checked by separate sessions of one model family | `dumb_verifier.py` passes |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="The same amount of advance notice, used better. 24 machines leave one by one. The scheduler only knows which of four groups each machine leaves in"></picture>

## The question

A load balancer knows only roughly when each machine will leave, as one of k groups. How should the group boundaries be chosen to keep the highest load low?

## The result

The paper gives an exact recursion for the best worst-case load. With the best boundaries, any fixed capacity c above 1 supports a number of machines that grows **exponentially** in k. With equal groups it grows only **linearly**.

## Why it matters

How partial information is divided can matter far more than how much there is.

## Limits

Work can be split freely between machines, the announced groups are always truthful, and the order inside a group is the worst possible.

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

← [Same local patterns, opposite stability](../../tier-s/02-delay-equation-stability/README.md) · [The exact positivity limit at one setting](../../tier-s/04-order-three-positivity/README.md) →

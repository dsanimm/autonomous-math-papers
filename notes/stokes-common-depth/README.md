[← All mathematics](../../README.md#research-notes)

# One depth bound for every Stokes instability band

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="At order 98,304 a sign change forces a zero between 1.985346 and 1.9854. All orders have their deep-water signs from 1.9854 onward at finite depth."></picture>

A small periodic water wave can be unstable to disturbances with many different frequencies. Each band has a leading coefficient that tells us whether it opens at small amplitude. A zero of that coefficient leaves higher-order effects undecided.

**One depth bound works for every band.** With wavelength 2π, choose any finite depth h ≥ 1.9854 and any order p ≥ 2. The leading longitudinal coefficient is positive for p = 2 and has sign (−1)ᵖ⁻¹ for p ≥ 3. By [Berti, Corsi, Maspero and Ventura, Theorem 1.2](https://arxiv.org/pdf/2405.05854v3), the chosen band opens at sufficiently small positive amplitude. How small depends on **both p and h**.

Let H be the infimum of depths above which all these coefficients stay nonzero. The sign at order 98,304 reverses between the endpoints, so **1.985346 < H ≤ 1.9854**. The exact value and whether a last zero exists remain open.

### How the proof reaches infinitely many orders

1. [The reduction](proof.md) turns a sum over paths into a scalar recurrence. It also gives the fixed-order deep-water expansion.
2. [The deep-water argument](explicit.md) covers h ≥ 11.5. On the compact range down to 2, interval arithmetic covers low orders. A multiplier and bounds on the discarded tail extend the argument to arbitrary order. A [second calculation](independent.md) uses a different mesh and shares some mathematical inputs.
3. [The lower strip](depth.md) reaches 1.9854 and supplies the opposite sign below it. The stationary point of a related function near 1.98538 does **not** establish a sharp threshold.
4. [The amplitude analysis](amplitude.md) gives a sufficient rate for finite lists only on [2, 11.5]. At large finite depths the fourth local pair closes at an amplitude asymptotic to √20 e⁻ʰ. Other instabilities can coexist. A single positive interval working for all orders at one fixed depth remains an open question.

See the [precise statement](claim.md) and [comparison with prior work](prior.md). In particular, finiteness at each fixed order allows the last exceptional depth to depend on that order.

### Reproduce the calculation

Run in this directory with Python 3.12 and assertions enabled. The two receipts are [the original subdivision](checks/certificate.json) and [the second calculation](checks/independent.json).

```sh
python -m pip install mpmath==1.3.0 python-flint==0.9.0
python -B verify.py
```

Allow several minutes. The script regenerates the original receipt in temporary storage, compares both calculations to their saved results, then runs the depth and amplitude checks. The modules named in the supplements live under [checks](checks/). Use `--baseline-only` for the original calculation through h ≥ 2 and its finite extension. The checks cover arithmetic in the proof. They rely on the analytic reduction, inductions and tail estimates.

[Proof in LaTeX](paper.tex) · [Verification script](verify.py) · [Outside check and corrections](review.md)

The manuscript is supplied as uncompiled LaTeX. An AI model from another family reviewed the mathematics. Human review and priority remain open.

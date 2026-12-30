[← All mathematics](../../README.md#research-notes)

# The same steps can decay or grow

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Two short and two long steps alternate in the first cycle and are grouped in the second. Alternation decays. Grouping permits exponential growth."></picture>

A time-stepping method can make a decaying system grow. In the example above, each cycle advances the same amount of time using the same four steps. Only the order changes.

For the Douglas–Rachford alternating direction implicit method, a two-step test can miss instability in longer cycles. Even a cap arbitrarily close to one on the ratio between neighbouring steps allows a growing example. The matrices and period may depend on the cap. The exact alternating criterion in this note applies to the **common stiff limit of fixed matrices**.

[Statement and example](claim.md) · [Proof](proof.md) · [Outside check and corrections](review.md) · [Exact arithmetic](verify.py)

Run `python -B verify.py` in this directory with Python 3. The script uses only the standard library. It verifies the finite example by rational determinant inequalities. The general result requires the proof.

Priority remains open. No human expert has reviewed the note.

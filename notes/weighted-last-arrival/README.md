[← All mathematics](../../README.md#research-notes)

# Saving a mark for the last arrival

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Moving larger weights later can reduce risk. Weights 5, 4, 3, 2, 1 gives 1/5. Weights 1, 2, 3, 4, 5 gives 33/235"></picture>

An adversary secretly chooses between one and K occupied time slots. Given the count, each possible set of slots has probability proportional to the product of its weights. You see arrivals one at a time and may mark K − 1 of them. You lose if you miss the last one.

**After you skip one arrival, you can mark every remaining arrival.** That observation reduces the problem to deciding when to skip. The proof describes all achievable upper bounds on the loss for each possible count, using one inequality for each set of K − 1 barriers among the first n − 1 positions.

Moving larger weights later weakly helps a randomized selector. This ordering result survives smaller mark budgets. The full description by barriers uses exactly K − 1 marks.

### Check the example

Run `python -B verify.py` here with Python 3.12 and assertions enabled. Only the standard library is needed. The script checks the policy losses and matching lower bounds in 84 games by exact rational arithmetic, including both five-slot examples.

[Proof in LaTeX](paper.tex) · [Verifier](verify.py) · [Certificate](certificate.json) · [Outside check and corrections](review.md)

This archival note has an independent AI review. The revised LaTeX source is uncompiled. Human review and priority remain open.

[← All mathematics](../../README.md#research-notes)

# When adaptive batching raises regret

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="The first gap at delay budget three. Rounds 1 to 9 gives 0. Round 10 horizon gives 1/64"></picture>

Two experts always predict opposite bits. The learner forecasts a whole batch before seeing its labels. A batch of length b costs b(b − 1)/2 units of delay.

An adversary may commit to all batch lengths before play or choose each next length after seeing earlier labels. **At ten rounds and total delay three, adaptation raises minimax regret by 1/64.** At delay budgets zero, one and two it never helps. For budgets D ≥ 3, a horizon of at least 4D − 2 rounds suffices for a positive gap.

Why can the difference appear? The adversary can use the imbalance of earlier labels to choose between one triple with singletons and three pairs. Each choice costs three. The comparison allows the schedule to depend on the labels.

### Check the example

Run `python -B verify.py` here with Python 3.12 and assertions enabled. Only the standard library is needed. The certificate checks 4,225 adaptive game states. The script also enumerates the committed schedules for delay three through ten rounds and checks the difference using exact fractions.

[Proof in LaTeX](paper.tex) · [Verifier](verify.py) · [Certificate](certificate.json) · [Outside check and corrections](review.md)

This archival note has an independent AI review. The revised LaTeX source is uncompiled. Human review and priority remain open.

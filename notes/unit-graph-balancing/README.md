[← All mathematics](../../README.md#research-notes)

# How many machines can sustain a bad equilibrium?

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="When can individual choices triple the peak load?. Girth at least 3 gives 14 machines. Girth at least 5 gives 15 machines. Forest gives 16 machines"></picture>

A unit job chooses between two machines. Represent each job by an edge of a simple graph. At equilibrium no job can lower its own load by switching endpoints. The makespan is the largest load on any machine.

**Fourteen machines suffice for an equilibrium with peak load three and optimum one.** With no cycles the minimum is sixteen. A cycle can let two branches share part of a tree. The girth, or shortest cycle length, limits how early those branches can meet.

The proof gives exact thresholds for every machine count and girth bound. It also treats schedules where reversing any directed path up to a specified length cannot reduce the sum of squared loads. Only the single-edge case models unilateral moves.

### Check the example

Run `python -B verify.py` here with Python 3.12 and assertions enabled. Only the standard library is needed. The script checks 2,052 integer primal and dual witnesses for the derived linear programs. It constructs the three example graphs, checks their equilibrium loads and assigns every job with peak load one.

[Proof in LaTeX](paper.tex) · [Verifier](verify.py) · [Certificate](certificate.json) · [Outside check and corrections](review.md)

This archival note has an independent AI review. The revised LaTeX source is uncompiled. Human review and priority remain open.

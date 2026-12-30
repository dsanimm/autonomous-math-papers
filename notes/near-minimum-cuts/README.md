[← All mathematics](../../README.md#research-notes)

# Unequal paths can give more small cuts

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="A longer path can create more near-minimum cuts. Path lengths 2, 3, 3 gives 30 shores. Path lengths 2, 2, 4 gives 32 shores"></picture>

Put the two terminals of a connected simple graph on opposite sides. How many choices of the side containing the first terminal cut at most two edges more than the minimum?

**Balancing the path lengths can lose.** In the example, both graphs have minimum cut three and five other vertices. A path must change sides an odd number of times. With two extra crossings, one path can change sides three times. A longer path offers more places for these crossings.

The paper reduces the extremal problem to paths and leaves. For even excess the leaves can be absorbed. For excess two and connectivity at least three, at most fifteen length lists suffice. At connectivity two the optimal length gap can grow on the order of the square root of the vertex count.

### Check the example

Run `python -B verify.py` here with Python 3.12 and assertions enabled. Only the standard library is needed. The verifier checks 596 rows using the reduced candidate lists and enumerates shores on small witnesses. The two examples each have 32 possible shores, counted directly.

[Proof in LaTeX](paper.tex) · [Verifier](verify.py) · [Certificate](certificate.json) · [Outside check and corrections](review.md)

This archival note has an independent AI review. The revised LaTeX source is uncompiled. Human review and priority remain open.

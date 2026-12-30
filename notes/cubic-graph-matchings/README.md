[← All mathematics](../../README.md#research-notes)

# Which vertices leave a perfect matching?

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Deleting a vertex and its three neighbours leaves at most two exposed vertices at deficiency zero and four at deficiency two. Deficiency four or more rules out success."></picture>

Every vertex of a cubic graph has three neighbours. Remove a vertex and those neighbours. Can the remaining vertices be paired along edges, with each vertex in exactly one pair? [Chen, Lu and Zhang](https://arxiv.org/abs/2508.21471) ask how to list every vertex that passes this test.

**One maximum matching can serve all the tests.** Let d count the vertices it misses. At d ≥ 4 no deletion works. Otherwise the restricted matching needs at most one augmenting path for d = 0 or two for d = 2. This gives deterministic O(n²) total time on simple cubic graphs using the linear-time blossom primitive specified in the proof.

For a connected bridgeless planar cubic graph, one sparse factorization serves every query. The randomized method takes O(n³ᐟ²) field operations and O(n log n) field words. It has no false positives. The error bound vanishes when the odd field size grows faster than n². With a planar embedding, the deterministic method also counts the remaining matchings in O(n³ᐟ²) **rational operations**. Bit cost and practical runtime are separate questions.

### Try the small examples

Run `python -B verify.py` here with Python 3.12 and assertions enabled. Only the standard library is needed. The examples include the Petersen graph, two bridged graphs, a failing distance-two shortcut and exact planar counts. The script checks decisions and counts on small inputs. It does not implement the linear-time search primitive or reproduce the historical speed study.

[Proof in LaTeX](paper.tex) · [Verification script](verify.py) · [Outside check and corrections](review.md)

The manuscript is supplied as uncompiled LaTeX. An AI model from another family reviewed the mathematics. Human review and priority remain open.

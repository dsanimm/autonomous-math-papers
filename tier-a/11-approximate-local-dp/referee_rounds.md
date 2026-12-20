# Blind mathematical assessments

Three separate Codex delegates used gpt-6.3-astra with high reasoning effort. Each received the specified material without earlier reports or an expected verdict. These are same-model assessments in separate contexts. They establish neither external peer review nor priority. The first round addressed the graph-distance special case. Rounds two and three examined the general theorem. Reports below are verbatim.

## Round 1

[Blind mathematical review of finite-channel theorem](t3-thread://v2/bb164938-acb8-45e3-9050-dde496e288ca/thread:delegated-task:command%3Amcp%3A59221716-56be-4ff5-a4d6-e400b715cf6c%3Adelegate-task%3Adfa62727-01bb-4780-b5bf-1e5db5717b14)

The referee saw only [the theorem outline](outline.txt).

**ACCEPT — the proposed minimax theorem is correct as stated.** Priority remains unverified.

- **Symmetry.** Automorphism averaging preserves approximate DP by convexity and cannot increase maximum risk. The three entry classes are exhaustive, and expected distance is \(kb+2hc=1-a+hc\).
- **Event counts.** All four necessary inequalities hold without ordering assumptions. Under \(a\ge b\ge c\), the cross-part hockey-stick divergence has exactly the two stated potential positive contributions, with multiplicities \(1\) and \(h\). The remaining contributions are nonpositive. The same-part formula is also correct.
- **Upper bounds.** For \(A\ge h\), both singleton bounds yield the claimed bound on \(a\), and the objective coefficient \(1-h/A\) is nonnegative. For \(A<h\), I independently verified the elimination giving \(Ha-Gc\le kd-(h-A)\), the identity for \(B\), and \(G/H>h\). The two objective lines therefore have opposite slopes, and their intersection gives the claimed second bound. The first bound follows independently from normalization and the cross event.
- **Attainment.** Both constructions normalize correctly. In the second regime, the stated bounds imply \(a\ge b\ge Ac\ge c\ge0\), establishing sufficiency of the reduced privacy constraints.
- **Boundaries.** \(d=0\) recovers the pure optimum, \(d=1\) permits identity, \(A=1\) yields risk \(1-d\), and \(A=h\) is covered correctly. The \(m=2\) case always falls in the first regime. Ties between the two lower bounds cause no gap.

The strict improvement over the pure-channel mixture follows because both candidate values of \(c\) are strictly below \((1-d)/F\) in the specified interior regime, while the objective decreases strictly with \(c\).

No counterexample or substantive proof gap found.

**Author response**

The proof was extended to the loss interval from Hamming to graph distance. The full paper adds dual weights, an exact comparison with arbitrary pure-channel mixtures, and the switch formula.

## Round 2

[Blind review of the two-cost local privacy manuscript](t3-thread://v2/bb164938-acb8-45e3-9050-dde496e288ca/thread:delegated-task:command%3Amcp%3A59221716-56be-4ff5-a4d6-e400b715cf6c%3Adelegate-task%3Affbb3b8d-944c-41fb-88c2-90e433dfabdd)

The referee saw only [the full manuscript](paper.tex).

**ACCEPT**

The full theorem is mathematically sound for every \(w\in[0,1]\). I found no substantive defect in the proof.

- **Reduction and arbitrary decoders.** Postprocessing correctly reduces arbitrary private messages followed by randomized reconstruction to channels on \(X\). Symmetrization preserves privacy and cannot increase worst-case risk. The three orbit probabilities exhaust the resulting channels.
- **Privacy characterization.** The four inequalities are necessary without ordering assumptions. Under \(a\ge b\ge c\), the positive-part calculation establishes sufficiency for every event. Consequently, using the unordered relaxation for the converse introduces no circularity.
- **Optimality and dual certificates.** The eliminated LP rows are correct. In the difficult regime \(A<s\), the identity \(G-AH=B>0\) and inequality \(G/H>h\ge s\) establish the required opposing slopes. The proposed construction satisfies normalization, ordering and all privacy inequalities. All three dual certificates have the stated denominators, nonnegative weights, correct objective normal and matching primal value.
- **Mixture gap and switch.** The lower bound survives arbitrary randomized decoding, even with the branch disclosed. Evaluating at the decoded pure branch’s worst input is sufficient. Subtraction gives the claimed sharp gap, strict positivity region and unique interior maximizer. The binding-event interpretation follows directly from the difference between the union and individual event inequalities.
- **Boundaries and arithmetic.** The cases \(A=1\), \(A=s\), \(w=0\), \(w=1\), \(m=2\), and \(\delta\in\{0,1\}\) are consistent. The worked example correctly yields \(c_E=8/195\), \(c_U=4/105\), risk \(164/195\), mixture risk \(168/195\), and switch \(2/9\). The reported grid cardinality is also correct.

The analytic proof stands independently of the computational checks. I did not reproduce those checks or independently establish priority. Neither limitation changes my mathematical verdict.

**Author response**

No proof changes were requested. The reviewed manuscript was retained for the certification round.

## Round 3

[Blind certification review of local privacy proof and verifier](t3-thread://v2/bb164938-acb8-45e3-9050-dde496e288ca/thread:delegated-task:command%3Amcp%3A59221716-56be-4ff5-a4d6-e400b715cf6c%3Adelegate-task%3Aa43f672e-2fca-450e-b252-426ce87710d0)

The referee saw the full manuscript, verifier, Rust source, falsifier and replay generator, with access to run the verifier.

**ACCEPT**

I found no mathematical error or invalid certificate logic.

- **Arbitrary mechanisms.** Symmetrization preserves event-level privacy and cannot increase worst-input risk. The converse uses necessary inequalities without imposing an unjustified probability ordering.
- **Privacy and attainment.** The four event inequalities are sufficient under the constructed ordering. Both branches establish normalization, nonnegativity, ordering and privacy.
- **Optimality.** The eliminated LP rows, identity \(G-AH=B\), slope argument and explicit nonnegative dual weights are correct. The proof covers \(A=1\), \(A=s\), \(m=2\), both endpoints of \(\delta\), and the event-switch tie.
- **Mixture gap.** The lower bound remains valid with arbitrary postprocessing and disclosure of the independent branch coin. Subtraction gives the claimed strict region and unique interior maximizer.
- **Computational evidence.** The permitted exact certificate replay returned `verified`. The 1,215-instance panel is consistent with its generator. The Rust determinant signs, integer scaling, event divergences and primal-dual equalities are correct on inspection. The unrestricted LP correctly models positive-part event excesses, and its parameter loops yield 600 cases.

I did not rerun the Rust search or numerical LP under the review restrictions, so their reported execution results remain independently unconfirmed. The analytic proof does not depend on them. Priority remains provisional.

**Author response**

No changes were requested. The final reviewer replayed the exact panel. The empirical runs were performed by the authoring agent.

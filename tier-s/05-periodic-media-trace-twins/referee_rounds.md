# Blind mathematical reviews

Three sequential anonymous reviews were requested for this paper. Each ran in a fresh ephemeral Codex CLI 0.179.0 process. All three reported gpt-6.3-astra, high reasoning effort and exit code zero. The [runner](referee.py) supplied a neutral request for a verdict, with no prior verdicts or acceptance target. Blindness here means separate contexts and instructions to use only the supplied text within a shared checkout. These are same-model assessments by inspection. No reviewer was asked to run the verifier or establish historical priority.

~~~text
codex exec --skip-git-repo-check --ephemeral -m gpt-6.3-astra -c model_reasoning_effort="high" -
~~~

The first session read the [preliminary proof brief](brief.txt) with the then-current symbolic core. The second read the anonymous TeX draft. The third read the final TeX, complete verifier and certificate. The runner now reads the current files. Earlier drafts were not retained. The outputs below are verbatim.

## Round 1 | MINOR

Added the degenerate reductions, explicit integer matrices and balanced census, primitive balanced construction and dilation proof. The preliminary core was extended to replay the balanced exclusions.

~~~text
**Verdict: MINOR**

The main classification appears mathematically sound. I found no functional defect in the symbolic elimination or parametrization. The additional minimal-length assertions need reproducible supporting evidence.

### Mathematical assessment

- **Trace reduction.** The open-set argument is valid. Away from vanishing sines and equal impedances, the three trace coordinates vary independently. Scaling and density extend the identity to arbitrary complex matrices.
- **Subset criterion.** Correct. For a subset of size \(s\) with \(q\) cyclic transitions of each orientation, the corresponding monomial in \(B\) is
  \[
  B_{11}^{s-q}B_{22}^{k-s-q}(B_{12}B_{21})^q.
  \]
  This recovers precisely the proposed statistics. The deck reductions through six follow.
- **Symbolic elimination.** The branching is exhaustive. After cancelling identical formal sums, every numerical specialization giving equal multisets must match the selected surplus vector to some remaining deficit vector. The coordinate elimination correctly parametrizes the resulting hyperplane, up to an irrelevant common nonzero factor. Dimension decreases strictly. The double-dihedral permutation reduction is also valid.
- **Parametrization.** Direct expansion confirms the proposed equality. Both consecutive-triple decks are \(t+\{u,h,v,v,z,z\}\), and both alternating decks are \(\{t+u,t+h\}\). The counting formula follows by excluding the already selected complementary pair. At \(t=2\), it gives exactly the stated length-12 witness. The primitivity and parameter-recovery arguments survive the midpoint case.

### Required revisions

1. **Justify degenerate symbolic leaves.** The terminal predicate does not enforce the stated inequalities or disjointness. Explicitly prove that \(u=h\), or overlap between the complementary pairs, makes the two words dihedrally equivalent. These cases appear harmless but require explanation for exhaustiveness.

2. **Supply the missing balanced-length computation.** Give the integer matrices, exact enumeration procedure, collision counts and exchange checks for lengths 14 and 16. As independent enumeration checks, Burnside’s lemma gives respectively **133 and 440** balanced binary bracelets before material exchange. A single exact specialization suffices to exclude a candidate coincidence when its traces differ.

3. **Verify the infinite construction explicitly.** Explain why the length-18 substitution produces distinct primitive words even modulo exchange, and why uniform dilation preserves those properties. The cyclic run lengths provide a short proof.

I inspected the algorithm by reasoning without executing it. Its reported successful termination therefore remains computational evidence supplied by the author. The missing details are localized and should be straightforward to resolve.
~~~

## Round 2 | MINOR

Separated visits, dihedral closures and exceptional closures by permutation and dimension. Reported the three exceptional leaves and their dimension. Added the length-12 exchange and shift. The final review received both supplements.

~~~text
**Verdict: MINOR**

The central classification appears mathematically sound. I found no counterexample or substantive error in the analytical arguments. My reservation concerns verification of the computational portions.

**Mathematical checks**

- The reduction from physical transfer matrices to arbitrary complex matrices is valid. The open-image argument, determinant normalization and density extension all work.
- The subset-histogram criterion is exact. The proposed reduced decks suffice for \(k\le6\) by complementation and multiset subtraction.
- The symbolic elimination is logically complete. Cancellation remains valid under specialization, and the proposed pivot parametrization covers the entire rational hyperplane.
- For \(k=4\), comparing \((a,b,c,d)\) with \((a,b,d,c)\) forces \(a=b\) or \(c=d\), recovering precisely the expected dihedral degeneracies. For \(k=5\), the three nonidentity double cosets yield \(2+3+5=10\) first-level branches, consistent with the table.
- The block substitution, degeneracy analysis, primitivity argument and uniqueness proof check out. The counting formula correctly gives \(1,2,4,6,9\) pairs for \(t=2,\ldots,6\), totaling the reported 22.
- The finite sampling argument is valid, including the additional algebraic evaluation at \(r=-1\) and the Fourier indexing.

**Required revisions**

1. Ensure the verifier and JSON certificate accompany the published manuscript. The aggregate node counts alone cannot certify that every surviving leaf satisfies the claimed identity. I could assess the algorithm but could not independently verify its reported execution from the supplied text.
2. Report the number of non-dihedral successful terminal nodes, preferably by dimension, and explicitly distinguish these from branches closed by formal dihedral equivalence. This would make the decisive computational result easier to audit.
3. Provide the explicit rotation or reflection establishing material-exchange equivalence at length 12. This is readily checked and merits a short statement because the distinction determines the minimum-length corollary.

The result is interesting, sharply formulated and supported by an economical proof strategy. Subject to reproducibility of the finite computations, I would recommend publication. Priority and bibliographic accuracy remain unassessed.
~~~

## Round 3 | ACCEPT

No required revisions. Kept the accepted TeX unchanged. The optional observation on periodic gap lists is recorded in REPORT.md.

~~~text
**Verdict: ACCEPT**

The main theorem appears mathematically sound. I found no substantive flaw in the supplied proofs or computational verifier. My assessment is based on reasoning and manual checks, without executing the code.

**Mathematical checks**

- The reduction from physical transfer matrices to arbitrary complex matrices is valid. The open-image argument establishes the determinant-one polynomial identity, and matching letter counts justify subsequent scaling.
- The histogram criterion correctly captures all trace monomials. Complementation and subtraction from unrestricted subset sums establish the sufficiency of the reduced decks.
- The symbolic exhaustion is logically complete. Formal cancellation preserves every specialized solution, branching covers every possible remaining match, and the pivot substitution parametrizes the entire rational hyperplane. The supplied verifier implements these operations correctly by inspection.
- For \(k=4\), comparing \((a,b,c,d)\) with \((a,b,d,c)\) reduces immediately to \(a=b\) or \(c=d\), confirming the reported nontrivial root's two closures.
- The block construction produces precisely the claimed gap bracelets. The normalization, degeneracy exclusions, primitivity argument and uniqueness argument are valid, including the potentially troublesome case \(v=z\).
- The enumeration formula gives \(1,2,4,6,9\) pairs for \(t=2,\ldots,6\), consistent with the supplementary total of 22.
- The balanced exclusion procedure is sufficient because a single unequal evaluation disproves universal equality. The finite sampling argument correctly combines polynomial interpolation with an alias-free Fourier grid.
- I also checked the seven-\(A\) example manually. Its adjacent, consecutive-triple and independent-triple sum multisets agree, confirming the claimed coincidence beyond the classification boundary.

**Computational qualification**

The certificate records aggregate traversal statistics rather than independently checkable leaf witnesses. This is acceptable here because the supplied short verifier reconstructs the entire exhaustion and directly checks every terminal identity. I verified the reported six-gap terminal counts against the supplied arrays, but have not independently reproduced the execution.

**Required revisions:** None identified.

A minor optional improvement would be to state explicitly why a proper power of a binary cell induces a proper repetition of its cyclic gap list. This follows immediately by cutting at corresponding copies of \(B\) in successive periods.

The classification is precise, the computational reduction handles unbounded multiplicities, and the conclusions remain appropriately limited to universal trace equality. Historical priority is outside this assessment.
~~~


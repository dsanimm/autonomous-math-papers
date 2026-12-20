# Independent referee record

Three separate Codex gpt-6.3-astra sessions ran sequentially at high reasoning effort. The executed model and settings were checked for each session and the correction check. Each received a restricted reading list in the shared checkout, with no previous verdicts or author names in its brief. The same third referee closed its own typesetting correction. These are model reviews within a single model family. External peer review and priority remain open. No LLM CLI was used.

## 1. Priority and novelty

[Blind referee on online load balancing priority](t3-thread://v2/bb164938-acb8-45e3-9050-dde496e288ca/thread:delegated-task:command%3Amcp%3A6494689d-a7e0-46ea-947c-565d21a0078f%3Adelegate-task%3Aedafcd60-eedc-4398-9aaf-c8eb00018707)

The referee received the proposed claims and the live DOI results then available in the three query batches, subsequently consolidated into prior_art.json.

**Referee #2 — Weak accept on novelty, conditional on proof correctness.**

No fatal novelty collision appears in the supplied DOI metadata.

The closest competitors are:

- **Aamand, Chen & Indyk**, [Online Bipartite Matching with Degree Information](https://doi.org/10.48550/arxiv.2110.11439). Particularly important because deletion rank equals offline degree in this instance family. Their abstract establishes stochastic optimality using expected degrees. The proposed paper studies adversarial uncertainty within exact degree intervals.
- **Cohen & Panigrahi**, [A General Framework for Learning-Augmented Online Allocation](https://doi.org/10.4230/lipics.icalp.2023.43), and **Lavastida et al.**, [Learnable and Instance-Robust Predictions](https://doi.org/10.4230/lipics.esa.2021.59). Both address prediction-assisted allocation or makespan. Neither abstract identifies the proposed exact bucket-dependent minimax threshold.
- **Liu & Zhan**, [Online fractional hierarchical scheduling](https://doi.org/10.1016/j.cor.2019.104778), and **Liu, Liu & Wong**, [Greedy is Optimal for Online Restricted Assignment](https://doi.org/10.1007/s00224-021-10037-w), warrant particular caution. The supplied records lack abstracts, so theorem-level overlap remains unresolved.

**Scope repair.** Explicitly characterize the information as quantized offline degrees on a nested-neighborhood instance. Concentrate novelty on the exact suffix recurrence, optimal bucket design, explicit asymptotic constant, and exponential-versus-linear separation. Avoid claiming novelty for the underlying deletion construction, degree information, or fractional online allocation.

The asymptotic separation offers the strongest independent contribution. Priority remains provisional given the metadata-only evidence.

**Response.** The paper identifies the offline degree interpretation in Section 1, positions the results against all five named precedents, and confines the contribution to the precise interval model. The limits on full-text priority are retained.

## 2. Proof and counterexample attack

[Blind proof and counterexample audit](t3-thread://v2/bb164938-acb8-45e3-9050-dde496e288ca/thread:delegated-task:command%3Amcp%3A6494689d-a7e0-46ea-947c-565d21a0078f%3Adelegate-task%3Ad8d68a2a-c889-45a8-b803-047ca4191cb5)

The referee received the manuscript and the exact constructor, checker and certificate. The line numbers below describe that draft.

**Verdict — ACCEPT.** No material mathematical gap or counterexample found.

- [Lines 19–25](<local-path>). Randomized minimax is sound. Tape averaging works pointwise against oblivious permutations by convexity. Relabeling preserves worst-case feasibility and yields uniform survivor allocations through the history stabilizer. Last-survivor loads and LP duality follow.
- [Lines 27–45](<local-path>). The exchange argument correctly prioritizes smallest survivor counts. Fractional exports, integer ties, excess suffix capacity and negative outputs all check out. Continuity establishes strict feasibility. Monotonicity justifies retaining only maximal suffix allowance, proving the all-design optimum. Affine branch roots give finite exact termination.
- [Lines 49–75](<local-path>). Integral comparisons hold across both piecewise boundaries. Rounding loses bounded output. The normalized recurrence has geometrically summable errors, and unboundedness excludes zero limiting constant.
- [Lines 77–85](<local-path>). Continuous optimization gives the stated \(V_j\). The product tail and uniform discrete error induction are valid, including small states. Splitting at half the horizon correctly yields \(ALa^k+O_c(a^{k/2})\). No unjustified interchange of maxima and limits.
- [Finite witnesses](<local-path>). [Verifier](<local-path>) passed. Independently enumerated compositions using direct rational job-by-job exports. All three witnesses are uniquely optimal among 253, 1,771 and 245,157 compositions respectively. [Constructor](<local-path>) reproduced every certificate exactly. The example gives \(49/20\) versus \(98638663/61261200=1.610132727\ldots\).

**Optional clarification.** The verifier independently checks certificate arithmetic but shares the generator’s strict-DP recurrence. Distinguish implementation independence from mathematical independence. The separate enumeration above corroborates both.

**Necessary repairs — none.**

**Response.** Section 4 now explicitly identifies the shared recurrence. It also includes the one-missing-boundary consequence and the actual export arithmetic for the four-block example. The final referee checked these additions.

## 3. Final disposition

[Independent final mathematical referee](t3-thread://v2/bb164938-acb8-45e3-9050-dde496e288ca/thread:delegated-task:command%3Amcp%3A6494689d-a7e0-46ea-947c-565d21a0078f%3Adelegate-task%3A798a05ae-8b32-470f-b455-629f329e7a69)

The referee received the updated manuscript in three formats, the consolidated DOI archive, the certificate and the checker.

**MINOR**

The mathematical contribution merits publication as a short note. I found no substantive proof defect.

- The symmetrization correctly handles randomized policies against oblivious permutations. The suffix allowance, strict feasibility criterion and design DP follow from the exchange argument.
- The growth theorem is sound. The continuous comparison yields bounded one-step errors, the normalized limits are positive and finite, and splitting the horizon balances the two errors to give \(O_c(a^{k/2})\). The leading constant \(AL\) is justified.
- The one-pair threshold and its unique optimal placement are correct. I independently recomputed the numerical allowances for all three designs. The exact rational verifier returned `PASS`, including exclusion of strictly better compositions.

**Required correction.** Five occurrences of `\\qquad` in the mathematical displays render as literal “qquad” in the PDF (pages 2–4), including the defining growth recurrences. Replace them with `\qquad` in both sources and regenerate the PDF.

**Contribution and scope.** The supplied DOI evidence supports the distinction from stochastic degree prediction, suggested matchings and parameter-assisted allocation. I found no supplied evidence establishing the same optimized interval model or sharp growth law. Some adjacent scheduling records lack abstracts, so absolute priority remains unverified. The manuscript appropriately limits its claims to truthful rank intervals, divisible jobs and fixed capacity. External acceptance remains uncertain independently of internal validity.

**Response.** Repaired all five doubled backslashes, regenerated TeX from Markdown, compiled the five-page PDF, and checked the extracted text. The same referee verified the correction.

**ACCEPT.** All five typesetting errors are corrected in both source files. The regenerated PDF displays the affected equations correctly, with no stray “qquad” text. No objections remain open.

**Open referee objections** 0. The ACCEPT verdict concerns the reviewed note only.

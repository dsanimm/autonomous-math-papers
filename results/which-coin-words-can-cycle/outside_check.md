> **What this is.** The report of GPT-6.2 Sol, the outside model that checked this result and tried to find faults in it. It was written **before the final corrections**, so some points below were fixed afterwards. The current statement is in [claim.md](claim.md). Files that the report mentions but that are not in this folder were the checker's own working files.

# Referee report — cycles at every coin bias

22 December 2026

All three mathematical conclusions hold. The equal-content result follows routinely from the classical pairwise formula and closely matches published endpoint analysis. The two cycle classifications survived the hand audit and independent exact computation. The claim should define the probability margin and qualify the literature statement.

## 1. Pairwise formula — PROVED

Let \(L=AA-AB\), \(R=BB-BA\), and \(x,y\) be the probabilities of strict first completion by \(A,B\). In \(XY\) use the suffix of \(X\) and prefix of \(Y\), in that order. For a factor-free pair, fair bets targeting \(A\) give \(E[T]=x\,AA+y\,BA\). Bets targeting \(B\) give \(E[T]=x\,AB+y\,BB\). Disjoint blocks give a geometric tail bound on the stopping time, and before stopping at most the target length many wagers can carry a nonzero stake at any time. Optional stopping applies for each fixed interior bias. Each target can win by filling the opening tosses, so \(x,y>0\). Simultaneous completion would make one target a suffix of the other.

To justify positivity, begin with history \(B\) and initialize a fair wager for each suffix of \(B\) matching a proper prefix of \(A\). The initial amount is \(BA\). No initialized wager has completed, since \(A\) is not a factor of \(B\). Stop at the first \(A\). The terminal amount is \(AA\), so the mean additional time is \(AA-BA>0\). Interchanging names gives \(BB-AB>0\). Therefore \(L+R>0\), and \(xL=yR\) yields \(x=R/(L+R)\), \(y=L/(L+R)\). The arrow from \(A\) to \(B\) uses \(R-L>0\).

Unequal lengths are allowed. If \(S\) is a proper factor of \(T\), it always finishes by the time \(T\) does, and opening with \(S\) gives a positive chance of strict victory for \(S\). The long word's strict-win probability is zero. Ties have positive probability exactly when \(S\) is a suffix of \(T\) and occurs nowhere earlier in \(T\). For \(S=0,T=10\), the strict wins are \(q,0\) and the tie probability is \(p\). The proof correctly handles containment outside the formula. An empty word, if admitted at time zero, wins immediately against any nonempty word and lies in no cycle.

An independent absorbing-prefix chain solved for both strict-win probabilities with exact rational elimination. I ran all unordered pairs of nonempty words of length at most four, plus eight selected comparisons, at five rational biases. The 1,550 factor-free pair-bias comparisons matched both brackets and both win probabilities. The 665 containment checks included 180 positive tie probabilities.

## 2. Content and arbitrary cycle size — PROVED

If \(A\) has \(u>v\) ones, where \(v\) is the count in \(B\), containment either prevents \(A\to B\) or is impossible by counts. Otherwise \(AA\ge p^{-u}\), \(AB=O(p^{-v})\), and \(BB=O(p^{-v})\) as \(p\downarrow0\). Thus \(P(A\text{ first})=O(p^{u-v})\to0\). Complementation gives the same result for zeros. Each count can only increase along an arrow, and returning to the starting word forces equality on every arrow of a cycle. This argument allows different lengths and every cycle size. The exact graph through length eight also verified both inequalities on every one of its 51,968 arrows.

## 3. Ordinary constructions in Section 2 — PROVED

For \(A=1^a0^b,\ B=01^{a-1}010^{b-2},\ C=001^a0^{b-2}\), with \(a\ge2,b\ge5\), the matrix omits only each full diagonal word.

| Suffix of | Prefix of \(A\) | Prefix of \(B\) | Prefix of \(C\) |
|---|---|---|---|
| \(A\) | ∅ | 0 | 0, 00 |
| \(B\) | ∅ | 0 | 0, 00 |
| \(C\) | \(1^a0^{b-2}\) | 0 | 0, 00 |

A suffix of \(A\) starting with 0 stays in the terminal run. A suffix of \(B\) starting with 1 lacks \(A\)'s full first run of ones. The only internal start 01 in \(B\) yields 0100, which disagrees with 0101 at \(a=2\) and 011 at \(a\ge3\). The pattern 001 never occurs in \(B\) and occurs only initially in \(C\). The suffix of \(C\) beginning 01 has too many consecutive ones for \(B\). Starting at \(C\)'s full run of ones gives the sole \(CA\) overlap. The smallest member is 1100000 → 0101000 → 0011000 → 1100000.

The following are the recomputed determinants for \(X\to Y,\ Y\to Z,\ Z\to X\) in the proof's order.

| Content | First | Second | Third |
|---|---|---|---|
| General | \(2/q\) | \(2/q^2\) | \(p^{-a}q^{-(b-2)}-2/q-2/q^2\) |
| (2,3) | \(2/q\) | \(1/(pq^2)\) | \((1+2p)/p^2\) |
| (2,4) | \(2/q\) | \(1/q^2\) | \((1+2pq)/(p^2q)\) |
| (3,3) | \(1/(pq)\) | \(2/q\) | \(1/(p^2q^2)-2/q\) |
| (3,4) | \(1/(pq)\) | \(2/(pq^2)\) | \(1/p^2\) |
| (4,4) | \(1/(pq)\) | \(1/(pq^2)\) | \(1/p^2\) |

For the general third edge, multiplying by \(q^2\) gives \(1/(p^a q^{b-4})-2-2q\ge27/4-2-2q>0\) since \(p^2q\le4/27\). The same bound makes the (3,3) third edge positive. The other entries are immediately strict. The script checked all nine overlap entries and certified every edge of the 88 parameter pairs, the five separate triples, and their complements. This covers all 120 qualifying ordered contents with both counts at most 12.

## 4. Ordinary exclusions in Section 3 — PROVED

With either count zero there is just one word. With one 1, put \(w_i=0^i10^{b-i}\). For \(i<j\), the sole cross-overlap containing the 1 is the suffix of \(w_j\) matching the prefix of \(w_i\), namely \(0^i10^{b-j}\). Full-word weights cancel and proper self-overlaps consist of zeros. Therefore \(D(w_i,w_j)=-p^{-1}q^{-(b-j+i)}+O(1)\) near \(p=0\). Arrows can only decrease the index. Complementation covers one 0. The index property was also checked exactly for \(1\le b\le12\).

The exact (2,2) arrows are below. All other vertices have no outgoing arrow.

| Source | Targets |
|---|---|
| 0011 | 0101, 0110, 1010 |
| 0110 | 1010 |
| 1001 | 0101 |
| 1100 | 0101, 1001, 1010 |

The hand proof's signs for incoming arrows to 1100 are correct. Complementation excludes incoming arrows to 0011. Removing those sources leaves two disjoint directed edges. Hence no cycle of any size is possible.

## 5. Unbordered constructions in Section 4 — PROVED

For the three parameterized words of §4, the complete matrix apart from the full diagonal words is as follows.

| Suffix of | Prefix of \(A\) | Prefix of \(B\) | Prefix of \(C\) |
|---|---|---|---|
| \(A\) | ∅ | 10 | 10 |
| \(B\) | ∅ | ∅ | 100 |
| \(C\) | \(1^{a-1}0^{b-2}\) | ∅ | ∅ |

Every candidate begins at a 1. In \(A\), a proper suffix starting in the initial run has too few leading ones for \(A\). Such a suffix starts 11 or 1000, excluding \(B\)'s 101 and \(C\)'s 1001. The last suffix 10 matches \(B,C\). In \(B\), a suffix starting in the middle run has too few leading ones for \(A\) and starts 11 or 100, excluding \(B\). The second case starts 10010 when \(b=5\), or 1000 when \(b\ge6\), excluding the start 10011 of \(C\). The last suffix 100 matches only \(C\). In \(C\), proper candidate suffixes begin within the final run of ones and only the full run matches the beginning of \(A\). This includes \(a=3,b=5\), giving 11000010 → 10100100 → 10011000 → 11000010 with forward overlaps 10, 100, 11000. General determinants are \(1/(pq),1/(pq^2),p^{-(a-1)}q^{-(b-2)}-1/(pq)\), all strict.

The (4,4) four-cycle has forward overlaps 111000, 10, 110100, 10, and reverse overlaps 10, empty, 10, empty. Each diagonal contains only its full word. Its determinants alternate \(1/(p^3q^3)-1/(pq)\) and \(1/(pq)\), both strictly positive. The script certified the 80 parameter pairs and the explicit four-cycle, plus complements, with overlap equality in every cell. This covers all 97 qualifying ordered contents through counts 12. The balanced family's stated reverse-complement images follow by reversing the run list and complementing symbols. The three images differ from the originals by their starting or ending run patterns, also checked for \(a=b=5,\ldots,12\).

## 6. Unbordered exclusions and (4,4) triangles — PROVED

The zero/one-minority cases inherit Section 3. With two ones, a type-D word has shape \(x_i=10^i10^{b-i}\). A proper border can start only at the second 1 and exists exactly when \(b-i\le i\). For unbordered words a \(D\)-to-\(D\) proper overlap would need \(b-i\le j<b/2\), which is impossible. A \(D\)-to-\(Z\) overlap containing a 1 must use the second 1 of \(x_i\), with at most \(i\) preceding zeros. The prefix of a Z word requires \(b-j>b/2\) zeros before its first 1. Consequently there is no such overlap, while the reverse overlap contains 1 and dominates near \(p=0\). Reversal supplies the other directions. Exact checks found no arrow in the two-one unbordered case for \(1\le b\le12\).

I independently enumerated every finite-case word and proper border, both directions of each cross-overlap, and each exact edge. The receipt contains the full lists, including necessary endpoint candidates and all mixed triangle candidates.

| Content | Unbordered words | Strict arrows | Shortest cycle size |
|---|---:|---:|---|
| (3,3) | 8 | 2 | none |
| (3,4) and (4,3), each | 12 | 7 | none |
| (4,4) | 22 | 30 | 4 |

The three (3,3) candidates for \(D\to Z\) in the proof all fail the one-count test near \(p=0\). Reversal excludes the other cross direction. The six (3,4) candidates for \(Z\to D\) and their zero-count comparisons agree with §5. Only 0010101 → 1010100 survives. After arriving at 1010100 the exact outgoing chain is 0100011 → 0001101, a sink. This excludes every cycle size.

For (4,4), the overlap and edge lists within type D agree. Exactly seven mixed triangle candidates satisfy the \(D\to K\) edge and both necessary cross-type overlap conditions. Four have \(K=11100010\). Three fail the one-count test for \(K\to Y\), and the fourth fails the zero-count test for \(Y\to D\). Three have \(K=11010010\). Two fail the one-count test and one fails the zero-count test. These are exactly the proof's candidates and exclusions. Complementation covers two Z words and the all-Z case. The full exact graph has one eight-vertex cyclic component and no triangle.

## 7. Exhaustive computation through length eight — PROVED

I computed all 129,795 unordered pairs among the 510 nonempty words through length eight, including mixed lengths and contents. For a factor-free pair the script multiplies the determinant by a positive \(p^I(1-p)^J\), collects integer coefficients, and counts distinct interior roots using a signed-remainder Sturm sequence over rationals. An interior root of any multiplicity prevents strict dominance. Endpoint factors are removed only for counting roots. The sign at \(1/2\) determines the sign of a root-free numerator. A zero numerator is a tie. Strongly connected components detect all cycle sizes, and shortest paths back to each possible start establish the minimum sizes. All 44 positive-length contents were covered.

| Length | Ordinary cyclic contents | Unbordered cyclic contents |
|---|---|---|
| 1–4 | none | none |
| 5 | (2,3), (3,2) | none |
| 6 | (2,4), (3,3), (4,2) | none |
| 7 | (2,5), (3,4), (4,3), (5,2) | none |
| 8 | (2,6), (3,5), (4,4), (5,3), (6,2) | (3,5), (4,4), (5,3) |

Each listed ordinary content has a triangle. Unbordered (3,5) and (5,3) each have two cyclic components, both triangles. At unbordered (4,4) the minimum cycle size is four. The graph had 46,648 cross-content arrows. By Part 1 none can close a cycle. The receipt gives triangle counts and a shortest cycle for every cyclic component.

## 8. Margin and minimum length ten — GAP (you can fix it)

For \(A=1111000010,\ B=1011100100\) at \(p=1/10\), the exact linear system gives \(P(A\text{ first})=100000000/199993439\). Its excess above one half is \(6561/399986878=0.0000164030381\ldots\), which rounds to 0.000016 at six decimal places. The difference between the two strict-win probabilities is twice this excess. Suggested wording is “At \(p=0.1\), 1111000010 beats 1011100100 with probability 0.5000164, about 0.0000164 above one half.”

The unrestricted minimum for unbordered all-bias triangles is eight, reached at (3,5) and (5,3). For triangles constrained to balanced content, the minimum is ten. Content (3,3) is acyclic, (4,4) has no triangle, length nine is odd, and (5,5) has the displayed construction. Balanced unbordered cycles of arbitrary size already occur at length eight. This conclusion concerns one common stream and triples that work for every interior bias. I could not attribute the quoted “ten” statement or verify its original hypotheses.

## 9. Prior work through 22 December 2026 — GAP (you cannot fix)

The evidence identifies the known and routine parts. Priority for the two classifications remains unresolved.

- **Guibas and Odlyzko (1981).** Section 1, pp. 188–190, gives Conway's odds, discusses the biased extension, and states Theorem 1.6 for optimal fair-source replies whose suffix matches the initial word's long prefix. It explicitly discusses the early waiting time of words with trivial autocorrelation, the unbordered case. Section 3, pp. 194–195, defines weighted correlations for an independent biased source with a reduced pattern set. Its coefficient for a given overlap is the probability of the unmatched tail of the second word. Dividing that coefficient by the second word's probability gives precisely the reciprocal overlap weight here. Theorem 3.3 gives the corresponding first-occurrence generating-function system. Section 4 returns to optimal strategy for a fair die. [Guibas and Odlyzko, article text](https://www.sciencedirect.com/science/article/pii/0097316581900054)
- **Li (1980) and Conway.** Li's abstract (p. 1171) specifies expected time to first occurrence among a finite family, each pattern's winning probability, and generalization of Conway's leading-number algorithm by martingale stopping. Gardner's October 1974 column, printed p. 124, explains the binary leading numbers and gives \(AA-AB:BB-BA\) as odds in favor of \(B\). Felix p. 2 gives the same orientation for a fair alphabet of size \(q\). The biased reciprocal weights and formula appear explicitly in Drexel–Peng–Richey, Theorem 4, Eq. (6), p. 5. The Li full-text endpoint returned a placeholder, so Li was checked at abstract level. [Li, abstract](https://www.scilit.com/publications/f02e5bb2340fe03d0ee5d9162b9f4f46) · [Gardner, printed p. 124](https://mathwo.github.io/assets/files/penney_game/1974-10-01_Scientific_American.pdf#page=128) · [Drexel–Peng–Richey, p. 5](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v32i4p57/pdf/#page=5)
- **Felix (2006).** The abstract and §1, pp. 1–2, set up a fair \(q\)-sided source and distinct fixed-length words, and discuss nontransitivity and the optimal reply, including uniqueness in the binary case. These results concern a fixed fair source. [Felix, paper](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r35/pdf/)
- **Chen (1989).** This is the closest same-content cycle precedent I found. The opening statement on p. 938 concerns circular orderings of the entire fixed-content class for a shared fair coin, for \(n\ge4\) and \(k\in\{1,2,3,n-3,n-2,n-1\}\) with \(n\ne2k\), where \(k\) counts ones. Theorems 1–3 on pp. 938–939 state the one-, two- and three-1 cases and their complements. Chen prints a length-seven cycle in the three-1 class, and omits the detailed proof for larger lengths in that case. The one-1 result illustrates the effect of the bias requirement, since §3 excludes every all-bias cycle there. Add this citation when describing the nearest predecessors. [Chen, pp. 938–940](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0DF1239AC333F4304561F1808336C413/S0001867800019169a.pdf/a-circular-property-of-the-occurrence-of-sequence-patterns-in-the-fair-coin-tossing-process.pdf)
- **Drexel, Peng and Richey (2025).** EJC 32(4), P4.57 is the journal version. arXiv:2409.19195 was submitted on 28 September 2024. The journal's Proposition 12, p. 7, treats equal-length endpoint limits. Its proof, pp. 13–14, examines leading reciprocal powers. Preprint Proposition 3.5 is worded for arbitrary words. In the factor-free case relevant here, the worse-count word's numerator has lower pole order than the denominator, and complementing and following both counts around the cycle gives Part 1. Thus Part 1 is a routine corollary of classical analysis. The published introduction and §6, pp. 20–22, address pairwise different-length races, bias symmetries and rational functions. The content classifications do not occur in those results. [Journal paper](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v32i4p57/pdf/) · [Preprint, Proposition 3.5](https://arxiv.org/html/2409.19195v1)
- **Riis and Paterson (2026).** Version 2, dated 5 October, §IV-A and Theorem 21 use independent streams with uniform tie-break and give cycles at some biased parameters, allowing a common bias on the separate streams. Section IV-B treats endpoints for that race. Eq. (3) shows that the waiting-time law of an unbordered word depends only on length and one-block probability. Equal-content unbordered words therefore tie in an independent race with random tie-break. The shared-stream comparison retains cross-overlaps. [Riis and Paterson, v2](https://arxiv.org/html/2601.16580v2)
- **Unbordered and nontransitive words.** Cancellation of the equal-content unbordered auto-overlaps, and hence the resulting cross-overlap criterion, is immediate from the pairwise formula. Sturm certification of a finite set of edges is routine. Stark's 1995 abstract, p. 279, asks whether a given source distribution and long target admit a same-length winning reply. This quantifier order lets the reply depend on the source. Dababneh, Elmer and McCulloch (2021), abstract p. 1, gives a specific biased shared-stream pair and a tying bias. Neither yields the simultaneous-bias content classifications. [Stark, abstract](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/first-occurrence-in-pairs-of-long-words-a-penneyante-conjecture-of-pevzner/8F678B67EDC5B19A7593B34406B8A985) · [A Golden Penney Game, abstract](https://cs.uwaterloo.ca/journals/JIS/VOL24/McCulloch/mcc3.html)

Searches combined Penney/Penney's ante with “unbordered,” “nontransitive words,” “cycles,” “all biases,” “every bias,” “minimum length,” and the example words. In the works and indexed mathematical discussions searched, I found no previous statement of the two infinite content classifications or the exceptional (4,4) minimum, and no attributable source for the “ten” remark. This is a bounded search outcome.

## 10. Sentence-by-sentence check of claim.md — GAP (you can fix it)

| Sentence or location | Finding and wording change where needed |
|---|---|
| Opening sentence about one coin and the first appearance | Specify strict first completion on a shared stream. Different-length targets may finish simultaneously. |
| Definition of “beats at every bias” | Compare the two strict-win probabilities explicitly, which preserves the intended convention when ties occur. |
| Opening question | Answered by the three theorem clauses. |
| “Claim (proved)” and equal counts bullet | Supported for every cycle size. |
| Ordinary cycle threshold | Supported for every content. |
| “Three words suffice.” | Supported whenever the ordinary threshold holds. |
| Shortest ordinary example | Correct in the stated cyclic order, with minimum word length five. |
| Unbordered threshold and definition | Supported. Specify a proper nonempty prefix. |
| Three words except (4,4) | Supported, including four as the minimum cycle size at (4,4). |
| “So a minimum length of ten ...” | Correct for balanced shared-stream all-bias triangles. State this consequence with those hypotheses independently of the unidentified source. |
| “Otherwise it is eight” and sample | Correct as the overall minimum over unbalanced contents. Give the arrows explicitly. |
| “Complete hand proof with explicit families.” | Supported. |
| “Exact computation confirms ...” | Supported by the independent coverage here, for positive word lengths through eight and family counts through 12. |
| Strictness and the stated margin | Correct rounded excess above one half. Identify the pair and define the margin as in Part 8. |
| Classical pairwise formula | Correct. Cite Li and Drexel–Peng–Richey, Theorem 4. State the factor-free hypothesis with the formula. |
| Guibas and Odlyzko sentence | The article supports both descriptions. Cite Section 1 for fair-source nontransitivity and Section 3, Theorem 3.3, for the weighted overlap system. |
| “Closest prior work” collectively | Add Chen (1989), opening statement p. 938, for fixed-content Hamiltonian cycles for a shared fair coin. |
| Drexel, Peng and Richey sentence | Correct main scope. Add Proposition 12 and pp. 13–14 because they make Part 1 routine. |
| Riis and Paterson sentence | Correct model distinction. Clarify that the separate streams can have the same bias and ties are broken uniformly. |
| Searches found no classification | Supported as a bounded search outcome. State the source and query scope and leave priority open. |
| Source and scope of “ten” unknown | Accurate for this review. |

## Reproduction

Run **python -B out/referee.py** from the proof folder. The standard-library script saves `checks.json`, including the exact automaton checks, overlap lists, integer numerator certificates, strict graphs, and cyclic components. The script ran serially with one Python evaluation thread. The monitored process peaked at 30,855,168 bytes of working set and the minimum sampled system free memory was 1,851,704 KiB. The Windows process monitor reported up to three OS threads for the interpreter process, including runtime threads. I read the claim and proof and wrote and ran the independent checker. I did not read or run the supplied checker.

> **What this is.** The report of GPT-6.3 Astra, the outside model that checked this result and tried to find faults in it. It was written **before the final corrections**, so some points below were fixed afterwards. The current statement is in [claim.md](claim.md). Files that the report mentions but that are not in this folder were the checker's own working files.

# Referee report on proof.md

| Result | Verdict | Scope |
|---|---|---|
| Theorem 1 | PROVED | Real periods, n >= 2, density <= 5/6 |
| Theorem 2 | PROVED | Both stated minimum periods and density ceilings, n >= 2 |
| Lower bound | PROVED | 6(n-1) for the first class, hence optimal linear order. For either restricted class L >= n already suffices for linear order. |

I found no substantive defect. The upper bounds use the cited computer-assisted results as lemmas. I checked their statements and length guarantees against the supplied v2 text. I did not rerun the paper's SMT certificates. The arguments below make explicit the places where the proof compresses several steps.

## Source check, lines 5-12 and 68, 85

The supplied paper's introduction defines real periods with positive integer multiplicities and arbitrary starting days. Lemma 9 allows increasing any period, with relabeling. Lemma 10 permits every positive integer q. Rotation works directly because a window of length ceil(ell q a) contains at least ell q parent visits, a consecutive segment of the parent's visit sequence. Each child gets at least ell. Section 2, equation (1), gives the asserted potential drop, even though total density can increase.

Table 1 and Lemma 7 cover exactly K tasks at **potential** <= delta, including equality and the minimum-period restriction. Section 4, proof of Lemmas 6 and 7, supplies the periodic-word part. Table 2 lists P8, P9 and P11 with respectively 3,914, 7,831 and 58,792 words and maxima 498, 1,008 and 4,080. Theorems 3-5 give the strict bound 2^(n+1) under the **total density** hypothesis for small n. These are the correct real-period results for all three classes.

## Lemma 1, lines 26-34

For Delta = 0 ordinary folding suffices. Otherwise p <= 2g-1 even when 2g >= N, since then p <= N-1. Even if every input is below T, the artificial endpoint T is only a lower bound for the next available item, never an operand. Each newly inserted item is >= T. Thus ties below T can be taken in the fixed order and ties at T cannot interrupt the prefix.

For p = 2s the fold path collects a_1 through a_s, and the triple path collects b_1 through b_s less a_1, ending with b_s at T. For p = 2s+1 the fold path collects through a_(s+1) at T, while the triple path for s >= 1 collects through b_s less a_1. In both triple cases the count falls by s+1 <= g, including s=1 with no subsequent prefix fold. For p=1 only a_1=Delta occurs, which also covers g=1. The gain formula for the triple follows by subtracting the new minimum from the new total. Thus a folding gain below Delta/3 forces p>=2, g>=2 and x_2-x_1 <= alpha < Delta/3. The triple path gains at least Delta-2 alpha.

## Lemma 2, lines 38-62

Use distinct identities for tied items. Every extraction is in sorted order because each insertion follows all operands just consumed. This remains true when the first triple output is larger than a later fold output. Only the outputs starting at c'_2 need to be mutually nondecreasing. In (a) a reused output must occur among the first 2g extractions, so the stated index test is sufficient. In (b), lines 48 and 50 concern only items actually reused. A surviving earlier output has at least 2g+1 predecessors if its index test fails, and a reused triple output has at most 2g-2 smaller originals. The respective bounds 2A and <4A follow.

1. At line 54 the last extracted ranks through step j on the triple path and step j+1 on the ordinary path are 2j+1 and 2j+2. Since x_2 < 4x_1/3, the second ordinary fold doubles min(x_3,2x_1). Match c'_1 to c_2 and inductively c'_i to c_(i+1), leaving originals fixed. Removing c_1 loses at most one of the 2j+2 witnesses <= r. The remaining matched items are <= 3r/2. This induction applies to all earlier outputs, even unused ones.
2. At line 55 match equal indices instead. The triple side increases entries coordinatewise and takes rank 2j+1 instead of 2j. Both double that value for j>=2. The initial comparison is 3x_2 >= 2x_1.
3. At line 56 if c_j is unused, all later ordinary outputs are unused by creation order and monotonicity. At least 2g-j+1 extracted originals precede c_j. They precede c'_j also, even at equal value since every member of S_N is older. Adding the j-2 earlier ordinary folds on the triple path gives 2g-1 predecessors, impossible. Therefore c_j <= 2A.
4. At line 57 the absent-index convention gives the same result as X>=2r. The definition of A bounds r, and step 1 bounds c'_j.
5. At lines 58-62 the 2j removed items precede the 2(g-j)+1 remaining items through X. At most j of their total are outputs. If c'_j > X the same predecessor count as in step 3 rules out reuse. Thus c'_j <= X <= A+r. A created r is consumed next, and an original r <= c_j is bounded by step 3. In the last case all j outputs precede r, leaving j+1 originals before r. The prefix for w has at least j+2 originals, so w >= r even with ties. This would give r <= A despite r > c_j >= 2x_1 >= 2A, so this last case is in fact impossible.

## Potential, periods and total density, lines 70-72 and 87

Take d_1 to be the largest density as in the paper. Sorted values vary continuously under clipping and folding, including at ties. At zero clipping the state of size 2K has positive second density and no finite index 2K. At clipping d_1 the initial potential is (n-1)d_1 and ordinary folding cannot raise it. Hence both intermediate-value arguments have the stated opposite signs.

The important detail is the temporary potential increase. Use the triple only when ordinary folding falls short. Write H for A in Theorem 1 or the second density at 2K in Theorem 2. Before the triple P <= delta + H/3 by clipping. The triple can add at most x_2-x_1 < H/3 since min(x_3,3x_2) >= x_2. Thus P <= delta + 2H/3 throughout, and the full suffix removes at least H/3 from its starting potential, leaving P <= delta at K. For example, in units proportional to densities, [4,4, thirteen 5s,8] at K=8 has A=4, ordinary gain 1 and an immediate triple increase from 77 to 78. Assuming that every step lowers P would be wrong.

- At K=8, 8H <= delta+H/3 at the maximizing state, hence H <= 5/46 and P <= 125/138 < 1. Folds use x_1 <= P/8, and a triple has N>=10 so x_2 <= P/8.
- At K=9,11, (2K-1)H <= delta+H/3 yields P <= delta(6K-2)/(6K-4), namely 221/250 or 416/465. The bounds 2P/K and 3P/(2K-2) are respectively below 0.197 and 0.166 for K=9, and below 0.163 and 0.135 for K=11. Clipping stays below the original maximum, preserving each period floor.
- Total density may exceed delta in intermediate states. This is allowed. It increases weakly under clipping and every merge, and ends at most K delta/(K-1) < 1 in each class. Thus it never exceeds capacity.

## Length and lower bound, lines 14-18, 68, 74-79, 85-87

Each leaf's visits form a residue class modulo its path product q within the root's visits. Repeating the base word lcm(q) times makes every root count divisible by all its path products, so all rotations reset. Each subtree density is at least kappa times each internal path product.

For Theorem 1, a last binary merge doubles either a singleton's product or a reused child's product. With R=3(n-1), the ordinary bound is 4R. On the triple path, a last triple uses children of product at most max(1,2R) by line 48. A last binary merge above the triple gives at most 8R. Outside the triple the bound is 6R. Removing the factor 3 from triple products leaves powers of two <= 8R/3, so the combined LCM is <= 18R. This gives 54 times 498 = 26,892.

For Theorem 2 the prefix LCM is itself a power of two <= 6(n-1), by monotonicity of the second density. The suffix LCM divides 2^K on the ordinary branch or 3 times 2^(K-2) on the triple branch, including leaves outside the triple. Every complete product divides the product of the two LCMs. Multiplying out gives 3,096,576 and 50,135,040. For 2 <= n < 2K even the cited bound 2^(n+1) fits each linear bound, as checked for every integer in those ranges.

For the lower bound, long windows give d <= occurrences/L by dividing the count over ceil(ell/d) days by window length and taking ell to infinity. Every other positive-density task needs one position per word. To make the limiting argument explicit, put t=6(n-1), d=5/6-1/(12t), and distribute the remaining density equally among the others. Then (n-1)/(1-d)=2t^2/(2t+1)>t-1. Integrality forces L>=t. Five first-task services followed by one rotating other task attain t for this family.

## Independent checks

Both scripts are single-process standard-library Python, run from the review folder. No author code, external certificate files or web services were used.

- `python -B out/search.py` checked 29,574 exhaustive grid inputs plus 12,000 seeded random inputs, 375,410 states total. The grids cover K=2,3,4,5,8,9,11. There were 40,596 zero deltas, 47,295 cases p=1, 133,883 positive even p and 153,636 odd p>1. Of 23,226 eligible Lemma 2(b) branches, 152 raised P temporarily. The search checked 50,674 reused earlier items and 3,618 reused later fold outputs through j=8. No counterexample. No reused triple output was observed, so that subcase rests on the argument above.
- `python -B out/words.py` passed 33 exact rational constructions, including 24 at the density ceilings, with lengths up to 135,168. It also checked 50 small-n round-robin cases, 22 lower-bound witnesses and two invalid controls including a failure first at ell=2. It builds simple base words for these inputs, unfolds rotations and counts all cyclic windows for both clipped and original densities. For an indicator of period L with m visits, it checks dL <= m and ell=1 through m. Increasing ell by m adds at least L days and hence at least m visits. This covers all multiplicities. I stopped the initial slow full-word scan and reran using each indicator's shortest period, preserving every distinct start phase.

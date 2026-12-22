# Cycles of words that hold for every coin bias

## Setting
Independent tosses give 1 with probability p and 0 with probability q = 1−p, 0<p<1. For distinct words A, B, **A → B** ("A beats B at every bias") means: in one common toss sequence, P(A appears strictly before B) > P(B appears strictly before A) for *every* p in (0,1). A *cycle* is W1 → W2 → … → Wk → W1 with k ≥ 3 distinct words (k = 2 is impossible). The *content* of a word is (a,b) = (number of 1s, number of 0s). A word is *unbordered* if no proper nonempty prefix is also a suffix.

**Theorem.**
1. If A → B then A has at most as many 1s and at most as many 0s as B. Hence all words of a cycle have the same content, in particular the same length.
2. A cycle of words of content (a,b) exists iff min(a,b) ≥ 2 and a+b ≥ 5. Three words then suffice.
3. A cycle of unbordered words of content (a,b) exists iff min(a,b) ≥ 3 and a+b ≥ 8. Three words then suffice, except for (4,4), where the shortest cycle has four words.

So the shortest words in any cycle have length 5; in an unbordered cycle, length 8; in a balanced (a=b) unbordered three-word cycle, length 10.

## 0. Tools
For words X, Y let **XY** be the set of nonempty words that are both a suffix of X and a prefix of Y (for X = Y this includes X itself). Give a word with i ones and j zeros weight p^−i q^−j, and use XY also for the sum of the weights.

**Race formula.** If neither of A, B is a factor of the other, then P(A first)·(AA − AB) = P(B first)·(BB − BA), and both brackets are positive. Hence A beats B at p iff
 (1) BB − BA − AA + AB > 0.

*Proof (Li's betting argument).* Before each toss a new gambler stakes 1 at fair odds on B being spelled from that toss on, reinvesting all winnings until a mistake or completion. Stop at the first occurrence of A or B, time T (E T < ∞, bounded increments). If A ended the race, the gamblers still alive hold exactly AB in total: a surviving gambler's matched prefix of B is a suffix of the sequence; if it were longer than A then A would be a factor of B. If B ended it they hold BB. Fairness gives E T = P(A first)AB + P(B first)BB. The same with bets on A gives E T = P(A first)AA + P(B first)BA. Subtract. For positivity: P(A first) and P(B first) are positive (A may fill the first |A| tosses), so the brackets have equal signs. Starting after an occurrence of B, the expected extra time until A is AA − BA by the same argument, and it is positive; likewise BB − AB > 0. The sum of the two brackets equals (AA−BA)+(BB−AB) > 0. ∎

Words of equal length are never factors of each other. If A, B have equal length and are unbordered with the same content, then AA = BB, so
 (2) A → B iff AB > BA for all p.
As p→0 a weight with i ones grows like p^−i, and as q→0 a weight with j zeros grows like q^−j. So for such words
 (3) A → B requires that the largest number of 1s among the words of AB is at least that among BA, and the same for 0s.

**Symmetries.** Exchanging 0 and 1 (and p, q) preserves →, and maps content (a,b) to (b,a). Reversal turns XY into (reversed Y)(reversed X), keeps all weights, and so for unbordered words of equal content it reverses all arrows.

## 1. Content
Let A → B and suppose A has more 1s than B: a > b. A is not a factor of B. If B were a factor of A, B would never appear later than A, contradicting A → B. So (1) applies. The words of AB are prefixes of B, so AA − AB ≥ p^−a − O(p^−b) as p→0, while BB − BA ≤ BB = O(p^−b). So (1) fails for small p, a contradiction. For 0s exchange the symbols. Around a cycle both counts are non-decreasing, hence constant. ∎

## 2. Existence without the border condition
By symmetry let a ≤ b. (All cases with max(a,b) ≥ 5 are covered by b ≥ 5, a ≥ 2, up to exchange.) F denotes p^−a q^−b, the weight of a full word; it cancels in (1).

**a ≥ 2, b ≥ 5.** Take A = 1^a 0^b, B = 0 1^(a−1) 0 1 0^(b−2), C = 0 0 1^a 0^(b−2).
- AA = {A}. BB = {0, B}: a border of length ≥ 2 would begin 01; the only inner place is the suffix 010^(b−2), which begins 0100 while B begins 011 (a≥3) or 0101 (a=2). CC = {0, 00, C}, since C begins 001.
- AB = {0}, since B begins 01 and a suffix of A beginning with 0 is all zeros. BA = ∅: a common word would begin with the full block 1^a, and B's blocks of 1s are shorter.
- BC = {0, 00}, since 001 does not occur in B. CB = {0}: the only suffix of C beginning 01 is 01^a0^(b−2), and B begins 01^(a−1)0.
- CA = {1^a 0^(b−2)}. AC = {0, 00}.

The left side of (1) is
- A→B: 2/q > 0;
- B→C: 2(1/q+1/q²) − 2/q = 2/q² > 0;
- C→A: p^−a q^−(b−2) − 2/q − 2/q² = q^−2 ( p^−a q^−(b−4) − 2 − 2q ). Since p²q ≤ 4/27, p^−a q^−(b−4) ≥ 1/(p²q) ≥ 27/4 > 4 > 2+2q.

**Remaining contents** (a ≤ b ≤ 4, a ≥ 2, a+b ≥ 5). Triples X→Y→Z→X; the sets list proper overlaps only, and omitted sets are empty.

| (a,b) | X, Y, Z | overlaps | X→Y | Y→Z | Z→X |
|---|---|---|---|---|---|
| (2,3) | 10100, 01100, 01010 | XY,XZ,YY,YZ,ZY={0}; ZX={10,1010}; ZZ={0,010} | 2/q | 1/(pq²) | (1+2p)/p² |
| (2,4) | 101000, 011000, 001010 | XY,YY,ZY,ZZ={0}; XZ,YZ={0,00}; ZX={10,1010} | 2/q | 1/q² | (1+2pq)/(p²q) |
| (3,3) | 110010, 101001, 011100 | XY={10}; XZ,ZZ={0}; YX,YY={1}; YZ={01}; ZX={1100} | 1/(pq) | 2/q | 1/(p²q²) − 2/q |
| (3,4) | 1100010, 1010100, 1001100 | XY,XZ={10}; YZ,ZZ={100}; ZX={1100} | 1/(pq) | 2/(pq²) | 1/p² |
| (4,4) | 11001010, 10111000, 10011100 | XY,XZ={10}; ZZ={100}; ZX={1100} | 1/(pq) | 1/(pq²) | 1/p² |

The last three columns are the left side of (1). Worked simplifications using p+q=1:
- (2,3), Z→X: −1/q −1/q −1/(pq²) +1/(pq)+1/(p²q²) = (1+pq−p−2p²q)/(p²q²) = q(1+p−2p²)/(p²q²) = q²(1+2p)/(p²q²).
- (2,4), Z→X: −1/q−1/q²−1/q+1/(pq)+1/(p²q²) = (1−p²+pq−2p²q)/(p²q²) = q(1+2p−2p²)/(p²q²) = (1+2pq)/(p²q).
- (3,3), Y→Z: 1/q−1/p+1/(pq) = (p−q+1)/(pq) = 2/q. Z→X is positive as p²q ≤ 4/27 < 1/2.
- (3,4), (4,4), Z→X: −1/(pq)−1/(pq²)+1/(p²q²) = (1−p−pq)/(p²q²) = q²/(p²q²) = 1/p².

All are positive on (0,1). ∎

## 3. Non-existence without the border condition
**a = 0 or b = 0**: only one word. **a = 1** (b = 1 by symmetry): let w_i = 0^i 1 0^(b−i), 0 ≤ i ≤ b, and i < j. The common words containing the 1: in w_i w_i and w_j w_j only the full word; in w_j w_i the word 0^i 1 0^(b−j), weight p^−1 q^−(b−j+i); in w_i w_j none (it would need j ≤ i). With A = w_i, B = w_j, the left side of (1) is −p^−1 q^−(b−j+i) plus terms bounded as p→0. So w_i → w_j fails whenever i < j; arrows only lower the index, and there is no cycle.

**(2,2).** Proper borders: 1100, 0011 none; 1010 {10}; 0101 {01}; 1001 {1}; 0110 {0}. No arrow enters 1100. The left side of (1) for A → 1100 is −(1100)A − (proper borders of A) + A(1100):
- A=1010: (1100)A=∅, border 10, A(1100)=∅: −1/(pq) < 0.
- A=1001: (1100)A={100}, border 1, A(1100)={1}: −1/(pq²) < 0.
- A=0110: (1100)A={0}, border 0, A(1100)={110}: 1/(p²q) − 2/q, negative for p² > 1/2.
- A=0101: (1100)A={0}, border 01, A(1100)={1}: −1/q −1/(pq)+1/p = (−p−1+q)/(pq) = −2/q < 0.
- A=0011: (1100)A={0,00}, A(1100)={1,11}: tends to −∞ as q→0.

By exchange no arrow enters 0011. So a cycle uses only 1010, 0101, 1001, 0110. There (1010 vs 0101) gives ±(1/(pq²) − 1/(p²q)) and (1001 vs 0110) gives ±(1/q − 1/p), which change sign; (1010 vs 1001) gives 1/p − 1/p − 1/(pq) + 1/(pq) = 0, and by exchange (0101 vs 0110) gives 0. Arrows are possible only inside the two disjoint pairs {1010,0110} and {0101,1001}, so there is no cycle. ∎

## 4. Existence for unbordered words
**a ≥ 3, b ≥ 5** (or exchanged). Take
A = 1^(a−1) 0^(b−1) 1 0, B = 1 0 1^(a−2) 0^(b−3) 1 0 0, C = 1 0 0 1^(a−1) 0^(b−2).
All begin with 1 and end with 0, so a common prefix/suffix word begins with 1, ends with 0 and has length ≥ 2. A begins 11, B begins 101, C begins 1001.
- *Suffixes of A* beginning with 1: 10; 1^i 0^(b−1) 10 with 1 ≤ i ≤ a−1. Equal to a prefix of A: 10 no; i=1 no; 2 ≤ i ≤ a−2 no, since A's first block has a−1 ones; i=a−1 is A. So A is unbordered. Prefix of B: 10 yes; i=1 begins 100, no; i≥2 no. **AB={10}**. Prefix of C: 10 yes; i=1 begins 1000, no; i≥2 no. **AC={10}**.
- *Suffixes of B*: 100; 1^i 0^(b−3) 100 with 1 ≤ i ≤ a−2; B. Prefix of B: 100 no; i=1 begins 100, no; i≥2 no. B is unbordered. Prefix of A: needs a first block of a−1 ones (100 and i=1 fail as A begins 11): **BA=∅**. Prefix of C: 100 yes; i=1 is 10^(b−3)100, which begins 10010 (b=5) or 1000 (b≥6), while C begins 10011: no; i≥2 no; **BC={100}**.
- *Suffixes of C*: 1^i 0^(b−2) with 1 ≤ i ≤ a−1; C. Prefix of C: i=1 begins 1000, no; i≥2 no. C is unbordered. Prefix of B: i=1 begins 100, no; i≥2 no: **CB=∅**. Prefix of A: only i=a−1: **CA={1^(a−1)0^(b−2)}**.

By (2): A→B and B→C because the reverse sets are empty; C→A because p^−(a−1) q^−(b−2) > p^−1 q^−1 (a−1 ≥ 2, b−2 ≥ 3). For a=b=5: 1111000010 → 1011100100 → 1001111000 → 1111000010. The three words are distinct and no two are related by "reverse and exchange 0/1" when a=b: that map sends A to 10 1^(b−1) 0^(a−1), sends B to 110 1^(b−3) 0^(a−2) 10 and C to 1^(b−2) 0^(a−1) 110, none of which is one of A, B, C (first blocks/last blocks differ).

**(4,4).** 10111000 → 11100010 → 10110100 → 11010010 → 10111000. The overlaps in the arrow direction are {111000}, {10}, {110100}, {10}; in the opposite direction {10}, ∅, {10}, ∅. Now use (2). The four words are unbordered. ∎

## 5. Non-existence for unbordered words
A word beginning and ending with the same symbol is bordered. Call a word *type D* if it begins with 1 and ends with 0, *type Z* if it begins with 0 and ends with 1. By (2)–(3):
- (4) If x is D and z is Z, zx contains the word 1 and xz contains the word 0. So **x→z requires xz to contain a word with a 1 in it, and z→x requires zx to contain a word with a 0 in it.**

**min(a,b) ≤ 1**: Section 3.

**a = 2** (b = 2 by exchange): there are no arrows at all. The unbordered D words are x_i = 1 0^i 1 0^(b−i) with b−i > i. A suffix of x_i that is a prefix of x_j (i≠j) starts with 1: 10^(b−i) would need b−i ≤ j, but b−i > b/2 > j; a suffix with both ones is x_i itself. So all overlaps between different D words are empty and they tie; by reversal the same holds for Z words. A Z word is z_j = 0^(b−j) 1 0^j 1. In x_i z_j a word with a 1 would be 0^i 1 0^(b−i) or a suffix of it containing the 1, equal to 0^(b−j) 1 0^(b−i), which needs b−j ≤ i, impossible. So x_i→z_j fails by (4). Since a D word reversed is a Z word and reversal reverses arrows, z_j→x_i fails as well. ∎

**(3,3).** D: 111000, 110100, 110010, 101100 (Z: their reversals). The only nonempty overlaps between different D words are (110010)(101100)={10} and (101100)(110010)={1100}. So D has one arrow, and Z one by reversal. x→z, by (4): suffixes of x that begin with 0 and contain a 1 and begin a Z word:
110100: 0100 → z=010011; 110010: 0010 → z=001011, and 010 → z=010011; 101100: 01100, no; 111000: none.
In these three cases xz has words with at most one 1, while zx contains 11. They fail by (3). By reversal z→x never holds. So there are no cycles.

**(3,4)** (three 1s; (4,3) by exchange). D: 1110000, 1101000, 1100100, 1100010, 1011000, 1010100. Nonempty overlaps between different D words: (1100010)(1011000)=(1100010)(1010100)={10}, (1011000)(1100010)={11000}. Arrows in D: 1011000→1100010→1010100. By reversal, arrows in Z: 0010101→0100011→0001101. Neither has a cycle, so a cycle contains an arrow z→x. By (4) a suffix of z beginning with 1 and containing a 0 must be a prefix of x. The possible pairs are, with the largest number of 0s in zx against xz:
0001011→1011000: 1 vs 3; 0001101→1101000: 1 vs 3; 0001101→1011000: 1 vs 3; 0001101→1010100: 1 vs 2; 0010101→1011000: 1 vs 2; 0010101→1010100: 2 vs 2.
By (3) only 0010101→1010100 can hold. After 1010100 the cycle has no arrow inside D. The suffixes 0100, 010100 of 1010100 begin only the Z word 0100011. From 0100011 the only arrow is to 0001101 (no arrow to D by the list). From 0001101 there is none. So there are no cycles.

**(4,4), no cycle of three words.** D: 11110000, 11101000, 11100100, 11100010, 11011000, 11010100, 11010010, 11001010, 10111000, 10110100, 10101100. Z: 00001111, 00010111, 00011011, 00011101, 00100111, 00101011, 00101101, 00110101, 01000111, 01001011, 01010011. Nonempty overlaps between different D words:
11100010 and 11010010 each {10} into 10111000, 10110100, 10101100; 11001010 {10} into 10111000 and 10110100, and {10,1010} into 10101100; 10111000 {111000} into 11100010; 10110100 {110100} into 11010010; 10101100 {1100} into 11001010.
So the arrows in D are
11100010→10110100, 10101100; 11010010→10111000, 10101100; 11001010→10111000, 10110100, 10101100; 10111000→11100010; 10110100→11010010.
Here 11001010 has no incoming and 10101100 no outgoing arrow, and the other four words form one 4-cycle. So no three-word cycle lies in D. By exchanging 0 and 1, a three-word cycle may be assumed to have exactly two D words: D→K→Y→D with Y of type Z. Go through K. K→Y needs a suffix of K beginning with 0 and containing a 1 to begin Y. Y→D needs a suffix of Y beginning with 1 and containing a 0 to begin D.
- K=10111000: suffix 0111000 begins no Z word.
- K=10101100: suffixes 01100, 0101100 begin no Z word.
- K=10110100 (D=11100010 or 11001010): Y=01000111 or 01001011 (suffix 0100; 0110100 begins none). Prefixes of D that end in 1 and contain a 0: 1110001; 11001, 1100101. None is a suffix of Y.
- K=11100010 (D=10111000): Y begins 00010, 0010 or 010, and ends in 101, 1011 or 10111. This leaves 00010111, 00101011, 00101101, 01001011. For 00010111, 00101011 and 01001011, KY has at most one 1 while YK contains 11, so K→Y fails. For Y=00101101, YD={1,101} has at most one 0 while DY contains 00, so Y→D fails.
- K=11010010 (D=10110100): Y begins 0010, 010 or 010010 and ends in 101, 1011 or 101101. This leaves 00101011, 00101101, 01001011. For 00101011, KY={0,0010} but YK contains 11; for 00101101, KY={0,0010} but YK contains 1101; K→Y fails. For Y=01001011, YD={1,1011} has at most one 0 while DY contains 0100, so Y→D fails.

So there is no three-word cycle, and Section 4 gives one of length four. ∎

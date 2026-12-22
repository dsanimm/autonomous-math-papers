# Proof

## Notation
p=P(1), q=P(0)=1−p, 0<p<1. For a word w, P(w) is the product of its letter probabilities. For words X,Y of the same length n put

  XY = Σ 1/P(u), over all nonempty words u that are both a suffix of X and a prefix of Y.

**Conway's formula** (standard, valid for any p; Li 1980, Guibas–Odlyzko 1981): for X≠Y,
P(X first) : P(Y first) = (YY−YX) : (XX−XY), both sides positive.
So X beats Y iff M(X,Y) := YY − YX − XX + XY > 0. Clearly M(Y,X) = −M(X,Y).

If X and Y contain equally many 1s, the terms for u=X in XX and u=Y in YY are equal and cancel. In that case write XX', YY' for the sums over proper borders only; M = YY' − YX − XX' + XY.

"X beats Y always" means M(X,Y)>0 for every p in (0,1). Swapping letters 0↔1 replaces p by 1−p, so it preserves "always".

## Lemma 1. If X beats Y always, X and Y contain equally many 1s.
Let X have r ones, Y have s ones, r<s. As p→0, YY ≥ 1/P(Y) ≥ p^(−s). Each u counted in YX is a prefix of X, and each u in XX is a prefix of X, so each has at most r ones and YX, XX = O(p^(−r)). Since XY ≥ 0, M(X,Y) ≥ p^(−s) − O(p^(−r)) > 0 for small p. So the word with fewer 1s wins near p=0. By the letter swap, the word with more 1s wins near p=1. Neither beats the other always. ∎

Hence all words of an always-cycle contain equally many 1s.

## Claim 1, lengths n ≤ 4: no always-cycle of any size
It is enough, for each n and each number k of 1s, to give one p and an ordering of the words such that at this p no later word beats an earlier one: then always-relations only point forward and cannot cycle. The cases k=0, n have one word. The letter swap maps k to n−k. Remaining:

- n=2, k=1: 01, 10 at p=1/2. 01·01=4, 10·10=4, 01·10=2 (u=1), 10·01=2 (u=0). M=0.
- n=3, k=1 at p=1/2, order 100, 001, 010. The sums are 100·100=8, 001·001=8, 010·010=10, 100·001=6, 001·100=2, 100·010=2, 010·100=4, 001·010=4, 010·001=2. M(100,001)=8−2−8+6=4; M(100,010)=10−4−8+2=0; M(001,010)=10−2−8+4=4.
- n=4, k=1 at p=1/6 and n=4, k=2 at p=1/6: tables below, in the orders 0001, 0010, 0100, 1000 and 0011, 0110, 1100, 1001, 0101, 1010. Columns list the lengths of the words u in XX', YY', XY, YX. A length-i overlap contributes 1/P(first i letters of the second word).

| X | Y | XX' | YY' | XY | YX | M(X,Y) |
|---|---|---|---|---|---|---|
| 0001 | 0010 | – | 1 | 3 | 1 | 216/25 |
| 0001 | 0100 | – | 1 | 2 | 1,2 | 144/25 |
| 0001 | 1000 | – | – | 1 | 1,2,3 | 204/125 |
| 0010 | 0100 | 1 | 1 | 1,3 | 1,2 | 36/5 |
| 0010 | 1000 | 1 | – | 2 | 1,2 | 84/25 |
| 0100 | 1000 | 1 | – | 3 | 1 | 156/25 |
| 0011 | 0110 | – | 1 | 3 | 1 | 216/5 |
| 0011 | 1100 | – | – | 1,2 | 1,2 | 984/25 |
| 0011 | 1001 | – | 1 | 1 | 3 | 84/25 |
| 0011 | 0101 | – | 2 | – | – | 36/5 |
| 0011 | 1010 | – | 2 | 1 | 1 | 12 |
| 0110 | 1100 | 1 | – | 3 | 1 | 204/5 |
| 0110 | 1001 | 1 | 1 | 2 | 2 | 24/5 |
| 0110 | 0101 | 1 | 2 | 1 | 2 | 0 |
| 0110 | 1010 | 1 | 2 | 2 | 1 | 12 |
| 1100 | 1001 | – | 1 | 3 | 1 | 216/25 |
| 1100 | 0101 | – | 2 | 1 | 1 | 12/5 |
| 1100 | 1010 | – | 2 | – | – | 36/5 |
| 1001 | 0101 | 1 | 2 | 2 | 1 | 12/5 |
| 1001 | 1010 | 1 | 2 | 1 | 2 | 0 |
| 0101 | 1010 | 2 | 2 | 1,3 | 1,3 | 984/25 |

No entry is negative. ∎

## Claim 1, lengths n ≥ 5: an always-cycle exists
**n=5.** A=10100, B=01100, C=01010, two 1s each. Overlaps (common words u):
AA': none. BB': 0. CC': 0, 010. AB: 0. BA: none. BC: 0. CB: 0. CA: 10, 1010. AC: 0.
- M(A,B) = 1/q − 0 − 0 + 1/q = 2/q > 0.
- M(B,C) = (1/q+1/(pq²)) − 1/q − 1/q + 1/q = 1/(pq²) > 0.
- M(C,A) = 0 − 1/q − 1/q − 1/(pq²) + 1/(pq) + 1/(p²q²). Times p²q²: 1+pq−p−2p²q = q + pq(1−2p) = q(1+p−2p²) = q(1−p)(1+2p) = q²(1+2p). So M(C,A) = (1+2p)/p² > 0.

**n=c+3, c≥3.** A=1010^c, B=0110^c, C=001010^(c−2), two 1s each. Let e=1 if c≥4 and e=0 if c=3.
- AA': a border would start with 1, so it is the suffix 10^c; it starts 100, A starts 101. None.
- BB': all-zero suffixes match only 0, since B starts 01. Suffixes 10^c, 110^c start with 1. Sum 1/q.
- CC': all-zero suffixes have length ≤ c−2, and C starts 001: 0, and 00 if c≥4. Other suffixes starting with 0: 010^(c−2) and 01010^(c−2), whose second letter 1 differs from C's 0. Sum 1/q+e/q².
- AB: 0 matches; 010^c starts 0100, B starts 0110. Sum 1/q.
- BA: suffixes starting with 1 are 10^c (100…) and 110^c (110…); A starts 101. Sum 0.
- BC: 0 and 00 match (c≥3); 000 does not; no other proper suffix of B starts with 0. Sum 1/q+1/q².
- CB: 0 matches. 010^(c−2) and 01010^(c−2) start 010, B starts 011. Sum 1/q.
- CA: 10^(c−2) equals the prefix of A of that length iff c=3 (then it is 10; for c≥4 it starts 100). 1010^(c−2) is a prefix of A. Sum (1−e)/(pq) + 1/(p²q^(c−1)).
- AC: 0 and 00 match; 000 does not; 010^c has second letter 1. Sum 1/q+1/q².

Then
- M(A,B) = 1/q − 0 − 0 + 1/q = 2/q > 0.
- M(B,C) = (1/q+e/q²) − 1/q − 1/q + (1/q+1/q²) = (1+e)/q² > 0.
- M(C,A) = 0 − (1/q+1/q²) − (1/q+e/q²) + (1−e)/(pq) + 1/(p²q^(c−1)).
  - c=3: times p²q² this is 1+pq−2p²q−p² = q(1+p)+pq(1−2p) = q(1+2p−2p²) = q(1+2pq) > 0.
  - c≥4: it equals 1/(p²q^(c−1)) − 2(1+q)/q², positive iff 2p²(1+q)q^(c−3) < 1. As c−3≥1, the left side is at most 2(p²q+p²q²) ≤ 2(4/27+1/16) < 0.43. ∎

## Claim 2
A=0111, B=1101, C=1011. AA': none. BB': 1. CC': 1. AB: 1, 11. BA: 01. BC: 1, 101. CB: 1, 11. CA: 011. AC: 1.
- M(A,B) = 1/p − 1/(pq) + 1/p + 1/p² = (2pq−p+q)/(p²q) = (1−2p²)/(p²q): positive iff p<1/√2.
- M(B,C) = 1/p − (1/p+1/p²) − 1/p + 1/p + 1/(p²q) = (1−q)/(p²q) = 1/(pq) > 0.
- M(C,A) = 0 − 1/p − 1/p + 1/(p²q) = (1−2pq)/(p²q) > 0, as pq ≤ 1/4.

So A→B→C→A holds exactly for p<1/√2. Swapping letters gives a cycle for p>1−1/√2. As 1−1/√2 < 1/√2, every p is covered. That no single cycle serves all p is Claim 1. ∎

## Claim 3
Words are balanced (as many 0s as 1s), so n is even. Fix p. Reverse-complement: reverse the word and swap letters. For words with the same border lengths:

**n=2, 4.** The classes are {01,10}; {0011,1100}, {0101,1010}, {0110,1001}. None has three words.

**n=6.** Border lengths and classes: {2,4}: 010101, 101010. {2}: 011001, 100110. Neither has three words.

*No proper border:* 000111, 001011, 001101, 010011 and their letter swaps. An unbordered word has different first and last letters; three such words include two with the same first letter, by the letter swap 0…1 say. 001101 and 010011 are reverse-complements, so the two words are one of the other five pairs. For these all overlaps are empty. An overlap u starts with 0 and ends with 1.
- 000111 with 001011, 001101 or 010011: suffixes of 000111 starting with 0 are 0111, 00111; the prefixes of the others of lengths 4, 5 are 0010, 00101; 0011, 00110; 0100, 01001. No match. Prefixes of 000111 ending in 1 start 0001, and no other word contains 0001.
- 001011 with 001101: suffixes 011, 01011 against 001, 00110; suffixes 01, 01101 against 00, 00101. No match.
- 001011 with 010011: suffixes 011, 01011 against 010, 01001; suffixes 011, 0011 against 001, 0010. No match.
So XY=YX=XX'=YY'=0 and M=0: a tie, hence no strict cycle.

*Border length 1:* 001110, 010110, 011010, 011100 (first and last letter 0) and their letter swaps 110001, 101001, 100101, 100011. The reverse-complement pairs are 001110–100011, 010110–100101, 011010–101001, 011100–110001. For words 0…0, M = XY−YX, and u=0 contributes equally to both; longer overlaps:
- 001110, 010110: suffix 01110 vs 01011; suffixes 0110, 10110 vs 0011, 00111. None: tie.
- 001110, 011010: suffix 01110 vs 01101; suffixes 010, 11010 vs 001, 00111. None: tie.
- 010110, 011100: suffix 0110 vs 0111; suffix 00 vs 01. None: tie.
- 011010, 011100: suffix 010 vs 011; suffix 00 vs 01. None: tie.
- X=010110, Y=011010: XY has 0110, YX has 010. M = 1/(p²q²) − 1/(pq²) > 0.
- X=001110, Y=011100: XY has 01110, YX has 00. M = 1/(p³q²) − 1/q² > 0.

Three of the words include two with the same first letter; by the letter swap (which only replaces p by 1−p) let it be 0. In a strict cycle no pair ties. Three words 0…0 always include a tied pair. So the triple is one of the last two pairs X, Y with a word Z of the form 1…1 that is no reverse-complement of X or Y.
- X=010110, Y=011010, Z=100011: YZ=1/(pq) (u=10), ZY=1/(p²q) (u=011). M(Y,Z)=1/p−1/(p²q)−1/q+1/(pq); times p²q this is pq−1−p²+p = 2pq−1 < 0. Both X and Z beat Y: no cycle.
- same X, Y, Z=110001: YZ=0, ZY=1/(pq) (u=01). M(Y,Z)=1/p−1/(pq)−1/q; times pq: q−1−p=−2p<0. Again Y loses to both.
- X=001110, Y=011100, Z=100101: XZ=1/(pq) (u=10), ZX=0. M(Z,X)=1/q−1/(pq)−1/p; times pq: p−1−q=−2q<0. X beats both: no cycle.
- same X, Y, Z=101001: YZ=0, ZY=1/(pq) (u=01). M(Y,Z)=1/p−1/(pq)−1/q<0 as above. Y loses to both.

(If words related by reversal or by letter swap are also counted as the same, fewer triples are allowed, so the result still holds.)

**n=8 is attained.** A=00011110, B=10001011, C=01011100: four 1s each, only proper border length 1, and they are not related by reversal, letter swap or both.
AA'=1/q, BB'=1/p, CC'=1/q.
- AB: 10; BA: none. M(A,B)=1/p−1/q+1/(pq)=(q−p+1)/(pq)=2/p>0.
- BC: 01011; CB: 100. M(B,C)=1/q−1/(pq²)−1/p+1/(p³q²); times p³q²: p³q−p²−p²q²+1. With q=1−p this is 1−2p²+3p³−2p⁴ = (1−p)(1+2p)(1−p+p²) > 0.
- CA: 0, 00; AC: 0. M(C,A)=1/q−1/q−1/q+1/q+1/q²=1/q²>0. ∎

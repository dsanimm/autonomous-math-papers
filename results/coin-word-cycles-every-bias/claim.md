**Setting.** In Penney's game one coin with P(1)=p is tossed until one of two different length-n words appears; that word wins. X beats Y if X wins with probability above 1/2.

**Claims (proved).**

1. Fixed words can form a cycle of "beats" valid at every p in (0,1) simultaneously exactly when n ≥ 5. Example for n ≥ 6, each beating the next and the last beating the first: 101·0ⁿ⁻³, 011·0ⁿ⁻³, 00101·0ⁿ⁻⁵. For n = 5: 10100, 01100, 01010.
2. At n = 4 every bias has a 3-cycle, but no single cycle serves all biases: 0111, 1101, 1011 works exactly for p < 1/√2; swapping 0 and 1 covers p > 1−1/√2.
3. Take three words with equally many 0s and 1s and identical proper-border lengths, no two being reverse-complements. Below length 8 they form no strict cycle at any p. At length 8, 00011110, 10001011, 01011100 cycle in this order at every p.

**Evidence.** Written proof; exact algebra re-checks everything (family to n = 18), finding exactly six all-bias 3-cycles at n = 5.

**Limits.** Some margins vanish as p approaches 0 or 1; at p = 1/2 the n = 5 winning chances are 0.531, 0.556, 0.577. Item 3's restrictions were reconstructed from a summary of an unseen manuscript.

**Closest work found.** Fair-coin cycles are classical. arXiv 2601.16580 (Theorem 43) classifies 3-cycles for independent coins of one common bias, finding none with equal-length words up to length 8; here the coin is shared. arXiv 2409.19195 studies pairs of words on a shared biased coin, not cycles. We found no earlier all-bias statement; Guibas–Odlyzko (1981) was not opened.

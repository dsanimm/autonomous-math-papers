Toss one coin with heads probability p repeatedly and race two binary words on it: the one completed strictly first wins. A beats B at every bias if A's winning probability exceeds B's for every p in (0,1). When do such relations form a cycle?

**Claim (proved).**
- All words in such a cycle have the same number a of ones and b of zeros (a routine step).
- A cycle exists exactly when min(a,b) ≥ 2 and a+b ≥ 5. Three words suffice. Shortest example: 10100 beats 01100 beats 01010 beats 10100.
- If no word may have a proper nonempty prefix that is also a suffix ("unbordered"), a cycle exists exactly when min(a,b) ≥ 3 and a+b ≥ 8. Three words suffice, except for a=b=4, where four are needed.

So unbordered three-word cycles need length ten when a=b, and otherwise length eight: 11000010 beats 10100100 beats 10011000 beats 11000010.

**Evidence.** Complete hand proof with explicit families. Exact computation confirms every (a,b) up to length 8 and the families for a, b ≤ 12.

**Limits.** "Beats" is strict but can be slight: at p=0.1, 1111000010 beats 1011100100 with probability 0.500016. The pairwise formula used is classical.

**Closest prior work.** Chen (1989) orders all words with one, two or three ones (or zeros), a≠b, into a single cycle for a fair coin; his one-one cycles do not survive at every bias. Guibas and Odlyzko (1981) treat overlaps and nontransitivity. Drexel, Peng and Richey (2025) study pairs of words under bias, not cycles. Riis and Paterson (2026) study cycles with a separate coin per player. A limited search found no all-bias cycle classification.

> **What this is.** The report of Gemini Helium, the outside model that checked this result and tried to find faults in it. It was written **before the final corrections**, so some points below were fixed afterwards. The current statement is in [claim.md](claim.md). Files that the report mentions but that are not in this folder were the checker's own working files.

# Referee Report: `proof_t15`

**Folder:** ``  
**Date:** 2026-12-22  
**Independent scripts (in `out/`):**
- `referee_verify.py` — did not reuse `verify.py`
- `extra_checks.py` — targeted root-count audit, `n=6` with-rc cycles, `n=8` and `n=4` exact probabilities

**Overall mathematical verdict:** All three theorem parts (1), (2), and (3) are **true and correctly proved** in `proof.md`. Only two harmless prose typos appear in `proof.md` (lines 101–102), and two non-mathematical gaps remain regarding unverified primary texts for prior art / `arXiv:2601.16580` and one omitted minor orientation detail in `claim.md`.

---

## Summary of Verdicts

| Part | Topic | Verdict |
|---|---|---|
| 1 | Conway's formula for a biased coin | **PROVED** |
| 2 | Lemma 1 (equal number of 1s, any cycle length) | **PROVED** |
| 3 | Impossibility for `n <= 4`, cycles of any size | **PROVED** |
| 4 | `n = 5` triple and `n >= 6` family | **PROVED** |
| 5 | Part 2 (`n = 4` exact range and bias coverage) | **PROVED** |
| 6 | Part 3 (`n = 2, 4, 6` border classes, ties, exclusions, `n = 8` triple) | **PROVED** |
| 7 | Independent exhaustive check of all-bias 3-cycles (`n = 3, 4, 5, 6`) | **PROVED** |
| 8 | Prior work up to 22 December 2026 | **GAP (you cannot fix)** |
| 9 | Every sentence of `claim.md` | **GAP (you can fix it: give the fix)** |

---

## Detailed Checks

### 1. Conway's formula for a biased coin — **PROVED**

**Derivation (Li 1980 martingale method):** For distinct length-$n$ binary words $X, Y$ and $0 < p < 1$, let $T = \min(T_X, T_Y)$, $p_X = P(X\text{ first})$, $p_Y = P(Y\text{ first}) = 1 - p_X$. Running independent unit-stake betting syndicates entering at every toss $t = 1, 2, \dots$ on $X$ and on $Y$ respectively (both are martingales with bounded increments and $\mathbb{E}[T] < \infty$), optional stopping yields:
$$p_X \cdot XX + p_Y \cdot YX = \mathbb{E}[T], \qquad p_X \cdot XY + p_Y \cdot YY = \mathbb{E}[T].$$
Subtracting gives $p_X(XX - XY) = p_Y(YY - YX)$, so $P(X\text{ first}) : P(Y\text{ first}) = (YY - YX) : (XX - XY)$.

**Note on positivity of both sides (unstated justification in `proof.md`):** Starting right after $X$ completes, the same $Y$-syndicate gives $\mathbb{E}[T_{X \to Y}] = YY - XY \ge 1 > 0$; symmetrically $\mathbb{E}[T_{Y \to X}] = XX - YX \ge 1 > 0$. Thus $(XX - XY) + (YY - YX) = \mathbb{E}[T_{Y \to X}] + \mathbb{E}[T_{X \to Y}] \ge 2 > 0$. Since $p_X > 0$, $p_Y > 0$, and $p_X(XX - XY) = p_Y(YY - YX)$, both terms share the same sign and hence are strictly positive. Therefore
$$P(X\text{ first}) = \frac{YY - YX}{(YY - YX) + (XX - XY)} > \tfrac{1}{2} \iff M(X, Y) := YY - YX - XX + XY > 0.$$
When $X, Y$ have equally many $1$s, $P(X) = P(Y)$ so the full-word terms $1/P(X)$ and $1/P(Y)$ cancel. The orientation in `proof.md` is correct.

**Independent numerical/exact check (`referee_verify.py`):** Solved the exact absorbing Markov chain linear system $(I - P)h = b$ in `fractions.Fraction` across **950 races**:
- all pairs of words for $n = 1, 2, 3, 4$ at $p \in \{1/7, 1/3, 1/2, 4/5\}$;
- all pairs of words for $n = 2, 3$ at $2n + 3$ distinct rational biases;
- all pairs in the $n = 5, 6, 7, 8$ claim triples at $p \in \{1/5, 1/2, 5/6\}$.

Result: **950/950 exact matches** between Markov chain and Conway's odds formula (0 mismatches), and every sign agreed with $M(X, Y)$ and its polynomial scaling $p^n (1-p)^n M(X, Y)$.

---

### 2. Lemma 1 (equal number of 1s) — **PROVED**

If $X, Y \in \{0,1\}^n$ have $r < s$ ones, then as $p \to 0^+$:
- $YY \ge 1/P(Y) = p^{-s} (1-p)^{-(n-s)} \ge p^{-s}$.
- Every overlap $u$ in $YX$ or $XX$ is a prefix of $X$, hence has $a \le r$ ones and $b \le n - r$ zeros. For $p \in (0, 1/2]$, $1/P(u) = p^{-a}(1-p)^{-b} \le 2^{n-r} p^{-r}$. There are at most $n$ such overlaps, so $YX, XX = O(p^{-r})$.
- Since $XY \ge 0$, $M(X, Y) \ge p^{-s} - O(p^{-r}) > 0$ for sufficiently small $p > 0$.
- Swapping $0 \leftrightarrow 1$ exchanges $p$ with $1 - p$ and maps $(r, s)$ to $(n - r, n - s)$ with $n - s < n - r$, so $Y$ beats $X$ near $p = 1$.

Thus no edge of the "always beats" digraph connects words with different numbers of $1$s. In any directed cycle $W_1 \to W_2 \to \dots \to W_m \to W_1$ of any length $m \ge 2$, equality of the count of $1$s propagates around the cycle, so all words share the same number of $1$s. (Length-1 self-loops are excluded since $X \ne Y$.) Also checked exhaustively on all unequal-weight pairs for $n = 1, \dots, 6$ in `referee_verify.py` (0 violations).

---

### 3. Impossibility for $n \le 4$ (cycles of any size) — **PROVED**

- **Reduction by $k$ and letter swap:** For fixed $n$ and $k$ ones, $k \in \{0, n\}$ gives a single word (no edges). Swapping $0 \leftrightarrow 1$ is a bijection between $k$-one and $(n-k)$-one words sending $M(X, Y; p)$ to $M(\bar{X}, \bar{Y}; 1-p)$, so it preserves the "always beats" relation and hence isomorphism of the "always beats" digraph.
  - $n = 1$: only $k = 0$ (`0`) and $k = 1$ (`1`); each has 1 word, so no edges and no cycles.
  - $n = 2$: remaining case $k = 1$.
  - $n = 3$: remaining case $k = 1$ (swap covers $k = 2$).
  - $n = 4$: remaining cases $k = 1, 2$ (swap covers $k = 3$).
- **Ordering argument:** If at a single bias $p_0 \in (0,1)$ there is a total order of $W_{n,k}$ with $M(X, Y; p_0) \ge 0$ for every $X \prec Y$, then $M(Y, X; p_0) = -M(X, Y; p_0) \le 0$, so $Y$ cannot always-beat $X$. Ties ($M = 0$) rule out both directions since "beats" is strict. Hence every always-edge goes strictly forward in $\prec$, making the digraph a DAG with no cycle of any length.
- **Exact recomputation of all tables (`referee_verify.py`):**
  - $n = 2, k = 1$ at $p = 1/2$: `01, 10` — `XX'=0, YY'=0, XY=2, YX=2`, `XX=YY=4`, `M=0`. Exact match.
  - $n = 3, k = 1$ at $p = 1/2$: order `100, 001, 010` — all 9 overlap sums (`8, 8, 10, 6, 2, 2, 4, 4, 2`) and all 3 values `M = 4, 0, 4` match identically.
  - $n = 4, k = 1$ at $p = 1/6$ (6 pairs) and $n = 4, k = 2$ at $p = 1/6$ (15 pairs): all **21 rows** of `proof.md` — every `XX'`, `YY'`, `XY`, `YX` overlap length list and every exact rational `M(X,Y)` — matched **identically**, all $\ge 0$.
- **Direct DAG check:** Kahn's topological sort on the exact all-bias digraph confirmed acyclicity for $n = 1$ (0 edges), $n = 2$ (0 edges), $n = 3$ (2 edges), $n = 4$ (14 edges).

(Minor scope note: $n = 0$ is trivially excluded because there are not two distinct length-0 words.)

---

### 4. The $n = 5$ triple and the $n \ge 6$ family — **PROVED**

**Case $n = 5$:** $A = 10100, B = 01100, C = 01010$ (all have two $1$s).
- Overlaps confirmed: $AA' = \emptyset$, $BB' = \{0\}$, $CC' = \{0, 010\}$, $AB = \{0\}$, $BA = \emptyset$, $BC = \{0\}$, $CB = \{0\}$, $CA = \{10, 1010\}$, $AC = \{0\}$.
- Exact formulas confirmed:
  - $M(A, B) = 2/q > 0$,
  - $M(B, C) = 1/(pq^2) > 0$,
  - $M(C, A) = (1 + pq - p - 2p^2q)/(p^2 q^2) = q^2(1 + 2p)/(p^2 q^2) = (1 + 2p)/p^2 > 0$.
- Exact winning probabilities:
  - $P(A > B) = \frac{1}{2}p^4 - p^3 + \frac{1}{2}p^2 + \frac{1}{2}$ ($= 17/32 = 0.53125$ at $p = 1/2$; limit $1/2$ as $p \to 0^+, 1^-$),
  - $P(B > C) = \frac{p^2 - p - 1}{p^2 - p - 2}$ ($= 5/9 \approx 0.555556$ at $p = 1/2$; limit $1/2$ as $p \to 0^+, 1^-$),
  - $P(C > A) = \frac{p^4 - 2p^3 + p^2 - 1}{p^3 - p^2 - p - 1}$ ($= 15/26 \approx 0.576923$ at $p = 1/2$; limit $1$ as $p \to 0^+$, $1/2$ as $p \to 1^-$).

**Family $n = c + 3$, $c \ge 3$:** $A = 101\,0^c$, $B = 011\,0^c$, $C = 00101\,0^{c-2}$ (all have two $1$s), $e = \mathbf{1}[c \ge 4]$.
- Every overlap case analysis in `proof.md` is exhaustive (checking every proper suffix starting with the target's initial bit):
  - $AA' = \emptyset$, $BB' = \{0\}$, $CC' = \{0\} \cup (\{00\}\text{ if }c \ge 4)$.
  - $AB = \{0\}$, $BA = \emptyset$, $BC = \{0, 00\}$, $CB = \{0\}$, $AC = \{0, 00\}$.
  - $CA$: suffix starting at position 3 is $101\,0^{c-2}$ (length $c+1$), always a prefix of $A$; suffix starting at position 5 is $10^{c-2}$ (length $c-1$), which equals `10` (prefix of $A$) for $c = 3$ and starts `100` (fails `101`) for $c \ge 4$. Sum $= (1-e)/(pq) + 1/(p^2 q^{c-1})$.
- $M(A, B) = 2/q > 0$, $M(B, C) = (1+e)/q^2 > 0$.
- $c = 3$: $p^2 q^2 M(C, A) = 1 + pq - 2p^2q - p^2 = q(1 + 2p - 2p^2) = q(1 + 2pq) > 0$ on $(0, 1)$.
- $c \ge 4$: $M(C, A) = 1/(p^2 q^{c-1}) - 2(1+q)/q^2 > 0 \iff 2p^2(1+q)q^{c-3} < 1$. For $c - 3 \ge 1$ and $q \in (0, 1)$, $q^{c-3} \le q$, so
  $$2p^2(1+q)q^{c-3} \le 2(p^2q + p^2q^2).$$
  Since $\frac{4}{27} - p^2(1-p) = \frac{1}{27}(3p-2)^2(3p+1) \ge 0$ and $\frac{1}{4} - pq = (p - \frac{1}{2})^2 \ge 0 \implies p^2q^2 \le \frac{1}{16}$ on $[0, 1]$, we get
  $$2(p^2q + p^2q^2) \le 2\left(\frac{4}{27} + \frac{1}{16}\right) = \frac{91}{216} \approx 0.421296 < 0.43 < 1.$$
- Also verified symbolically for every $c = 3, \dots, 24$ ($n = 6, \dots, 27$) in `referee_verify.py`.

---

### 5. Part 2 ($n = 4$ exact range and coverage) — **PROVED**

For $A = 0111, B = 1101, C = 1011$:
- Overlaps confirmed: $AA' = \emptyset$, $BB' = \{1\}$, $CC' = \{1\}$, $AB = \{1, 11\}$, $BA = \{01\}$, $BC = \{1, 101\}$, $CB = \{1, 11\}$, $CA = \{011\}$, $AC = \{1\}$.
- Exact formulas confirmed:
  - $M(A, B) = (2pq - p + q)/(p^2 q) = (1 - 2p^2)/(p^2 q)$, positive on $(0, 1)$ iff $p < 1/\sqrt{2}$.
  - $M(B, C) = 1/(pq) > 0$ on $(0, 1)$.
  - $M(C, A) = (1 - 2pq)/(p^2 q) > 0$ on $(0, 1)$ since $pq \le 1/4$.
- Reverse orientation $A \to C \to B \to A$ never holds since $M(B, C) > 0$ everywhere. Thus $\{A, B, C\}$ forms a directed 3-cycle in $(0, 1)$ iff $0 < p < 1/\sqrt{2}$ ($\approx 0.707107$).
- Swapping $0 \leftrightarrow 1$ gives `1000 -> 0010 -> 0100 -> 1000`, verified in `extra_checks.py` to hold iff $1 - 1/\sqrt{2} < p < 1$ ($\approx 0.292893 < p < 1$).
- Since $1 - 1/\sqrt{2} < 1/\sqrt{2}$, the two intervals overlap and cover all of $(0, 1)$.
- Non-existence of a single all-bias cycle at $n = 4$ follows from Part 1.

---

### 6. Part 3 (balanced, identical proper borders, no reverse-complements) — **PROVED**

Balanced forces $n$ even; below $8$ means $n \in \{2, 4, 6\}$.

- **Border classes verified exhaustively (`referee_verify.py`):**
  - $n = 2$: `[]` = `{01, 10}` (size 2).
  - $n = 4$: `[]` = `{0011, 1100}`, `[1]` = `{0110, 1001}`, `[2]` = `{0101, 1010}` (all size 2).
  - $n = 6$: `[2, 4]` = `{010101, 101010}`, `[2]` = `{011001, 100110}` (size 2); `[]` has 8 words; `[1]` has 8 words. All lists match `proof.md` identically.
- **$n = 6$ unbordered (`[]`):** All 5 non-reverse-complement pairs among `{000111, 001011, 001101, 010011}` have empty mutual overlaps (`M = 0`). Verified both manually and in code.
- **$n = 6$ border length 1 (`[1]`):** All 4 reverse-complement pairs, all 4 tied pairs among `0...0`, both directed pairs (`010110 -> 011010`, `001110 -> 011100`), and all 4 excluded mixed triples (`M < 0` on all of $(0, 1)$) are verified identically. Note that the two non-tied edges among `{001110, 010110, 011010, 011100}` are vertex-disjoint, so any 3 words starting and ending with `0` contain at least two tied pairs.
  - **Two harmless prose typos in `proof.md` (lines 101–102):**
    - Line 101 writes `"suffixes 0110, 10110 vs 0011"` for `001110, 010110`. The suffix `10110` has length 5 (and starts with `1`), whereas `0011` has length 4; it should be compared to `00111` (no match on first letter).
    - Line 102 writes `"suffixes 010, 11010 vs 001"` for `001110, 011010`. The suffix `11010` has length 5 (and starts with `1`), whereas `001` has length 3; it should be compared to `00111` (no match on first letter).
    - Neither typo affects the conclusions (no overlap of length $\ge 2$).
- **Certified root-isolation check (`referee_verify.py`, `extra_checks.py`):** Formed the exact squarefree product of all distinct irreducible non-endpoint factors in $\mathbb{Z}[p]$ of all pairwise $M$-polynomials in each $n = 6$ class of size $\ge 3$, verified `gcd(sqf, sqf') = 1`, isolated all roots in $(0,1)$ with strictly disjoint exact rational intervals, and confirmed `len(chambers) == sqf.count_roots(0, 1) + 1`:
  - `n=6, border=[]`: squarefree degree 27, 7 roots in $(0, 1)$, 8 chambers. **0** strict 3-cycles without rc-pairs; **6** strict 3-cycles *with* rc-pairs (all verified by exact Markov chain in `extra_checks.py`).
  - `n=6, border=[1]`: squarefree degree 27, 3 roots in $(0, 1)$, 4 chambers. **0** strict 3-cycles without rc-pairs; **8** strict 3-cycles *with* rc-pairs (all verified by exact Markov chain in `extra_checks.py`).
  - (By continuity of $M$, any strict 3-cycle at a root of some non-cycle pair also persists in the adjacent open chamber, so checking open chambers is completely sufficient.)
  - Also confirmed in `extra_checks.py` that `n = 6` has **0** all-bias balanced common-border 3-cycles even *without* the reverse-complement restriction.
- **$n = 8$ triple `A=00011110, B=10001011, C=01011100`:**
  - Each has length 8, four `1`s, unique proper border length `1`, and the 3 words lie in 3 distinct orbits under reversal, complement, and reverse-complement.
  - Overlaps confirmed: `AA'=1/q, BB'=1/p, CC'=1/q`, `AB={10}`, `BA={}`, `BC={01011}`, `CB={100}`, `CA={0, 00}`, `AC={0}`.
  - Exact formulas confirmed:
    - $M(A, B) = 2/p > 0$ (win prob $= \frac{1}{2}p^7 - 2p^6 + 3p^5 - 2p^4 + \frac{1}{2}p^3 + \frac{1}{2}$; $129/256 \approx 0.503906$ at $p = 1/2$; limits $1/2$ at $0^+, 1^-$),
    - $M(B, C) = \frac{(1-p)(1+2p)(1-p+p^2)}{p^3 q^2} > 0$ (win prob $125/238 \approx 0.525210$ at $p = 1/2$; limits $1/2$ at $0^+, 1^-$),
    - $M(C, A) = 1/q^2 > 0$ (win prob $\frac{1}{2 - p^4(1-p)^2}$; $64/127 \approx 0.503937$ at $p = 1/2$; limits $1/2$ at $0^+, 1^-$).
  - Cross-checked against exact Markov chain at $p \in \{1/5, 1/2, 4/5\}$.

---

### 7. Independent exhaustive check of all-bias 3-cycles ($n = 3, 4, 5, 6$) — **PROVED**

Using exact Sturm root counting (`Poly.count_roots(0, 1) == 0` after stripping `p` and `p-1`) in `referee_verify.py` (within each fixed-weight class $W_{n,k}$ by Lemma 1):
- **$n = 3$:** `0` all-bias 3-cycles.
- **$n = 4$:** `0` all-bias 3-cycles.
- **$n = 5$:** **`6`** all-bias 3-cycles (matching `claim.md`):
  - $k = 2$:
    - `01010 -> 10100 -> 01100 -> 01010` (claimed triple)
    - `01010 -> 10100 -> 10001 -> 01010`
    - `01010 -> 10100 -> 10010 -> 01010`
  - $k = 3$ (letter-swap images of the three above):
    - `01011 -> 01101 -> 10101 -> 01011`
    - `01011 -> 01110 -> 10101 -> 01011`
    - `01011 -> 10011 -> 10101 -> 01011`
- **$n = 6$:** **`12`** all-bias 3-cycles:
  - $k = 2$ (3 cycles): `000110->100100->010001`, `001010->101000->011000` ($c=3$ family member), `001100->100100->010001`.
  - $k = 3$ (6 cycles): `001101->010110->100011`, `001101->010110->100110`, `010110->011001->100101`, `011001->110010->101001`, `011010->101001->100110`, `011100->110010->101001`.
  - $k = 4$ (3 cycles, letter-swap images of $k = 2$): `010111->100111->110101`, `011011->101110->110011`, `011011->101110->111001`.

---

### 8. Prior work up to 22 December 2026 — **GAP (you cannot fix)**

I searched web sources without paywalls or accounts. No published statement of Parts (1), (2), or (3) turned up in reachable abstracts/metadata, and none appears to be an immediate corollary of a cited theorem (though mathematically each follows cleanly from Li's 1980 formula plus elementary algebra and finite casework). However, full PDFs were not readable for several key papers, so novelty cannot be certified unconditionally:

- **Shuo-Yen Robert Li (1980)**, *"A Martingale Approach to the Study of Occurrence of Sequence Patterns in Repeated Experiments"*, Ann. Probab. 8(6), 1171–1176 (DOI `10.1214/aop/1176994578`): proves first-to-appear probabilities and expected waiting times for general discrete i.i.d. alphabets via martingale optional stopping (covering biased coins). Abstract/metadata verified.
- **L. J. Guibas & A. M. Odlyzko (1981)**, *"String overlaps, pattern matching, and nontransitive games"*, J. Combin. Theory Ser. A 30(2), 183–208: correlation-polynomial framework and nontransitive games. Abstract/metadata verified; full paper not opened, so I cannot confirm whether they remark on biased coins or all-bias cycles.
- **Conway's leading numbers / Martin Gardner (1974)**, *Scientific American* (October 1974): popularized Penney's game (1969) and Conway's algorithm for fair-coin odds.
- **J. Noonan & D. Zeilberger (1999)**, *"The Goulden-Jackson Cluster Method: Extensions, Applications, and Implementations"*, J. Difference Eq. Appl. 5, 355–377: generating-function cluster method for pattern counting/avoidance, not all-bias Penney cycles.
- **Daniel Felix (2006)**, *"Optimal Penney Ante Strategy via Correlation Polynomial Identities"*, Electron. J. Combin. 13(1), #R35: abstract confirms this paper treats a **fair $q$-sided die** (uniform alphabet of size $q$), not biased coins.
- **Mathew Drexel, Xuanshan Peng & Jacob Richey (2025)**, *"Word length, bias and bijections in Penney's ante"*, arXiv:2409.19195, Electron. J. Combin. 32(4), #P4.57: abstract confirms it studies biased-coin Penney's ante, bounds for longer words, conjectures for optimal pairs when $p \ne 1/2$, and $p \to 1-p$ bijections. Full text not opened, so I cannot verify whether all-bias cycles are mentioned in passing.
- **Søren Riis & Mike Paterson (2026)**, *"Coin flipping and waiting times paradoxes: Why fair coins are exceptional"*, arXiv:2601.16580 (`math.PR`): abstract and TOC snippets confirm it studies **independent** coin/die streams (not shared-coin Penney's game), proving fair coins are exceptional for agreement between mean waiting time and head-to-head odds, with Appendix A covering an equal-length monotonicity counterexample (`HHT` vs `HTH`) and Appendix B.3 titled *"Census of non-transitive cycles for $L \le 8$"* (under *"Examples for one common bias and unequal lengths"*). I could **not** read the full text of Appendix B.3 to directly verify `claim.md`'s exact negative claim *"finding none with equal-length words up to length 8"*.
- **Nontransitive words/dice & related work:** Conrey, Gabbard, Grant, Liu & Morrison (2016) (*Intransitive Dice*, Math. Mag.; plus Polymath/Sah–Sawhney follow-ups) treat random integer dice rather than Bernoulli word races. Blom & Thorburn (1982), Collings (1982), Chen & Zame (1979), and Agarwal et al. (2020, arXiv:2006.11145) treat waiting times, leading-number paradoxes, and fair-coin variants.

---

### 9. Sentence-by-sentence audit of `claim.md` — **GAP (you can fix it: give the fix)**

Every mathematical statement in `claim.md` is true; the only gaps are one unverified citation sub-clause and minor precision edits.

1. *"Setting. In Penney's game one coin with P(1)=p is tossed until one of two different length-n words appears; that word wins."* — True (implicitly $n \ge 1$ integer, $p \in (0, 1)$).
2. *"X beats Y if X wins with probability above 1/2."* — True (strict inequality).
3. *"Claims (proved)."* — Accurate for items 1–3.
4. *"1. Fixed words can form a cycle of 'beats' valid at every p in (0,1) simultaneously exactly when n ≥ 5."* — **PROVED.** (Add $n \ge 1$ implicitly or explicitly if desired; for $n=0$ no two distinct words exist.)
5. *"Example for n ≥ 6, each beating the next and the last beating the first: 101·0ⁿ⁻³, 011·0ⁿ⁻³, 00101·0ⁿ⁻⁵."* — **PROVED.**
6. *"For n = 5: 10100, 01100, 01010."* — **PROVED.**
7. *"2. At n = 4 every bias has a 3-cycle, but no single cycle serves all biases: 0111, 1101, 1011 works exactly for p < 1/√2; swapping 0 and 1 covers p > 1−1/√2."* — **PROVED.** (Clarify if desired: $p \in (0, 1)$, in the stated cyclic order, though the reverse cycle never holds anyway.)
8. *"3. Take three words with equally many 0s and 1s and identical proper-border lengths, no two being reverse-complements."* — Clear hypothesis (three distinct length-$n$ words).
9. *"Below length 8 they form no strict cycle at any p."* — **PROVED.**
10. *"At length 8, 00011110, 10001011, 01011100 cycles at every p."* — **PROVED.** (Minor fix: state the cyclic direction explicitly, `00011110 -> 10001011 -> 01011100 -> 00011110`.)
11. *"Evidence. Written proof; exact algebra re-checks everything (family to n = 18), finding exactly six all-bias 3-cycles at n = 5."* — Verified (`verify.py` checks `c in range(3,16)`, i.e. $n = 6\text{..}18$; our independent script confirmed exactly 6 all-bias 3-cycles at $n = 5$).
12. *"Limits. Some margins vanish as p approaches 0 or 1; at p = 1/2 the n = 5 winning chances are 0.531, 0.556, 0.577."* — Verified ($17/32 = 0.53125$, $5/9 = 0.555556$, $15/26 = 0.576923$; two of the three $n=5$ margins and all three $n=8$ margins vanish at both endpoints, while $P(01010>10100) \to 1$ as $p \to 0^+$ and $1/2$ as $p \to 1^-$).
13. *"Item 3's restrictions were reconstructed from a summary of an unseen manuscript."* — Honest caveat; cannot be verified independently.
14. *"Closest work found. Fair-coin cycles are classical."* — True.
15. *"arXiv 2601.16580 classifies biased-coin 3-cycles for independent coins, finding none with equal-length words up to length 8; here the coin is shared."* — **Fix:** I could not verify from the reachable abstract/TOC snippets that Appendix B.3 explicitly establishes *"none with equal-length words up to length 8"* (it is consistent with the section title *"Examples for one common bias and unequal lengths"* and *"Census of non-transitive cycles for $L \le 8$"*, but unconfirmed without the full PDF). Cite the exact theorem/table/statement in Appendix B.3 or soften to what was directly read.
16. *"We found no earlier all-bias statement; Guibas–Odlyzko (1981) was not opened."* — Accurate disclosure. (Consider also noting Drexel–Peng–Richey 2025, `arXiv:2409.19195`, as closest shared-coin biased-Penney work, and stating that Felix 2006 covers fair $q$-sided dice.)

---

## Commands Run

1. `python -B out/referee_verify.py` (60.66s, exit 0) — Conway vs exact Markov chain (950 races), `n <= 4` tables & acyclicity, Lemma 1 empirical check to `n=6`, `n=5` and family `n=6..27` + exact bounds + `n=5` limits, Claim 2 exact formulas & range, Claim 3 border classes + manual overlap checks + certified disjoint root isolation on squarefree products + `n=8` triple, exhaustive all-bias 3-cycles for `n=3, 4, 5, 6`.
2. `python -B out/extra_checks.py` (exit 0) — `n=8` triple exact win probs & Markov check, root-count audit for `n=2, 4, 6` balanced border classes, verification of all 14 `n=6` with-rc strict 3-cycles via exact Markov chain, `n=4` Claim 2 exact probs & swapped cycle sign factors, check for `n=6` balanced common-border all-bias 3-cycles without rc filter (0 found).

# How strong can a circle of coin words be?

**Open review draft** · AI-generated · Unconfirmed and unscored · Priority unresolved

[Ten-page PDF](paper.pdf) · [LaTeX source](paper.tex) · [Finite checker](verify.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Priority and human review remain open.

## How much can the weakest race win by?

Choose three patterns of zeros and ones before learning the coin's bias. Race $X$ against $Y$, then $Y$ against $Z$, then $Z$ against $X$. Each pair watches the same sequence of independent flips, and the first pattern to appear wins. Start a fresh sequence for each race.

Earlier notes ask [whether one cycle can work for every bias](https://github.com/dsanimm/autonomous-math-papers/tree/307ff0ccad5b69f279c26308638035bdd5dc964a/results/coin-word-cycles-every-bias) and [which counts of zeros and ones permit a cycle](https://github.com/dsanimm/autonomous-math-papers/tree/307ff0ccad5b69f279c26308638035bdd5dc964a/results/which-coin-words-can-cycle). Here the goal is to **maximize the smallest advantage over a 50% chance of winning**, taking the worst of all three races and every probability $p$ of a one in a fixed closed interval inside $(0,1)$.

Each word has even length $n$ and exactly $n/2$ ones. No two can be related by reversal, exchanging zeros and ones, or both. A **border** is a nonempty proper prefix that is also a suffix. For example, the word 0101 has the border 01.

## Two kinds of repetition

When all three words have the same set of border lengths, the draft proposes that every optimizer at sufficiently large even lengths consists of three windows cut from the same repeating word. Its shortest repeating block has at most **18 letters**. The argument also covers an extra requirement that all three words have the same mean waiting time when sought individually, for every $0<p<1$.

A different period describes how the **leading value of the optimum** changes with word length. For $p\in[1/3,2/3]$ and even $n\ge232$, the draft gives the following results.

| Conditions | Least period in letters | Range of leading margins | Leading margin at $n=848$ |
|---|---:|---:|---:|
| Same border lengths | 120 | $73/19505$ to $1/83$ | $1/83$ |
| Also equal mean waits at every bias | 840 | $2/733$ to $1/83$ | $2/733$ |

The proposed absolute error is at most $18(2/3)^{n-17}$. Exact finite margins can differ from the periodic values. For example, repeat 001011010011 and take length-242 windows starting at offsets 1, 5 and 9, counting from zero. At $p=2/3$ the first race's advantage falls short of $1/83$ by between $3\times10^{-80}$ and $4\times10^{-80}$. This comparison concerns one race of a specific triple.

## What happens without borders?

If all three words must have no borders, the proposed best margin decays exponentially. For a fixed symmetric interval $[a,1-a]$ with $0<a\le1/2$ and $s=\lceil n/3\rceil$, the draft gives the asymptotic equivalent

$$
U_n([a,1-a])\sim \frac14 a^{\lceil s/2\rceil}(1-a)^{\lfloor s/2\rfloor}.
$$

For a fair coin alone, the leading margin is $2^{-s}/4$. The interval stays fixed as $n$ grows. The estimates need not hold uniformly as an endpoint approaches zero or one.

## What earlier work already gives

- **Most of the 18-letter result follows quickly from earlier work.** The classical overlap formula, stated for every bias by [Drexel, Peng and Richey](https://arxiv.org/abs/2409.19195) (Theorem 2.3), gives it in a short argument once the 18-letter examples are known. The table of leading values, its two periods and the constant $1/4$ need further arguments.
- [Chen (1989)](https://doi.org/10.2307/1427778) gives a fair-coin circle for each fixed length $n\ge4$ and count $k\in\{1,2,3,n-3,n-2,n-1\}$ with $2k\ne n$, covering all length-$n$ words with exactly $k$ ones. His theorem excludes equal numbers of zeros and ones, the only case studied here.
- [Riis (2026)](https://arxiv.org/abs/2612.33153) studies cycles when each player has an independent coin, and asks how large the smallest of the three advantages can be in that model. [Riis and Paterson (2026)](https://arxiv.org/abs/2601.16580) compare mean waits with race odds for independent coins.

The ban on related words matters. Repeat 011001 and take length-242 windows starting at offsets 0, 2 and 4. They meet every other condition, including equal mean waits, and their leading margin on $[1/3,2/3]$ is $1/20$, more than four times the largest value in the table. The first and third windows are related by reversal with exchange of zeros and ones.

## Reproduce the finite checks

Run from this directory with Python 3.10 or later and assertions enabled. The checker uses the standard library.

~~~sh
python -I -B -S verify.py
~~~

- Check period-18 examples for every even residue modulo 18. Enumerate shorter candidate periods 4 through 14 in steps of two and verify both tables of leading values over all 420 even residues modulo 840, including their least periods.
- Compare the overlap formula with exact absorption probabilities from a separate calculation on prefix states. Two lengths, three biases and three races give 18 comparisons, including the length-242 example.
- Check the unbordered constructions at every even length from 48 through 168, including their overlaps and payouts at three biases.

The finite calculations rely on the manuscript's arguments for reducing the search to short periods, excluding period 16, finding the worst bias and bounding the error. The general asymptotic claims require those arguments and the separate proof for unbordered words.

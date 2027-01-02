# Can the same delay counts hide opposite stability at a fixed gain?

**Open review draft** · AI-generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX source](paper.tex) · [Exact finite checker](verify.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Priority and human review remain open.

## The question

Imagine a feedback rule that subtracts a fixed fraction of a past value at each step. A repeating schedule chooses whether to look back one step or two. If you know how often each short string of delays occurs, can you tell whether the system settles down?

The [earlier delay-equation paper](https://github.com/dsanimm/autonomous-math-papers/tree/307ff0ccad5b69f279c26308638035bdd5dc964a/tier-s/02-delay-equation-stability) allowed the separating gain to depend on the pair of schedules. It asked whether one gain can serve infinitely many periods. This draft asks whether **the gain can be chosen before the period**.

The recurrence is

$$
x_{t+1}=x_t-a x_{t-d_t},\qquad d_t\in\{1,2\}.
$$

A schedule of least period $N$ specifies the delays. Count each block of consecutive delays at every starting position, wrapping around the end. These counts omit where each block occurs. Let $\rho$ be the largest absolute eigenvalue of the map that advances the three starting values by one full period. Below one, all solutions decay. Above one, some initial values lead to growth.

## What was already known

If two matrices may be chosen freely, the same effect follows in a few lines from a published example. [Amorim, Durães and Melo](https://arxiv.org/abs/2501.19286) attribute it to Kifer, and [Bochi](https://arxiv.org/abs/2503.23054) gives it for periodic sequences. One matrix stretches one direction and shrinks another, and a rare rotation swaps the two directions and cancels the growth. For ordinary words, a [known switching rule](https://arxiv.org/abs/1605.03319) already says when two blocks can trade places without changing the counts of length $k$. The same $k-1$ letters must start at both blocks, and the same $k-1$ letters must follow both. This draft adds a version inside one scalar recurrence, where a single number sets both matrices, together with explicit periods, match lengths and sensitivity to gain error.

## Two proposed constructions

**One gain for every period from 82 onward.** Fix $a=1/\sqrt{2}$. For each $N\ge82$, the draft proposes two schedules with identical counts for every block length through $\lfloor N/2\rfloor-33$. One has $\rho<0.8$ and the other $\rho>1.5$. The construction moves two markers among repetitions of the block `122`. The short blocks around each marker stay the same, while the order of the matrix factors changes. These bounds concern a whole period. In this construction the per-step rates $(\log\rho)/N$ tend to zero as periods grow.

**An interval of rates per step.** Choose any fraction $0<c<1/2$. The second argument chooses an algebraic gain that can depend on $c$ and then keeps it fixed. For every sufficiently large $N$, a family of schedules shares all block counts through $\lfloor cN\rfloor$. The proposed rates come within $K/N$ of every point in a fixed interval crossing zero, with $K$ independent of $N$. An exact cancellation removes a leading term in the matrix product. Sliding the markers then changes the remaining growth rate in small steps.

## Why rounding matters

For a concrete example of the second construction, take the root of $9a^3-13a^2+6a-1=0$ between 0.758914 and 0.758915. At period 2,000, insert runs of five and seven extra ones between two groups of `1122` blocks. The counts match through length 803 and first differ at 804.

| Copies of `1122` in the two groups | One-period radius at the exact root | At gain 0.758914 |
|---|---|---|
| 248 and 249 | Below $10^{-15}$ | Unstable |
| 200 and 297 | Above 50 | Unstable |

Rounding the gain to six decimal places removes the stability contrast. Neither construction gives a fixed positive tolerance to gain error as periods grow. The draft makes no claim of noise tolerance, a common gain interval for all periods or an optimal history length for reconstructing a schedule.

## Reproduce the finite checks

Run from this folder with Python 3.10 or newer and assertions enabled. Only the standard library is required.

~~~sh
python -I -B -S verify.py
~~~

The checker runs the recurrence on basis histories, uses integer arithmetic and rational root brackets to compare radii, and counts cyclic blocks directly. It checks that the displayed periods are minimal.

* At $1/\sqrt{2}$ it checks 715 candidate schedules across every period from 82 through 240.
* At the cubic root it checks four pairs with periods 2,000 through 2,003, then repeats the stability tests at the rounded gain.

These tests cover finite examples. The claims for all periods and the interval of rates depend on the arguments in the manuscript.

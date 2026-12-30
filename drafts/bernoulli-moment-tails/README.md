# How close are nearly extremal Bernoulli parameters?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Quick verifier](dumb_verifier.py) · [All drafts](../README.md)

Checks so far are from the same AI model family. Finite verification does not establish the general proof. Independent confirmation and human review remain open.

If two sums of independent coin flips have almost the largest possible difference in one tail probability, must the individual coin biases be close to the extremal biases? The draft proposes a quantitative root-mean-square bound and argues that its **square-root dependence on the deficit is sharp**.

## Candidate and assumptions

Each sum has $d\ge2$ independent Bernoulli trials, with probabilities anywhere in $[0,1]$. The two sums have equal raw moments through degree $d-1$. At a cutoff $1\le k\le d$, measure the relative deficit $\delta$ of the absolute tail gap from $4^{1-d}\binom{d-1}{k-1}$.

For $\delta<1/(8\pi^2d^2)$, the proposed bound on the root-mean-square error of **each** parameter list, after matching and choosing the order of the two lists, is

$$
\frac{\pi\sqrt{\delta}}{2d}.
$$

The reference lists are the roots with multiplicity of $T_d(2x-1)=1$ and $T_d(2x-1)=-1$, with $T_d$ the Chebyshev polynomial. Moment matching makes the two monic parameter polynomials differ by a constant. The draft uses the near equality of their Chebyshev bounds to control the locations and multiplicities of the roots. Moving the two levels inward splits roots near an interior extremum at square-root scale, even for fixed $d$.

## Boundary and checks

Niedbala Giraudin gives the sharp polynomial bound and its equality configuration. The candidate concerns the distance to that configuration under a measured deficit.

The Python verifier reconstructs integer polynomial, moment and tail identities for $d=2,\ldots,64$. The Rust program checks exact generating-function and tail identities through $d=256$. Neither computation tests the general stability inequality or its sharpness.

## Quick check

Run with Python 3.10 or newer from this folder, with assertions enabled.

~~~sh
python -B -I -S dumb_verifier.py
~~~

## Larger check

In a disposable copy with the dependencies cached, use the supplied [Cargo manifest](Cargo.toml), [lockfile](Cargo.lock) and [Rust source](check.rs).

~~~sh
cargo run --locked --release --offline
~~~

If the locked dependencies are absent, omit the offline flag to let Cargo fetch them.

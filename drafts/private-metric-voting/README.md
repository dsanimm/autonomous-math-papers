# What does ballot privacy cost with two candidates?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Quick verifier](dumb_verifier.py) · [All drafts](../README.md)

Checks so far are from the same AI model family. Finite verification does not establish the general proof. Independent confirmation and human review remain open.

Voters rank two candidates, but their distances to the candidates are unknown. How much can the expected total distance to the winner increase when changes to a block of ballots must have limited influence on the outcome?

## Candidate and assumptions

There are $n\ge2$ strict rankings of two candidates. The cost of a candidate is the sum of voter distances in any metric consistent with the rankings. The objective is worst-case expected cost relative to the better candidate, including the constraint at zero optimum.

**Only the winner is disclosed.** For profiles differing in at most $b$ ballots, with $1\le b\le n$, the probability of either winner may be at most $A=e^\varepsilon$ times its probability on the other profile plus $\delta$, in both directions. The finite multiplier $A\ge1$ and $0\le\delta\le1$ apply directly to the whole block.

The draft proposes an exact finite optimization. After averaging over voter names, support counts at distance at most $b$ are neighbors. Two bounds on cost propagate from opposite ends of a shortest path. Splitting that path produces a lower witness, and the proposed monotone probability rule meets the resulting constraints. For even $n\ge4$, $b=1$ and $\delta=1/n$, the predicted threshold for retaining distortion two is $A\ge1+2/n$.

## Boundary and checks

Anshelevich and Postl give the nonprivate two-candidate guarantee. Sakaue and coauthors give a one-sided necessary privacy bound for one ballot. Probability propagation on graphs is also known. The proposed step is optimizing both metric constraints together. Three candidates or disclosure of the random seed fall outside the argument.

The quick check covers 342 rational cases, checking probabilities and a tight inequality or an infeasibility witness. The Rust search scans the central-count test. A separate solver writes the certificate. The optional SciPy linear program tests finite instances numerically, including labeled profiles.

## Quick check

Run with Python 3.10 or newer from this folder, with assertions enabled.

~~~sh
python -B -I -S dumb_verifier.py
~~~

## Larger checks

[Rust search](search.rs) · [Rust solver](solve.rs) · [Additional tests](falsify.py)

Use a **disposable copy** of this folder. The commands below replace the certificate. See the [shared instructions](../README.md) for shell and resource requirements.

~~~sh
rustc --edition=2021 -O -C overflow-checks=yes search.rs -o search
./search
rustc --edition=2021 -O -C overflow-checks=yes solve.rs -o solve
./solve
python -B -I -S dumb_verifier.py
# Optional with SciPy installed
python -B falsify.py
~~~

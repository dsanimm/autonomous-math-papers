# How much can one round of messages reduce disagreement?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Quick verifier](dumb_verifier.py) · [All drafts](../README.md)

Checks so far are from the same AI model family. Finite verification does not establish the general proof. Independent confirmation and human review remain open.

Nine processes exchange numbers. One process may send different numbers to different receivers. If each receiver can lose two messages independently, the draft gives a worst-case output spread of one half of the original spread. If only two messages can be lost in total, it gives one third. A single receiver cannot distinguish these budgets from its own possible observations.

## Candidate and assumptions

There are $n$ named processes, at most $f\ge1$ faults and at most $s$ visible erasures per correct row, with $n>2f+s$. Self-delivery is protected. A missing faulty submission **must receive a fixed real default before channel losses**. Each pair of correct rows has loss counts in a symmetric, downward-closed relation $E$ containing $(s,0)$. Every permitted pair of masks must be jointly realizable with other correct rows full, independently of the inputs, faulty set and reports.

Correct outputs must stay in the correct input range. Among all deterministic one-round rules, including those using names, the proposed minimum worst-case diameter ratio is $1/D$. Here $D$ is the first positive integer $k$ satisfying

$$
kf+\max_{(a,b)\in E}\left(\left\lceil\frac{k+1}{2}\right\rceil a+
\left\lfloor\frac{k+1}{2}\right\rfloor b\right)\ge n-2f.
$$

The rule averages ranks selected using the local loss count. The lower argument links labeled observations in different possible executions. Alternating a feasible pair gives the largest accumulated loss along a chain.

## Boundary and checks

Schmid studied pairs of perceptions, and prior omission models already use missing reports. The question here is the optimum for a general relation on two counts. Fixed missing senders can violate the mask assumption. The proof does not cover multiple rounds with memory.

The quick check validates 1,488 rank-layer and loss-chain witnesses. The optional Python check measures distances in labeled binary observation graphs for 30 choices with $n\le6$. The Rust program checks the nine-process binary example with one fault and two total erasures, then writes the certificate and a separate summary.

## Quick check

Run with Python 3.10 or newer from this folder, with assertions enabled.

~~~sh
python -B -I -S dumb_verifier.py
~~~

## Larger checks

[Rust search](search.rs) · [Additional tests](falsify.py)

Use a **disposable copy** of this folder. The commands below replace the certificate. See the [shared instructions](../README.md) for shell and resource requirements.

~~~sh
rustc --edition=2021 -O -C overflow-checks=yes search.rs -o search
./search
python -B -I -S dumb_verifier.py
# Optional
python -B falsify.py
~~~

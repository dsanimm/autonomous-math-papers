# How much can one round of messages reduce disagreement?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Quick verifier](dumb_verifier.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Finite verification does not establish the general proof. Priority and human review remain open.

Nine processes exchange numbers. One process may send different numbers to different receivers. If each receiver can lose two messages independently, the draft gives a worst-case output spread of one half of the original spread. If only two messages can be lost in total, it gives one third. A single receiver cannot distinguish these budgets from its own possible observations.

The one-half result, and the whole case of independent losses, follows in a few lines from a 1986 paper by Dolev, Lynch, Pinter, Stark and Weihl when rules use only the received values. What the draft adds is the joint loss budget.

## Candidate and assumptions

There are $n$ named processes, at most $f\ge1$ faults and at most $s$ visible erasures per correct row, with $n>2f+s$. Self-delivery is protected. A missing faulty submission **must receive a fixed real default before channel losses**. Each pair of correct rows has loss counts in a symmetric, downward-closed relation $E$ containing $(s,0)$. Every permitted pair of masks must be jointly realizable with other correct rows full, independently of the inputs, faulty set and reports.

Correct outputs must stay in the correct input range. Among all deterministic one-round rules, including those using names, the proposed minimum worst-case diameter ratio is $1/D$. Here $D$ is the first positive integer $k$ satisfying

$$
kf+\max_{(a,b)\in E}\left(\left\lceil\frac{k+1}{2}\right\rceil a+
\left\lfloor\frac{k+1}{2}\right\rfloor b\right)\ge n-2f.
$$

The rule averages ranks selected using the local loss count. The lower argument links labeled observations in different possible executions. Alternating a feasible pair gives the largest accumulated loss along a chain.

## Boundary and checks

Dolev and coauthors ([paper](https://groups.csail.mit.edu/tds/papers/Lynch/jacm86.pdf), Theorems 3 and 4) already give the exact ratio for cautious functions of the received multiset without losses when $n\ge3f+1$, and with $n-f$ received values when $n\ge5f+1$. These give the constants for $s=0$ and independent $s=f$ in those ranges. Schmid ([report](https://web.archive.org/web/2010/http://www.auto.tuwien.ac.at/Projects/SynUTC/documents/tr_183_1-108.ps)) already counts omissions over pairs of receivers and trims by the local omission count, which suggests the sufficient condition for strict contraction. The report assumes a uniform omission cap. The draft proves sufficiency for the joint budget. Prior omission models already use missing reports. Függer, Nowak and Schwarz ([preprint](https://arxiv.org/abs/1705.02898)) prove chain-length lower bounds for arbitrary loss patterns without equivocation. Li ([record](https://zenodo.org/records/24693269), abstract only read) gives a one-round optimum for capped rank weights, with no losses mentioned. The question here is the optimum for a general relation on two counts. Fixed missing senders can violate the mask assumption. The proof does not cover multiple rounds with memory.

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

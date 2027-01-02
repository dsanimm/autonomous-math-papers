# How many distinct strings survive a single deletion and an adjacent pair?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Quick verifier](dumb_verifier.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Finite verification does not establish the general proof. Priority and human review remain open.

Delete a single symbol and a disjoint adjacent pair from a word. Either burst may come first in the original word, and the two bursts may touch. How many different remaining strings can result if the number of runs is fixed?

## Candidate and assumptions

Take a word of length $n\ge3$ over $q\ge2$ symbols with $w$ changes between neighbors, hence $w+1$ runs. The draft proposes an exact maximum for each $(q,n,w)$ and a linear-time count for an individual word. It counts distinct outputs, so several deletion patterns may contribute just one trace.

A mismatch at either end identifies the retained segment between the bursts. The argument subtracts traces common to the two orders, including consecutive triples and an additional overlap from internal blocks of equal adjacencies.

The proposed binary characterization starts at $n=6$. For **ternary words of length at least seven**, the draft says exactly the three-symbol cycles reach the overall maximum. At length six both `012201` and `012012` give 13 traces, so the earlier length does not force cycling. For $q\ge4$ and $n\ge7$, the proposed equality condition is that every four consecutive symbols are distinct.

Part of this is easy. With four or more symbols the overall maximum is just the number of deletion patterns, $(n-2)^2$, and words whose every four consecutive symbols are distinct clearly reach it. The ternary lower bound is similar. The binary maximum, the ternary upper bound and the maxima for each number of runs take the longer argument in the draft.

## Boundary and checks

Prior work treats unrestricted deletions and bursts of a common length. The count of traces from one burst of three is also known, and Ye et al. (arXiv:2408.03113) name two bursts of different sizes as a future direction. This draft concerns the union of the two orders of lengths one and two. It leaves general unequal lengths open.

The quick check verifies 489 maximizing examples against the proposed profile for alphabet sizes 2, 3 and 4 through lengths 24, 15 and 12 respectively. **It exhausts words with first symbol fixed to zero only through length seven** for those alphabets. The Rust census covers the full tabulated lengths. A separate Python check enumerates equality patterns through length ten and reads the census CSV.

## Quick check

Run with Python 3.10 or newer from this folder, with assertions enabled.

~~~sh
python -B -I -S dumb_verifier.py
~~~

## Larger checks

[Rust search](search.rs) · [Census CSV](search.csv) · [Additional tests](falsify.py)

Use a **disposable copy** of this folder. The commands below replace the certificate and CSV. See the [shared instructions](../README.md) for shell and resource requirements.

~~~sh
rustc --edition=2021 -O -C overflow-checks=yes search.rs -o search
./search > search.csv
python -B - <<'PY'
import csv, json
from pathlib import Path

with open("search.csv", newline="") as f:
    rows = [[int(r["q"]), int(r["n"]), int(r["w"]), int(r["size"]), r["example"]]
            for r in csv.DictReader(f)]
Path("certificate.json").write_text(json.dumps(rows, separators=(",", ":")) + "\n")
PY
python -B -I -S dumb_verifier.py
# Optional
python -B falsify.py
~~~

# Can one set of holes maximize missing sums at every step?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Quick verifier](dumb_verifier.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Finite verification does not establish the general proof. Priority and human review remain open.

Keep both ends of an integer interval and delete some interior points. When sums may reuse a surviving point, can one placement of the holes maximize the missing totals for every number of summands?

The upper bounds on missing sums follow in a few lines from known counting lemmas of Freiman. The single placement that attains them all and the count for shifted generators are the further steps.

## Candidate and assumptions

Keep $[0,b]$ and $[k-b,k]$ in $[0,k]$. Remove $t$ points in runs of length at most $L$, with integer $b\ge1$, $1\le L\le t$ and

$$
k\ge\max\{2t+b+1,\ 2b+t+\lceil t/L\rceil\}.
$$

Write $t=dL+e$ with $0\le e<L$. For $j\ge1$ the proposed maximum count of missing integers in $[0,jk]$ is

$$
M_j=d\max(0,L-(j-1)b)+\max(0,e-(j-1)b).
$$

The argument limits the combined charge from both directions to each run. Packing full runs first, with single separators, is proposed to attain every maximum at once.

For survivors $A$, the genus counts nonnegative integers that cannot be formed by adding generators $qk+a$ with $a\in A$, allowing the empty sum. The draft proposes the same placement for all integer $q\ge2$, with maximum genus $kq(q+1)/2-q+\sum_{j=1}^{q+1}M_j$. At $k=18,b=1,t=8,L=3$, deleting $[2,4],[6,8],[10,11]$ gives genus 67 for $q=2$. Reflection preserves the deficit counts but gives 65 because the last layer is one-sided.

## Boundary and checks

Freiman's Lemma 2 and the definition after it distinguish two kinds of holes, and his Lemmas 4–5 give the reflection count used here. [Bardaji and Grynkiewicz](https://arxiv.org/abs/0904.3514) prove the same count for sums of two different sets. Hellus, Hoa and Stückrad already give a threshold for eventual fullness, and their argument gives the bound here with an extra factor $j$. For $b=1$, $L=t$ and $k\ge2t+2$, the upper bound $H_j(A)\le M_j$ also follows from curve theory, using a theorem of [Green and Lazarsfeld](http://www.numdam.org/item/CM_1988__67_3_301_0/). [Nagel](https://arxiv.org/abs/math/0209280) bounds the same counts for general curves. O'Neill and Pelayo give the genus for large shifts, and [Lee, O'Neill and Van Over](https://arxiv.org/abs/1712.06741) study when omitting generators leaves the largest gap unchanged. The draft asks for joint counts and simultaneous attainment, including the small shift $2k$. For $j\ge3$ alone the manuscript relaxes the density condition to $k\ge2t+1$ while retaining the space condition.

The quick check verifies two linear identities and 312 explicit examples by forming sumsets and counting representable integers. The Rust census writes grouped extrema to standard output. The certificate builder is separate. The optional Python test uses shortest paths on residue classes.

## Quick check

Run with Python 3.10 or newer from this folder, with assertions enabled.

~~~sh
python -B -I -S dumb_verifier.py
~~~

## Larger checks

[Rust search](search.rs) · [Certificate builder](make_certificate.py) · [Additional tests](falsify.py)

Use a **disposable copy** of this folder. The commands below replace the certificate. See the [shared instructions](../README.md) for shell and resource requirements.

~~~sh
rustc --edition=2021 -O -C overflow-checks=yes search.rs -o search
./search > search.csv
python -B make_certificate.py
python -B -I -S dumb_verifier.py
# Optional
python -B falsify.py
~~~

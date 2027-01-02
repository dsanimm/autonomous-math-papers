# Which cyclic orders have the second-lowest condition number?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Quick verifier](dumb_verifier.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Finite verification does not establish the general proof. Priority and human review remain open.

Put two kinds of positive edge weights around a directed cycle. Reordering them preserves the eigenvalues of the shift. How far above the best conditioning is the next distinct value, and how many labeled orderings attain it?

## Candidate and assumptions

Let $W$ be the cyclic shift with $k$ heavy edges of weight $\sqrt{ax}$ and $n-k$ light edges of weight $\sqrt a$, where $a>0$, $x>1$ and $2\le k\le n-2$. The product of the weights must differ from one so that $I-W$ is invertible. The draft measures the product of the Frobenius norms of this matrix and its inverse.

The proposed formula gives the first positive increase in the **squared** condition number. With $d=\gcd(n,k)$, the lowest level has $n/d$ labeled orderings. The next level has $n$ for $d=1,2$ and $2n$ for $d>2$. Rotations count separately. For instance, nine positions with three heavy edges give 18 second-place orderings.

The inverse expands into powers with disjoint supports. The resulting sum depends on heavy-edge counts in circular windows. The draft locates the first unavoidable excess in two complementary window lengths in the coprime case, or in a split residue class otherwise.

## Boundary and checks

The balanced minimum of the underlying product sum is familiar from Lampert and Shapira's walk problem. The candidate concerns the next distinct level and all its ties.

The same balanced orderings are known to minimize repulsive pair energies on a cycle ([Douthett and Krantz](https://doi.org/10.1063/1.531568); [Bushaw, Cody and Leffler](https://arxiv.org/abs/2407.18785); [Hubbard](https://doi.org/10.1103/PhysRevB.17.494) in physics). [Fratini and Rastelli](https://arxiv.org/abs/cond-mat/0701413) already give a lowest excitation cost of the same form as the gap here for $d>1$, for pair energies on an infinite chain. [Rolando](https://doi.org/10.5281/zenodo.25586430) studies one-step moves between such arrangements. [Procaccia and Rosenthal](https://arxiv.org/abs/1109.0832) treat an earlier case of the walk problem. [Raposo](https://arxiv.org/abs/2609.11774) and [Ivanisvili and Zhang](https://arxiv.org/abs/2609.27843) settle which order makes the same product sums largest. [Jenkinson](https://doi.org/10.1142/S179383090900035X) and [Sidorov](https://arxiv.org/abs/1108.3639) describe other problems solved by balanced words. The new part is a small step beyond the known minimum.

The quick verifier enumerates all words for 108 cases of $I-W$ through order 11 and compares both rational values and all attaining masks. The optional Rust scan reports the unscaled product sum for larger selected sizes. The separate Python test uses matrix elimination. These computations do not cover arbitrary complex shifts.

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
./search
python -B make_certificate.py
python -B -I -S dumb_verifier.py
# Optional
python -B falsify.py
~~~

**Claim.** Compute x/y as x*(1/y): round the reciprocal to p bits, multiply, and round again to p bits. For independent, uniformly random p-bit binary significands, round-to-nearest (any tie rule) and no overflow or underflow, the fraction P_p of pairs whose result differs from the correctly rounded quotient satisfies

P_p = 13/48 + c_p 2^(-p/2) + O(p^2 2^(-p)).

Here c_p is an explicit convergent series of cosines with arguments 2 pi (2^p sqrt(2kv) + 1/8), and |c_p| <= 0.53. So P_p tends to 13/48 = 0.27083...

**Scope.** Radix 2 only; an average over both operands; fixed divisors and directed rounding are not covered. The final O-constant is not explicit. It is not proved that c_p stays away from 0, so the order 2^(-p/2) is not proved optimal.

**Evidence.** Proof in `proof.md`. Exact counts for p = 2 to 24 (ties to even). Numerically, for p = 6 to 24 the difference from 13/48 + c_p 2^(-p/2), with the series truncated, is between 0.7 and 2.4 times 2^(-p). For binary32 (p = 24), 19,061,267,818,306 of 2^46 pairs are wrong (27.0877%). The counter matches direct enumeration of all pairs for p <= 11 (p = 11 is binary16).

**Closest prior work.** The limit 13/48 is Conjecture 1 of Brisebarre, Muller and Raina (IEEE Transactions on Computers, 2004; first in Muller's 2002 INRIA report RR-4532), with a heuristic sketch that already contains the two weights leading to the constant. The constant is therefore theirs. Reynolds (2019) still calls it a conjecture. The tools (reciprocal sawtooth sums, van der Corput's transform) are classical. New here, as far as we found: a proof, the convergence rate, the second-order term and the exact counts beyond p = 13. The citation search was incomplete.

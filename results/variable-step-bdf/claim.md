# How fast may the step grow in variable-step BDF4 and BDF5?

The k-step backward differentiation formula (BDFk) solves y' = f(t,y), f Lipschitz. Let every ratio of consecutive steps lie in (0,R], in any order.

**Result (computer-assisted proof).**

| k | ordinary zero-stability if R < S_k | weaker Li-Liao stability if R < R_k |
|---|---|---|
| 3 | S_3 = (1+√5)/2 (known) | R_3 = 3.4405… |
| 4 | S_4 = 1.2807… | R_4 = 1.5439… |
| 5 | S_5 = 1.1270… | R_5 = 1.2001… |

Each fails for R above its limit. Exact definition: for y'=0 with constant ratio r, the largest non-trivial characteristic root has modulus 1 at r = S_k and modulus r at r = R_k.

**Use S_k in practice.** Zero-stability bounds the effect of an error in any stored value. Li-Liao stability first divides starting errors by the step size. For y'=0 on a geometric grid whose last step is about a million times its first, a unit error in the worst-placed starting value grows about 6-fold at 0.98 S_k, but by 2.3·10^5, 6.5·10^5 and 6·10^4 (k=3, 4, 5) at 0.98 R_k.

**Known.** Grigorieff (1983) tabulated S_k as constant-ratio limits, so failure above them is not new. Earlier sufficient bounds found: 1.101 (k=4) and about 1.01 with side conditions (k=5), Calvo-Grande-Grigorieff 1990; 2.553 for R_3, Li-Liao 2022.

**Claimed as new.** Sufficiency right up to S_4, S_5, R_3, R_4, R_5 for arbitrary step sequences.

**Limits.** Fixed order; stiffness and BDF6 not covered. Codes that hold the step between increases may tolerate larger jumps. Guglielmi-Zennaro (2001) was not accessible. Equality R = S_k, R_k not settled.

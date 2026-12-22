**Claim.** Bin covering asks to group items of sizes in [0,1] into as many bins as possible, each with total at least 1. Dual Next-Fit puts each arriving item in the current bin and starts a new bin once the total reaches 1. In the worst case it covers half the optimum.

If an arbitrary list arrives in uniformly random order, Dual Next-Fit covers in expectation at least 0.57·OPT − o(OPT) bins as OPT→∞, uniformly over lists and with no condition on item sizes or number of items. The same holds for E DNF / E OPT with i.i.d. items from any fixed distribution with positive mean. If some optimal covering has an item larger than 1/2 in every bin, the constant is 0.6; for i.i.d. items the sampled lists must have this property.

**Evidence.** A written proof reduces the problem to two one-dimensional passage problems and a supremum over two parameters. An independent checker (referee_recheck.py) bounds these in integer and rational arithmetic: expected time per bin at most 1.74870, which gives 0.5718. None of 3,000 random perfectly packable distributions, drawn from seeds fixed before the final run and solved by recursion, violated the bounds.

**Closest prior work.** Fischer and Röglin (arXiv 1512.04719) proved 1/2+ε for discrete i.i.d. items and an upper bound of 2/3, and conjectured 2/3 is the truth. Their 2018 paper (LATIN 2018, Theorem 1) proves 0.501 in random order. A search to 22 December 2026 found nothing stronger; the constant in Fischer's 2019 dissertation (Bonn) could not be checked.

**Not claimed.** The gap to 2/3 stays open. The result is asymptotic and in expectation.

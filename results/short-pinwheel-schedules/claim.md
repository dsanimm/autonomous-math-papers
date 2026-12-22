**Question (Fujiwara et al., arXiv:2611.10624v2, Section 5):** "Can the period length in Theorems 3, 4 and 5 be bounded by a polynomial in n?"

**Setting.** One task is served per day. A task with real period a must be served at least l times in every ceil(l·a) consecutive days, for every l ≥ 1. Density is the sum of 1/a.

**Claim.** Yes, linearly. For n ≥ 2 and density at most 5/6, a valid schedule repeats after at most 26,892(n−1) days. For 17/20 with periods ≥ 4 the bound is 3,096,576(n−1); for 13/15 with periods ≥ 5 it is 50,135,040(n−1). Linear order is best possible.

**Known.** That paper proves less than 2^(n+1) by repeatedly merging the two rarest tasks. Its computer-checked cases for 8, 9 and 11 tasks are used here; only the 8-task case was re-checked. Shortening long periods is an old idea. New: one three-way merge recovers the density this costs.

**Effect.**
- Extreme periods (densities 1, 1/2, 1/4, …; n = 300): ordinary merging repeats a base word 2^292 times; the new schedule has 27,648 days.
- Realistic periods (longest/shortest = 1000, automotive data): ordinary merging is already linear, at most 124,500n days. On 40 random sets per size, its schedules were longer than the new ones by median factors 1.08 (n = 10), 1.86 (20) and 8.0 (300); period shortening alone gives 1.00, 1.45, 5.3.

**Limits.** For n ≤ 17 the 5/6 bound is no better than ordinary merging. The proof (`proof.md`) lacks independent review.

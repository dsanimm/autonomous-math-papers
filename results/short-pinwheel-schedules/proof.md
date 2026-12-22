# Linear period length at density 5/6 (and 17/20, 13/15)

## Setting

A task with real period a and density d = 1/a must be served at least l times in every ceil(l a) consecutive days, for every l >= 1. One task is served per day. P denotes the sum of all densities except the smallest.

Used from Fujiwara, Gutowski, Ouchi, Wolff, arXiv:2611.10624v2:

- **Monotonicity (Lemma 9).** A schedule stays valid when densities are lowered.
- **Unfolding (Lemma 10).** A task of density qy can be replaced by q tasks of density y, served in rotation.
- **Fold (proof of Lemma 8, eq. (1)).** Replacing the two smallest x_0 <= x_1 by 2x_1 lowers P by min(x_2 - x_1, x_1) >= 0, where x_2 is the next smallest.
- **Base (Lemma 7, computer-assisted; word lengths in Table 2).** For (m, delta, K) = (1, 5/6, 8), (4, 17/20, 9), (5, 13/15, 11): every instance with exactly K tasks, periods >= m and P <= delta has a valid schedule of length at most B = 498, 1008, 4080.

**Theorem 1.** Every instance with n >= 2 tasks and total density at most 5/6 has a valid periodic schedule of length at most 54 * 498 * (n-1) = 26,892 (n-1).

**Theorem 2.** For density 17/20 with periods >= 4 and 13/15 with periods >= 5 the same holds with 6 * 2^K * B, that is 3,096,576 (n-1) and 50,135,040 (n-1).

**Lower bound (counting; Korbely, Zenodo 24603979, for 3 to 5 tasks).** If one task has density d < 5/6 and the other n-1 are tiny, a schedule of length L serves the first at most L-n+1 times, so d <= (L-n+1)/L and L >= (n-1)/(1-d). Letting d tend to 5/6 gives instances that need L >= 6(n-1).

*Triple*: replace the three smallest x_0 <= x_1 <= x_2 by 3x_2. P falls by min(x_3, 3x_2) + x_1 - 2x_2, possibly negative. Valid by unfolding and monotonicity.

Ties are broken by one fixed rule: given numbers first, then created numbers in order of creation. In a run of folds the second smallest number never decreases, so created numbers appear in nondecreasing order and items are merged in nondecreasing order.

## Lemma 1 (gain)

Take N > K numbers x_0 <= ... <= x_{N-1}, x_1 > 0, and g = N-K. Let T = min(2x_1, x_{2g}), with x_{2g} read as infinity if 2g > N-1, and Delta = T - x_1 >= 0. Then folding down to K numbers, or one triple followed by folding down to K numbers, lowers P by at least Delta/3. If folding lowers P by less than Delta/3, then g >= 2 and x_2 - x_1 < Delta/3.

*Proof.* Assume Delta > 0. Let p be the largest index with x_p < T, so 1 <= p <= 2g-1. Put v_i = x_i for i <= p and v_{p+1} = T. Let a_j = v_{2j} - v_{2j-1} (2 <= 2j <= p+1) and b_j = v_{2j+1} - v_{2j} (3 <= 2j+1 <= p+1). They are >= 0 and sum to T - x_1 = Delta. Let alpha be the sum of the a_j. All created numbers are >= 2x_1 >= T.

*Folding.* For j <= floor((p+1)/2) <= g the j-th fold merges v_{2j-2}, v_{2j-1}, and the next smallest number is at least v_{2j}. It gains at least min(v_{2j} - v_{2j-1}, v_{2j-1}) = a_j, since v_{2j} <= T <= 2x_1. Later folds never lose. Total at least alpha.

*Triple (p >= 2).* Here min(x_3, 3x_2) >= v_3, so the triple gains at least v_3 + v_1 - 2v_2 = b_1 - a_1. The next folds merge (v_3,v_4), (v_5,v_6), ... and gain at least b_2, b_3, ..., b_{floor(p/2)}. The count falls by floor(p/2) + 1 <= g. Total at least Delta - alpha - a_1 >= Delta - 2 alpha.

If alpha >= Delta/3 (in particular if p = 1, where alpha = Delta), fold. Otherwise a_1 <= alpha < Delta/3, p >= 2, g >= 2, and the triple gains more than Delta/3. QED

## Lemma 2 (merged numbers stay small)

Start from n numbers and fold down to K. Let S_N be the state with N numbers, Delta_N the quantity of Lemma 1 for S_N, and A the maximum of Delta_N over K < N <= n. Call a number *re-merged* if it was created by a merge and is merged again.

**(a)** On the folding path every re-merged number is at most 2A.

**(b)** Suppose Delta_N = A > 0 and folding from S_N gains less than A/3. Apply the triple to S_N and fold down to K. Then every re-merged number is at most 4A, and at most 3A if it is not the number created by the triple.

*Proof of (a).* Let z = 2x_1 be created from S_N and re-merged. The g = N-K folds from S_N use the 2g first items in order, one of which is z. If x_{2g} < z, the 2g+1 items x_0..x_{2g} would all come before z, a contradiction. So x_{2g} >= 2x_1, Delta_N = x_1 and z = 2 Delta_N <= 2A.

*Proof of (b).* Write g = N-K >= 2, x_i for S_N, c_1 <= c_2 <= ... for the numbers created by folding from S_N, and c'_1 = 3x_2, c'_2 <= c'_3 <= ... for those created on the triple path. The triple path uses 3 + 2(g-2) = 2g-1 items.

*A number e in S_N created before S_N.* Say e was created from S_M, M > N, and set h = M-K. If the item of S_M with index 2h were below e, then 2h+1 items of S_M come before e. The M-N folds down to S_N use at most 2(M-N) of them, so at least 2g+1 items of S_N come before e, and the triple path, which uses 2g-1, does not reach e. So Delta_M = e/2 and e <= 2A.

*c'_1.* By Lemma 1, x_2 - x_1 < A/3. Also c'_1 is reached, so at most 2g-2 items of S_N lie below 3x_2, hence x_{2g} >= 3x_2 >= 2x_1 and A = Delta_N = x_1. So 3x_2 < 4A.

*c'_j, j >= 2.* Let w = c'_j/2 and r = x_1(S_{N-j}). Since c'_j is created at step j and used later, j <= g-2.

 1. *w <= 1.5 r.* w is the (2j+1)-th smallest of S_N with c'_1..c'_{j-1}, and r is the (2j+2)-th smallest of S_N with c_1..c_j. As x_2 < 4x_1/3, c_2 = 2 min(x_3, 2x_1) >= 2x_2, so c'_1 <= 1.5 c_2. By induction c'_i <= 1.5 c_{i+1} for i < j. Dropping c_1, at least 2j+1 items of the first collection are <= 1.5 r.
 2. *c_j <= c'_j.* c'_1 >= c_1, and by induction c'_i >= c_i, since each later merge on the triple path takes an item of higher rank from a collection that is larger item by item.
 3. *c_j is re-merged on the folding path.* Otherwise the 2g items used there are among S_N and c_1..c_{j-1}, so at least 2g-j+1 items of S_N come before c_j, hence before c'_j. With c'_2..c'_{j-1} this makes 2g-1 items before c'_j, which would then not be used. So c_j <= 2A by (a).
 4. Let X be the item of S_{N-j} with index 2(g-j) (infinity if none). If X >= 2r then r = Delta_{N-j} <= A, and c'_j = 2w <= 3r <= 3A.
 5. If X < 2r then X - r = Delta_{N-j} <= A. At least 2g+1 items of S_N with c_1..c_j are <= X, so at least 2g+1-j items of S_N are. If c'_j > X, these and c'_2..c'_{j-1} are at least 2g-1 items before c'_j, a contradiction. So c'_j <= X <= A + r. It remains to see r <= 2A (or c'_j <= 2A).
    - If r is one of c_1..c_j, it is merged next, so r <= 2A by (a).
    - If r is an item of S_N and r <= c_j, then r <= 2A by step 3.
    - If r is an item of S_N and r > c_j, exactly 2j+1 items precede it, namely c_1..c_j and j+1 items of S_N. The 2j+1 items defining w include at least j+2 items of S_N, so w >= r. Then 2r <= 2w = c'_j <= A + r, so r <= A.
    In every case c'_j <= 3A. QED

## Proof of Theorem 1

K = 8, B = 498.

*n < 16.* For 8 <= n <= 15 ordinary folding gives length at most 498 * 2^(n-8) <= 498 * 54 (n-1). For n < 8 the cited theorem gives less than 2^(n+1), which is smaller than the bound.

*n >= 16.* For kappa > 0 raise every density below kappa to kappa and fold. All entries of all states S_N, hence A(kappa) = max Delta_N, are continuous in kappa. As kappa -> 0, A tends to a positive limit, because Delta_16 = x_1 > 0. At kappa = d_1 all densities are equal, and Delta_N <= x_1(S_N) <= P/(N-1) <= (n-1) kappa/8. So some kappa in (0, d_1) satisfies A(kappa) = 3(n-1) kappa. Fix it, and an N with Delta_N = A.

*Feasible.* Raising adds at most (n-1) kappa = A/3 to P, and folds never add. By Lemma 1, folding from S_N, or the triple and then folding, removes at least A/3. So P <= 5/6 at 8 numbers. Densities stay at most 1: A <= P/8 gives P < 1 throughout, a fold creates at most 2P/8, a triple at most 3P/8. The base lemma applies.

*Length.* A number containing a task q-fold is at least q kappa, since a fold at least doubles and a triple at least triples each part. Put R = A/kappa = 3(n-1).

- If folding is used, the last merge around a task doubles a number that is a single task or, by Lemma 2(a), at most 2A. So q <= max(2, 4R) = 12(n-1). All q are powers of 2, so their least common multiple is at most 12(n-1).
- If the triple is used, tasks inside it have q = 3 * 2^b with q <= 8R = 24(n-1), by Lemma 2(b). Other tasks have q = 2^a <= 6R = 18(n-1). The least common multiple is 3 * 2^max(a,b) <= 54(n-1).

Unfolding a word of length at most 498 gives a schedule that repeats after at most 498 * 54 (n-1) days. QED

## Proof of Theorem 2

Here a triple close to K numbers could create a period below m, so it is used only at 2K numbers, where Delta = x_1 and all re-merges are bounded by counting.

*n < 2K.* The cited theorem gives less than 2^(2K), below the bound.

*n >= 2K.* As above there is kappa in (0, d_1) with x_1 = 3(n-1) kappa at 2K numbers, because x_1 <= (n-1) kappa/(2K-1) at kappa = d_1. Lemma 1 at N = 2K gives K numbers with P <= delta. Since (2K-1) x_1 <= delta + x_1/3, P stays below delta (6K-2)/(6K-4). A fold creates at most 2P/K (0.197 and 0.163), a triple at most 3P/(2K-2) (0.166 and 0.135), all below 1/m = 1/4 and 1/5. Before 2K numbers, created numbers are at most 2x_1, so nesting is at most 2x_1/kappa = 6(n-1). Afterwards at most K folds, or a triple and K-2 folds, multiply it by at most 2^K. The least common multiple is at most 6 * 2^K (n-1). QED

## When periods are not extreme

In ordinary folding with K = 8 the last number created is at most 2P/8 <= 5/24, so q <= (5/24) a_max and the length is at most 498 * 5/24 * a_max = 103.75 a_max. Densities may first be scaled up to total 5/6, after which the shortest period is at most 6n/5. If a_max <= rho * a_min, ordinary folding therefore already gives length at most 124.5 rho n for n >= 8. It is exponential in n only if rho is.

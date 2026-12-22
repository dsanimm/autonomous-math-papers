# Dual Next-Fit covers at least 0.57 OPT − o(OPT) bins in random order

## 0. Setting
Items have sizes in [0,1]. A bin is covered when its total is at least 1. **Dual Next-Fit (DNF)** puts every arriving
item in the current bin and opens a new bin as soon as the current one is covered. OPT(L) is the maximum number of bins
that can be covered. L is arbitrary and is presented in uniformly random order σ.

**Theorem.** (i) For every δ>0 there is K₀ such that E DNF(σL) ≥ (0.57−δ)·OPT(L) for every list L with OPT(L) ≥ K₀.
(ii) If in addition L has an optimal covering in which every bin has an item of size > 1/2, 0.57 can be replaced by 0.6.
(iii) The same constants hold for n i.i.d. items from any fixed distribution with positive mean, as n→∞, for
E DNF / E OPT. For the constant 0.6 the optimal coverings of the samples must have the property in (ii).

Two elementary facts. *Monotone*: enlarging sizes, or inserting items, never decreases the DNF count (the k-th bin
closes no later in the arrival sequence, by induction on k). *Superadditive*: DNF(L₁L₂) ≥ DNF(L₁)+DNF(L₂).

**Reduction to perfect bins.** Fix an optimal covering, K=OPT(L). In each covered bin lower sizes until the total is
exactly 1 (if there is an item >1/2, lower the other items first, so it stays >1/2). Delete all other items and all
zero items. OPT is still K and DNF does not increase. So L consists of K *configurations*, each a finite multiset of
positive sizes with sum 1.

## 1. The Poisson system
Every item of L gets its own Poisson process of rate 1/K. Z_s is the sum of sizes of all points up to time s. The mass
rate is 1. "Averaging over a configuration" means uniform over the K configurations. Definitions:

* A configuration is *large* if it has an item >1/2 (then exactly one). β = fraction of large configurations.
* For a large configuration, 1−Y is its large item, Y∈[0,1/2) is the total of its other items. F = law of Y.
* *Small* items are all items ≤1/2. D_s = mass of small points up to s, independent of the large points.
* w = β·E(1−2Y) ∈ [0,β]. So βE Y=(β−w)/2, and the mass rate of small items is 1−βE(1−Y) = 1−(β+w)/2.

Let θ be the expected time at which Z reaches 1. We bound θ in two ways (A and B). Section 6 passes to the real process.

## 2. Bound A (Lorden)
The jumps of Z are i.i.d. X, and E Z at passage equals θ (Wald, mass rate 1). Lorden's inequality gives, for passage of
any level b, E[passage time] ≤ b + E X²/E X. Here E X²/E X is the average over configurations of Σx².
For a large configuration with large item l, Σx² ≤ l²+(1−l)² ≤ l since l∈[1/2,1]. Otherwise Σx² ≤ 1/2.
So E X²/E X ≤ (1−β)/2+βE(1−Y) = (1+w)/2, and

    θ ≤ A := 3/2 + w/2.                                                                    (A)

## 3. Bound B
Let N be the number of large points up to and including the passage time. E N = βθ, and N ≤ 2 since two large
items exceed 1. Let G₁<G₂ be the first two large times. N≥1 implies D(G₁−)<1. N=2 implies D(G₂−)<Y, with Y the
complement of the first large item. Y is independent of D and of G₂. Hence

    βθ ≤ p+κ,   p = P(D(G₁−)<1),   κ = P(D(G₂−)<Y).                                         (B0)

G₁ and G₂ are the first and second points of a Poisson process of rate β, independent of D and Y.
Rescale time so that this rate is 1; all other rates are divided by β.

**p.** D has jumps ≤1/2 and mass rate m=(1−(β+w)/2)/β. So p ≤ p̄(m), where p̄(m) is an upper bound for P(one unit-rate
kill occurs before a compound Poisson process with jumps in (0,1/2] and mass rate m reaches 1).

**κ at a fixed y>0.** Call small items ≥y *closers*, with total rate a. The rest have sizes <y; let m be their mass
rate divided by y. D(G₂−)<y requires no closer and rest <y. So its probability is at most Ψ(a,m) := the supremum of
P(two unit-rate kills occur before any closer and before a compound Poisson process with jumps in (0,1) of mass rate m
reaches 1). Ψ is nonincreasing in both arguments (delete or thin points).

**Score.** Give a small item x the score min(2,x/y) at level y. A closer scores ≤2, any other small item scores x/y. So
2a+m ≥ T(y) for any lower bound T(y) of the total score rate.

*Configurations without a large item.* All x≤1/2 and y≤1/2. By concavity min(2,x/y) ≥ 2x·min(2,1/(2y)).
Summing, the score is ≥ 2min(2,1/(2y)) ≥ 4(1−y), because 1/(2y) ≥ 2−2y is (2y−1)²≥0.

*Large configurations with complement Y'.* Σmin(2,x/y) ≥ min(2,Y'/y).

So with C=4(1−β)/β we may take

    T(y) = C(1−y) + E min(2,Y'/y),     Y' ~ F.

For y=0 we have κ-contribution 0, and we set T(0)=C+2 (that is, ratio score 2 for every Y').

**Convex majorant.** Let φ̃:[0,∞)→R be convex, nonincreasing, with φ̃(2a+m) ≥ Ψ(a,m) for all a,m≥0. Then κ ≤ ∫φ̃(T(y))dF(y).

**Symmetry lemma.** Let S be a set of y's of F-measure s (split atoms with an auxiliary uniform variable). Then
∫_S E min(2,Y'/y)dF ≥ ∫∫_{S×S} min(2,y'/y) = ½∫∫_{S×S}[min(2,r)+min(2,1/r)] ≥ s², with r=y'/y.
Indeed if r∈[1/2,2] the bracket is r+1/r≥2, otherwise one of the two terms equals 2. (For y or y' zero one term is 2.)

Also ∫_S y dF ≤ min(E Y, s/2) = ∫₀^s ½·1{v<2E Y}dv, and 2E Y=(β−w)/β=:q. Therefore, for every S of measure s,

    ∫_S T dF ≥ ∫₀^s Λ(v)dv,   Λ(v) = C(1−½·1{v<q}) + 2v,  a nondecreasing function on [0,1].

**Rearrangement.** Let T↑ be the nondecreasing rearrangement of T on [0,1]; H(s)=∫₀^s(T↑−Λ) ≥ 0. By convexity
φ̃(T↑)−φ̃(Λ) ≤ −h·(T↑−Λ), where h(v)=−φ̃'(T↑(v)) (right derivative) is ≥0 and nonincreasing. Integration by parts gives
∫h dH = h(1)H(1)+∫H d(−h) ≥ 0. Hence

    κ ≤ κ̄(C,q) := ∫₀¹ φ̃(Λ(v))dv,     θ ≤ B := (p̄(m)+κ̄(C,q))/β.                            (B)

## 4. The two one-dimensional passage problems (computer part)
*Closers.* Killing at rate 1 with closers at rate a is killing at rate 1+a where each kill is a success with
probability 1/(1+a). Rescaling time, Ψ(a,m) = (1+a)^(−2)·Ψ(0,m/(1+a)).

*Supersolutions.* Jumps lie in (0,X], X=1 or 1/2, mass rate m>0; g is the remaining gap. Suppose u₂,u₁:[0,1]→[0,∞) are
nondecreasing and for all g∈(0,1], x∈(0,X], with u(g−x) replaced by 0 if x>g,

    [u₂(g)−u₂(g−x)]/x ≥ (1−u₂(g))/m,     [u₁(g)−u₁(g−x)]/x ≥ (u₂(g)−u₁(g))/m.

Integrate against xν(dx), where ν is the jump measure, ∫xν=m: Σ-rate·[u₂(g)−u₂(g−x)] + u₂(g) ≥ 1, and likewise
for u₁ with right side u₂(g). So u₂(gap) before the kill (then 1), respectively u₁ before the first kill and u₂ between
kills (then 1), stopped at passage (value 0) are nonnegative supermartingales. Hence P(one kill before passage) ≤ u₂(1)
and P(two kills before passage) ≤ u₁(1), for every ν with mass rate m. The bound is uniform in ν.

*Checking on a grid.* `cert.py` takes u piecewise linear on a grid of step 1/400 (with X a multiple of the step). For
fixed g the quotient in x is monotone on each linear piece, so it is minimised at grid points g−x, or is the slope of the
cell of g. For a fixed grid point z≤g the quotient (u(g)−u(z))/(g−z) is monotone in g inside a cell. So it is enough to use
both ends of each cell for the left side, the lower end for the subtracted u and the upper end for u₂ on the right. For
x>g it is enough that u(g)(1+m/X) ≥ right side. Adding a constant to u keeps the quotients and lowers the right side;
the program adds the constant that makes every inequality true. The results are upper bounds for each m.

*Majorant.* φ̃ is piecewise linear with step 0.05 on [0,8], constant afterwards; integer node values (unit 1e−9) are in
`phi_majorant.json`. `verify.py` checks convexity and monotonicity in integers, and φ̃(2a+m) ≥ Ψ(a,m) on boxes, always
rounding a and m down inside Ψ and 2a+m up inside φ̃. For 2a+m>8 use monotonicity of Ψ.

Computations are in double precision with one-sided rounding of all grids and 1e−9 slack. They are not interval arithmetic.
The margin at the end is 5·10⁻³ in Θ.

## 5. Supremum over (β,w)
Let Θ = sup over 0≤w≤β≤1 of min(A,B) (A alone if β≤0.4, giving ≤1.7). p̄ is nonincreasing in m; κ̄ is
nonincreasing in C and nondecreasing in q. So on a box [β₀,β₁]×[w₀,w₁]: A ≤ 3/2+min(w₁,β₁)/2, and B is at most its value
with m,C computed at the upper corner, q=min(1,(β₁−w₀)/β₁), and denominator β₀. Subdividing until every box is
below 1/0.57 = 1.75438… succeeds (8040 boxes). Point evaluations give Θ≈1.7487, attained near β≈0.6, w≈0.5.
If β=1, then C=0, p≤1 and B ≤ 1+½∫₀²φ̃ ≤ 1.6530 < 5/3 for every w.

This proves θ ≤ Θ < 1/0.57 for every perfect system (θ<5/3 if all configurations are large).

## 6. From the Poisson system to a finite list in random order
Give the items of L independent uniform arrival times in [0,K]; the order is uniformly random. Fix ℓ≥1 and η∈(0,1), and let
K→∞. All o(1) below depend on K,ℓ,η only. Cut [0,K] into ⌊K/ℓ⌋ blocks of length ℓ. By superadditivity E DNF(σL) is
at least ⌊K/ℓ⌋ times the expected count V of one block run separately.

*Coupling.* In a block an item arrives at offset s with density 1/K on [0,ℓ]. Delete it with probability 1−e^(−s/K). The
remaining density is that of the first point of its Poisson process of rate 1/K. By monotonicity it suffices to treat
the process of first points. Further points of an item in the block are *repeats*. An item has at most (ℓ/K)²/2 expected
repeats.

Let t₁=0<t₂<… be the starting times of bins before ℓ. Their number I satisfies I ≤ V+1, and E I² ≤ (1+ℓ)²+ℓ since I ≤ 1+Z_ℓ. Let
τᵢ=min(t_{i+1},ℓ)−tᵢ, so Στᵢ=ℓ. Each tᵢ is a stopping time of the Poisson processes, so after tᵢ they start afresh.

*A with repeats.* If the repeats in bin i have mass ≤η, bin i closes no later than the fresh Z passes 1+η. By section 2
for level 1+η, E[τᵢ|past] ≤ A+η+ℓ·P(repeat mass in the block >η | past).

*B with repeats (β>0.4).* Let τ' be the minimum of τᵢ and the first repeat of a large item. Let N count large points in
(tᵢ,tᵢ+τ'], so E N=βE τ' and E τᵢ ≤ E τ'+ℓP(a large item repeats). N≤2: if the first two large points are not repeats, the bin closes
at the second at the latest; otherwise we stop there. N≥1 implies that small non-repeats had mass <1 just before G₁, hence
D(G₁−)<1+η or the repeat mass exceeds η. N=2 implies that small non-repeats had mass <Y just before G₂.

For the last event, for each y>0 select from each configuration small items, in a fixed order, until their total score is at
least 4 or all are taken. The selected score of a configuration is ≤6 and at least the lower bound used in section 3
(those bounds are ≤4). Let ρ(y)=Σmin(1,x/y) over repeats of selected items in the block; Eρ(y) ≤ 6K(ℓ/K)²/2 = 3ℓ²/K.
If N=2, Y=y and ρ(y)≤η, then before G₂ there was no selected point of size ≥y (a non-repeat would close the bin and a
repeat would give ρ≥1), and the selected points sum to less than (1+η)y. The probability of this is at most
Ψ(a,m/(1+η)) ≤ φ̃(T(y)/(1+η)) ≤ φ̃(T(y))+cη, since T ≤ C+2 ≤ 8 for β≥0.4 and φ̃ is Lipschitz. The mark Y of the first large
point after tᵢ is independent of the small points, so P(ρ(Y)>η, bin i starts) ≤ 3ℓ²/(ηK).

Similarly P(D(G₁−)<1+η) ≤ (1+η)p̄(m): dividing masses by 1+η keeps jumps ≤1/2 and gives mass rate m/(1+η), that is, a
process slowed by 1+η; for its passage time τ at normal speed the probability is 1−E e^(−(1+η)τ) ≤ (1+η)(1−E e^(−τ)).

So every started bin has E[τᵢ] ≤ Θ+c'η plus an error whose sum over i≤i₀ is o(1) as K→∞ for each fixed i₀ (expected repeat mass
in the block ≤ℓ²/(2K), expected repeats of large items ≤ℓ²/(2K)). The bins i>i₀ contribute at most ℓ·E[I;I>i₀] ≤ ℓE I²/i₀. Hence
ℓ ≤ (Θ+c'η)E I+o(1), and E V ≥ ℓ/(Θ+c'η) −1−o(1). Therefore

    E DNF(σL)/K ≥ (1/ℓ−1/K)(ℓ/(Θ+c'η)−1−o(1)).

Let K→∞, then ℓ→∞ and η→0: liminf ≥ 1/Θ > 0.57, uniformly over lists with OPT=K. This is (i). With β=1 it gives
1/1.653 > 0.6, which is (ii). For (iii) condition on the sampled multiset: its order is uniform, so for each δ>0
E DNF ≥ (0.57−δ)E OPT − K₀, and E OPT grows linearly in n. ∎

## 7. What is routine and what is not
Bound A is due to Fischer and Röglin (their Theorem 20 uses Lorden's inequality; with w free it is the same step). It
gives nothing better than 1/2 as w→1. New are bound B: counting large items, the capped score min(2,x/y), the symmetry lemma, which
treats all scales of gaps at once, and the rearrangement step; and section 6, which needs no condition on the number of items.

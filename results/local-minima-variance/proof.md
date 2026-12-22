# Variance of the number of local minima of a random vertex ordering

**Setting.** G is a finite simple graph, its vertices are ordered uniformly at random, and X is the number of vertices that precede all their neighbours. Write N(v) for the neighbourhood, a_v = |N(v)|+1, Δ for the maximum degree, D = Δ+1 (so a_v ≤ D), and c_uv = |N(u)∩N(v)|. A *P3* is a vertex set {x,m,y} inducing exactly the two edges xm, my; x and y are its *ends*. t is the maximum number of pairwise disjoint P3s. If t ≥ 1 then Δ ≥ 2, so D ≥ 3.

**Theorem.** For every G with t ≥ 1:

1. Var X = Σ_{uv∈E} (1/a_u − 1/a_v)² + Σ_{uv∉E} 2c_uv / (a_u a_v (a_u+a_v−c_uv)), sums over unordered pairs.
2. Var X ≥ (11/36) · t/D².
3. Var X ≥ (2 − K/D) · t/D² with the absolute constant K = 2·10⁷. (For D ≥ 10⁷ the proof gives 2 − 10416/D.)
4. For all Δ ≥ 2 and t ≥ 1 some graph has maximum degree Δ, packing number t and Var X = t · (2/(D(D−1))) · (1 − 2/(D(D−1))).

Hence the infimum of Var X / t over graphs of maximum degree Δ with t ≥ 1 equals (2+O(1/Δ))/Δ², also when t is prescribed.

## 1. The identity

Let I_v be the indicator that v precedes N(v); E I_v = 1/a_v. If uv ∈ E then I_u I_v = 0, so Cov = −1/(a_u a_v).

Let uv ∉ E, a=a_u, b=a_v, c=c_uv. The union U of the closed neighbourhoods has a+b−c elements. If I_u=I_v=1, the first element of U is u or v. Given that u is first in U (probability 1/|U|), the order of the rest is uniform, and I_u=1 holds; I_v=1 needs v first in its closed neighbourhood, which does not contain u, so it has probability 1/b. By symmetry P(I_u=I_v=1) = (1/a+1/b)/(a+b−c) = (a+b)/(ab(a+b−c)), and subtracting 1/(ab) gives Cov = c/(ab(a+b−c)).

Therefore Var X = Σ_v (1/a_v − 1/a_v²) − Σ_{uv∈E} 2/(a_u a_v) + Σ_{uv∉E} 2c_uv/(a_u a_v(a_u+a_v−c_uv)).
Since v has a_v−1 neighbours, 1/a_v − 1/a_v² = (a_v−1)/a_v² = Σ_{u∈N(v)} 1/a_v². Summing over v, each edge uv receives 1/a_u²+1/a_v², which with −2/(a_u a_v) gives (1/a_u−1/a_v)². ∎

A nonadjacent pair with c common neighbours is the pair of ends of exactly c P3s. So, with δ(uv) = (1/a_u−1/a_v)² and, for a P3 S with ends y,z, ω(S) = 2/(a_y a_z(a_y+a_z−c_yz)),

  Var X = Σ_{edges} δ + Σ_{P3s S} ω(S),   ω(S) ≥ 2/(a_y a_z(a_y+a_z)).  (∗)

## 2. Distributing the variance over a packing

Fix t disjoint P3s ("triples"). Give each term of (∗) to triples as follows.
- An edge with both ends in one triple gives all of δ to it. Any other edge gives δ/2 to each triple that contains one of its ends (at most two).
- A P3 S with |S∩T| ≥ 2 for some triple T gives all of ω(S) to T. T is unique, since the triples are disjoint and |S|=3. Any other S gives ω(S)/3 to each triple it meets (at most three).

Nothing is given twice and all terms are ≥ 0, so Var X ≥ Σ_T φ(T), where φ(T) is what T receives. It suffices to bound φ(T) for one triple T={u,w,v} with middle w. Put a = a_w ≥ 3.

## 3. Proof of 2

Let b = max(a_u,a_v). For each of the a−2 vertices x ∈ (N(w)∪{w})∖{u,v} define a P3 S_x: S_w = T; if x≠w is adjacent to both u and v, S_x={u,x,v}; if x is not adjacent to u, S_x={x,w,u}; otherwise S_x={x,w,v}. These are P3s, they are distinct, and each contains at least two vertices of T, so T receives all of each. The ends of S_x include u or v, and in every case the denominator a_y a_z(a_y+a_z) is at most D·b·(D+b) ≤ 2D²b. Hence T receives at least (a−2)/(D²b) ≥ a/(3D²b), using a ≥ 3.

If b ≤ a this is ≥ 1/(3D²). If b > a, put h = b/a − 1 > 0. The edge from w to the endpoint of size b lies inside T and gives (1/a−1/b)² = h²/b² ≥ h²/D². So D²φ(T) ≥ 1/(3(1+h)) + h² ≥ 1/3 − h/3 + h² ≥ 1/3 − 1/36 = 11/36. ∎

## 4. Proof of 3

For D ≤ 10⁷ the right side is ≤ 0. Let D ≥ 10⁷. We show D²φ(T) ≥ 2 − 10416/D. Suppose φ(T) < 2/D² (otherwise done).

**Step 1: comparable sizes.** Let e=yz be an edge meeting T with a_y ≤ a_z/3. Then δ(e) = (1−a_y/a_z)²/a_y² ≥ (4/9)/(D/3)² = 4/D², and T receives at least half, 2/D², a contradiction. So the sizes at the two ends of any edge meeting T differ by a factor less than 3. In particular a/3 < a_u, a_v < 3a, and a_x < 9a for all x ∈ N(w)∪N(u)∪N(v). Put B = min(D,9a); all these sizes are ≤ B, and a ≥ B/9.

**Step 2: a is large.** If a_u=a_v=a then T, a P3, gives itself ω(T) ≥ 1/a³ ≥ 1/(a²(a+1)²). Otherwise an edge inside T has unequal end sizes, one of them a, and gives at least (1/a−1/(a+1))² = 1/(a²(a+1)²): for an integer b ≠ a, |1/a−1/b| = |b−a|/(ab), which is ≥ 1/(a(a+1)) if b > a and ≥ 1/(a(a−1)) if b < a. So a(a+1) > D/√2 ≥ 7.07·10⁶, hence a ≥ 2604.

**Step 3: near-twins or nearly disjoint.** Consider the edge wu. Let M=N(w)∩N(u), P=N(w)∖(N(u)∪{u}), P'=N(u)∖(N(w)∪{w}), m=|M|, q=|P|+|P'|. Then a=m+|P|+2, a_u=m+|P'|+2, and v∈P. For x∈(P∪P')∖{v}, y∈M let z be the vertex of {u,w} not adjacent to x and z' the other one. If x~y, then {x,y,z} is a P3 with middle y; if x≁y, then {x,z',y} is a P3 with middle z'. The pair (x,y) can be recovered from the set, so these m(q−1) P3s are distinct, and each meets T in exactly one vertex. Such a set has two vertices in another triple T' only if {x,y}⊂T'; each x has at most two such y and each y at most two such x, so this excludes at most 2·min(m,q−1) sets. At least min(m,q−1)·(max(m,q−1)−2) sets remain, and each gives T one third of ω ≥ 2/(B²·2B) = 1/B³.

As m+q ≥ m+|P| = a−2, max(m,q−1) ≥ (a−3)/2. If min(m,q−1) ≥ 216, T receives at least 216·((a−3)/2−2)/(3B³) = 36(a−7)/B³ ≥ 18a/B³ ≥ 2/B² ≥ 2/D² (using a ≥ 14, a ≥ B/9), a contradiction. So **m ≤ 215 or q ≤ 216**, and the same holds for the edge wv.

**Step 4, case I: m ≤ 215 for one of the two edges**, say wu. Put b=a_u, r=a/D, s=b/D, k=217. Each x∈P gives the P3 {x,w,u} with ends x,u; each x∈P' gives {w,u,x} with ends w,x. All contain w and u, so T receives all of each. |P| ≥ a−k and |P'| ≥ b−k, and a_x ≤ D, so
D²φ(T) ≥ 2(a−k)/(b(1+s)) + 2(b−k)/(a(1+r)) ≥ 4/√((1+r)(1+s)) − 2k(1/a+1/b) ≥ 4/√((1+r)(1+s)) − 8k/a,
by the AM–GM inequality and b > a/3.
- If r,s ≤ 1/2, the first term is ≥ 8/3 and 8k/a ≤ 2/3 because a ≥ 2604 = 12k. So D²φ(T) ≥ 2.
- Otherwise a > D/6 (as b < 3a), the first term is ≥ 2, and D²φ(T) ≥ 2 − 48k/D = 2 − 10416/D.

**Step 4, case II: q ≤ 216 for both edges.** Then |a_u−a|, |a_v−a| ≤ 216. At most 215 vertices of N(w)∖{u,v} are not adjacent to u (v itself is one of the ≤216 counted), and likewise for v. So, counting also w, c_uv ≥ 1+(a−3)−430 = a−432. The c_uv P3s with ends u,v all go to T. Together they give 2c_uv/(a_u a_v(a_u+a_v−c_uv)), where a_u,a_v ≤ min(D,a+216) and a_u+a_v−c_uv ≤ a+864.
- If a ≥ D/2: D²φ(T) ≥ 2(a−432)/(a+864) = 2(1−1296/(a+864)) ≥ 2 − 5184/D.
- If a < D/2: φ(T) ≥ (2/a²)·(1−432/a)/((1+216/a)²(1+864/a)). The last factor increases with a for a > 432 and is above 0.53 at a = 2604, so for a ≥ 2604 it exceeds 1/4, so φ(T) ≥ 1/(2a²) > 2/D². ∎

## 5. Proof of 4

Let H be the complete graph on D ≥ 3 vertices minus one edge yz. Some vertex is adjacent to all others, so the maximum degree is D−1=Δ. Every P3 in H contains y and z, so H has packing number 1. X=2 if y,z are the first two vertices, and X=1 otherwise; the probability of the former is p=2/(D(D−1)), so Var X=p(1−p). Take t disjoint copies: variances add, since the orders induced on the copies are independent. ∎

## 6. Two consequences

**(a) Vertex deletion.** Let s be the least number of vertices whose removal leaves a disjoint union of cliques. A graph is such a union iff it has no P3, so t ≤ s ≤ 3t (delete all vertices of a maximum packing). Thus Var X ≥ (11/108)·s/D².

**(b) Normal limits for bounded degree.** Fix Δ and take graphs G_i of maximum degree ≤ Δ with Var X_i > 0. The standardised X_i converge to the normal law iff t(G_i) → ∞.
*If:* clique components add constants to X, so drop them; let n' be the number of remaining vertices. Let U be the vertex set of a maximum packing, |U|=3t. G−U is a union of cliques; by connectedness each such clique in a non-clique component has a vertex adjacent to U, so there are at most 3tΔ of them, each of size at most Δ. So n' ≤ 3t(1+Δ²). The known dependency-graph bound (Baldi–Rinott 1989, Rinott 1994; stated for this count as Corollary 2 of de Panafieu et al., arXiv 2611.17989) bounds the Kolmogorov distance to the normal law by CΔ⁴n'/(Var X)^{3/2} with C absolute. By part 2 this is O_Δ(t^{−1/2}).
*Only if:* if t stays bounded along a subsequence, so does n', and X_i takes a bounded number of values there; no such sequence has a normal limit.
Only this item uses a cited theorem.

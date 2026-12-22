> **What this is.** The report of Gemini Helium, the outside model that checked this result and tried to find faults in it. It was written **before the final corrections**, so some points below were fixed afterwards. The current statement is in [claim.md](claim.md). Files that the report mentions but that are not in this folder were the checker's own working files.

# Referee Report: `proof_t05`

**Reviewed folder:** ``  
**Review date:** 22 December 2026  
**Overall assessment:** The core mathematical results—Theorem 1 (variance identity), Theorem 2 ($\mathrm{Var}(X) \ge \frac{11}{36} t/D^2$), Theorem 3 ($\mathrm{Var}(X) \ge (2 - K/D) t/D^2$ with $K = 2\cdot 10^7$, and $2 - 10416/D$ for $D \ge 10^7$), Theorem 4 (exact variance and packing number of $t(K_D - e)$), the $C_6$ value $1.2\,t/D^2$, and both consequences in Section 6—are **mathematically sound**. No counterexample or substantive proof error was found. Only minor precision, wording, and citation fixes are needed.

---

## Summary of Verdicts

| Part | Topic | Verdict |
|---|---|---|
| 1 | Section 1: variance identity | **PROVED** |
| 2 | Section 2: variance distribution over a packing | **PROVED** |
| 3 | Section 3: the $11/36$ lower bound | **PROVED** |
| 4 | Section 4: the sharp constant $2 - K/D$ & "Hence..." line | **GAP (you can fix it: give the fix)** |
| 5 | Section 5: $K_D - e$ and $t$ disjoint copies | **PROVED** |
| 6 | Section 6: $C_6$ value and consequences (a), (b) | **PROVED** |
| 7 | Independent exhaustive & random exact checks | **PROVED** |
| 8 | Prior work up to 22 December 2026 | **GAP (you can fix it: give the fix)** |
| 9 | Every sentence of `claim.md` | **GAP (you can fix it: give the fix)** |

---

## 1. Variance identity (Section 1) — **PROVED**

Derived from first principles:
- Writing $I_v = \mathbf{1}[v \text{ precedes } N(v)]$ and $a_v = |N[v]| = |N(v)|+1$, $\mathbb{E}I_v = 1/a_v$ and $\mathrm{Var}(I_v) = (a_v-1)/a_v^2 = \sum_{u\in N(v)} 1/a_v^2$. For an isolated vertex, $N(v)=\emptyset$, $I_v\equiv 1$, $a_v=1$, and both sides vanish.
- For $uv \in E$, $I_u I_v = 0$, so $\mathrm{Cov}(I_u,I_v) = -1/(a_u a_v)$.
- For distinct $uv \notin E$, $u \notin N[v]$ and $v \notin N[u]$, so $N[u]\cap N[v] = N(u)\cap N(v)$ has size $c_{uv}$, and $U = N[u]\cup N[v]$ has size $a_u+a_v-c_{uv} \ge \max(a_u,a_v) \ge 1$. This holds for $c_{uv}=0$, isolated vertices, and vertices in distinct components. Conditioning on the first vertex $w^*$ of $U$: $I_u=I_v=1$ requires $w^* \in \{u,v\}$ (disjoint events, each of probability $1/|U|$). Given $w^*=u$, $I_u=1$ holds and the relative order on $U\setminus\{u\} \supseteq N[v]$ is uniform, so $\mathbb{P}(I_v=1\mid w^*=u) = 1/a_v$ (including $a_v=1$ when $v$ is isolated). By symmetry,
  $$\mathbb{P}(I_u=I_v=1) = \frac{1/a_v + 1/a_u}{a_u+a_v-c_{uv}} = \frac{a_u+a_v}{a_u a_v(a_u+a_v-c_{uv})},$$
  and subtracting $1/(a_u a_v)$ gives $\mathrm{Cov}(I_u,I_v) = c_{uv}/(a_u a_v(a_u+a_v-c_{uv}))$ (zero when $c_{uv}=0$ or in different components).
- Summing $\mathrm{Var}(I_v)$ and $2\mathrm{Cov}(I_u,I_v)$ over unordered pairs merges $\sum_{uv\in E}(1/a_u^2 + 1/a_v^2 - 2/(a_u a_v)) = \sum_{uv\in E}(1/a_u - 1/a_v)^2$.
- Each induced $P_3$ has a unique middle vertex (degree 2 inside the triple) and unique non-adjacent end pair $\{y,z\}$, so non-adjacent pairs with $c_{yz}$ common neighbours split bijectively into $c_{yz}$ equal terms $\omega(S) = 2/(a_y a_z(a_y+a_z-c_{yz})) \ge 2/(a_y a_z(a_y+a_z))$, since $c_{yz}\ge 0$ and $a_y+a_z-c_{yz} > 0$.
- The identity holds for all finite simple graphs (including $t=0$, where $\mathrm{Var}(X)=0$). Verified by brute-force enumeration of all $n!$ permutations on all 208 non-isomorphic graphs with $1\le n\le 6$.

---

## 2. Distributing the variance over a packing (Section 2) — **PROVED**

Let $\mathcal{T}$ be a packing of $t$ pairwise disjoint $P_3$'s.
- Edge $e \in E$: if $e \subset T$ for some $T\in\mathcal{T}$, $T$ is unique (disjointness) and receives $\delta(e)$; otherwise $e$ meets 0, 1, or 2 triples and each receives $\delta(e)/2$, totalling $\le \delta(e)$.
- Induced $P_3$ $S$ ($|S|=3$): if $|S\cap T|\ge 2$, then for any disjoint $T'\neq T$ we have $|S\cap T'| \le 3-2 = 1$, so $T$ is unique and receives $\omega(S)$. Otherwise $|S\cap T|\le 1$ for all $T$, so $S$ meets at most 3 triples and each receives $\omega(S)/3$, totalling $\le \omega(S)$.
- Edges and $P_3$'s are separate sums in $(\ast)$, all $\delta(e)\ge 0$ and $\omega(S)>0$, and every dropped term (unassigned fractional share of edges/triples not hitting $\mathcal{T}$) is non-negative. Thus $\mathrm{Var}(X) \ge \sum_{T\in\mathcal{T}}\varphi(T)$.

---

## 3. The $11/36$ bound (Section 3) — **PROVED**

- **Small $\Delta$ / $D=2$:** If $D=2$ (so $\Delta=1$), $G$ is a disjoint union of $K_2$ and $K_1$, which has no $P_3$, so $t=0$ and $\mathrm{Var}(X)=0 = (11/36)t/D^2$. Theorem 2 assumes $t\ge 1$, which implies $\Delta \ge 2$ and $D \ge 3$.
- For a triple $T=\{u,w,v\}$ with middle $w$: $a=a_w \ge 3$, $b=\max(a_u,a_v) \in [2,D]$, and $|N[w]\setminus\{u,v\}| = a-2 \ge 1$.
- Checking each $S_x$: $S_w=T$ is a $P_3$ with $S_w\setminus T = \emptyset$. For $x\in N(w)\setminus\{u,v\}$: if $x\sim u,v$ then $\{u,x,v\}$ is a $P_3$ (as $uv\notin E$); if $x\not\sim u$ then $\{x,w,u\}$ is a $P_3$; if $x\sim u, x\not\sim v$ then $\{x,w,v\}$ is a $P_3$. In all three cases $S_x\setminus T = \{x\}$ and $|S_x\cap T|=2$, so the $a-2$ sets are pairwise distinct and $T$ gets full $\omega(S_x)$ for each.
- Every $S_x$ has $u$ or $v$ as an end (size $\le b$) and the other end of size $\le D$, so $a_y a_z(a_y+a_z) \le Db(D+b) \le 2D^2 b$, giving $\omega(S_x) \ge 1/(D^2 b)$ and $\varphi(T) \ge (a-2)/(D^2 b) \ge a/(3D^2 b)$ (since $3(a-2)\ge a \iff a\ge 3$).
- If $b\le a$, $\varphi(T) \ge 1/(3D^2) > 11/(36D^2)$.
- If $b > a$, set $h = b/a - 1 > 0$. The edge inside $T$ from $w$ to an end of size $b$ contributes $(1/a - 1/b)^2 = h^2/b^2 \ge h^2/D^2$ (disjoint from the $P_3$ sum). Using $1/(1+h) \ge 1-h$ for $h>0$,
  $$D^2\varphi(T) \ge \frac{1}{3(1+h)} + h^2 \ge \frac{1}{3} - \frac{h}{3} + h^2 = \left(h-\frac{1}{6}\right)^2 + \frac{11}{36} \ge \frac{11}{36}.$$
- Checked on all smallest graphs ($n=3\dots 7$); e.g., $P_3$ gives $\mathrm{Var}=2/9$, $D^2\mathrm{Var}/t=2$; $C_6$ gives $6/5=1.2$.

---

## 4. The sharp constant (Section 4) — **GAP (you can fix it: give the fix)**

**Every step of Theorem 3's proof itself is valid:**
- For $D \le 10^7$, $2 - K/D = 2 - 2\cdot 10^7/D \le 0 \le \mathrm{Var}(X)$.
- For $D \ge 10^7$, assuming $\varphi(T) < 2/D^2$:
  - **Step 1 (comparable sizes):** If an edge $yz$ meeting $T$ has $a_y \le a_z/3$, then $\delta(yz) = (1-a_y/a_z)^2/a_y^2 \ge (4/9)/(D/3)^2 = 4/D^2$, so $T$ gets $\ge \delta(yz)/2 \ge 2/D^2$, contradiction. Hence $a_z/3 < a_y < 3a_z$ for all edges meeting $T$, so $a/3 < a_u, a_v < 3a$ and $a_x < 9a$ for all $x \in N[w]\cup N[u]\cup N[v]$. With $B = \min(D, 9a)$, all these sizes are $\le B$ and $a \ge B/9$.
  - **Step 2 ($a$ is large):** If $a_u=a_v=a$, $\omega(T) \ge 1/a^3 \ge 1/(a^2(a+1)^2)$. Otherwise some edge inside $T$ joins $w$ (size $a$) to an integer size $b \neq a$. *(Minor terseness: worth stating in one line that $(1/a - 1/b)^2 \ge 1/(a^2(a+1)^2)$ for all integers $b\neq a$, since $(b-a)/b \ge 1/(a+1)$ for $b>a$ and $(a-b)/b \ge 1/(a-1) > 1/(a+1)$ for $b<a$.)* Then $a(a+1) > D/\sqrt{2} \ge 7.071\cdot 10^6$, which forces $a \ge 2659 > 2604$.
  - **Step 3 (near-twins or nearly disjoint):** For $wu$, $M = N(w)\cap N(u)$, $P = N(w)\setminus N[u]$, $P' = N(u)\setminus N[w]$ are pairwise disjoint and disjoint from $\{u,w\}$, with $v\in P$, $a = m+|P|+2$, $a_u = m+|P'|+2$, $|(P\cup P')\setminus\{v\}| = q-1$. Each $(x,y) \in ((P\cup P')\setminus\{v\})\times M$ produces an induced $P_3$ ($\{x,y,z\}$ if $x\sim y$, $\{x,z',y\}$ if $x\not\sim y$) whose intersection with the three disjoint sets $(P\cup P')\setminus\{v\}$, $M$, $\{u,w\}$ uniquely recovers $(x,y)$ and satisfies $|S_{x,y}\cap T|=1$. Another triple $T'\neq T$ satisfies $|S_{x,y}\cap T'|\ge 2$ iff $\{x,y\}\subset T'$; each $x$ shares a triple with at most 2 vertices $y$ and each $y$ with at most 2 vertices $x$, excluding $\le 2\min(m,q-1)$ pairs and leaving $\min(m,q-1)(\max(m,q-1)-2)$ sets. Each vertex lies in $N[w]\cup N[u]$, so has size $\le B$ and $\omega/3 \ge 1/(3B^3)$. Since $m+(q-1) \ge a-3$, $\max(m,q-1) \ge (a-3)/2$. If $\min(m,q-1) \ge 216$, then $\varphi(T) \ge 216((a-3)/2 - 2)/(3B^3) = 36(a-7)/B^3 \ge 18a/B^3 \ge 2/B^2 \ge 2/D^2$ (as $a\ge 14$, $9a\ge B$, $B\le D$), contradiction. Thus $m\le 215$ or $q\le 216$, and symmetrically for $wv$.
  - **Step 4, Case I ($m\le 215$):** With $b=a_u$, $r=a/D$, $s=b/D$, $k=217$: $|P|\ge a-k$, $|P'|\ge b-k$, both $>0$ since $b > a/3 > 868 > 217$. The $P_3$'s $\{x,w,u\}$ ($x\in P$) and $\{w,u,x\}$ ($x\in P'$) are distinct ($S\setminus\{w,u\}=\{x\}$) and contain $\{w,u\}\subset T$. Bound: $D^2\varphi(T) \ge 2(a-k)/(b(1+s)) + 2(b-k)/(a(1+r)) \ge 4/\sqrt{(1+r)(1+s)} - 2k(1/a+1/b) \ge 4/\sqrt{(1+r)(1+s)} - 8k/a$ (AM–GM, $1+r,1+s>1$, $b>a/3$). If $r,s\le 1/2$, this is $\ge 8/3 - 2/3 = 2$ since $a\ge 2604 = 12k$. Otherwise $a > D/6$ (as $b<3a$), $r,s\le 1$, so this is $\ge 2 - 48k/D = 2 - 10416/D$.
  - **Step 4, Case II ($q\le 216$ both edges):** $|a_u - a| \le q_{wu} \le 216$ and $|a_v - a| \le 216$. In $N(w)\setminus\{u,v\}$ (size $a-3$), at most $215$ vertices lie in $P_{wu}\setminus\{v\}$ (since $v\in P_{wu}$) and at most $215$ in $P_{wv}\setminus\{v\}$. Adding $w$ gives $c_{uv} \ge 1+(a-3)-430 = a-432 > 0$. The $c_{uv}$ $P_3$'s on ends $u,v$ all contain $\{u,v\}\subset T$ and contribute $2c_{uv}/(a_u a_v(a_u+a_v-c_{uv}))$ with $a_u,a_v \le \min(D, a+216)$ and $a_u+a_v-c_{uv} \le a+864$. If $a\ge D/2$: $D^2\varphi(T) \ge 2(a-432)/(a+864) = 2 - 2592/(a+864) \ge 2 - 5184/D$. If $a < D/2$: $\varphi(T) \ge (2/a^2)\,g(a)$ with $g(a) = (1-432/a)/((1+216/a)^2(1+864/a))$, strictly increasing for $a>432$; exact check gives $g(2604) \approx 0.53402855 > 1/4$, so $\varphi(T) \ge 1/(2a^2) > 2/D^2$, contradiction. *(Minor terseness: worth stating monotonicity of $g(a)$ explicitly.)*
- **Uniformity in $t$ and exact-$t$ vs $\ge t$:** $K = 2\cdot 10^7$ is absolute (independent of $t$ and $D$). Since Theorem 4 attains the upper bound for *every* prescribed $t\ge 1$ and Theorem 3 holds for *every* graph with $t\ge 1$, the asymptotic formula $(2+O(1/\Delta))/\Delta^2$ holds both for exact $t$ (uniformly in $t$) and over all $t\ge t_0$ (for any $t_0\ge 1$).

**The fixable GAP:** In the sentence immediately after Theorem 4:
> "Hence the minimum of $\mathrm{Var}\,X / t$ over graphs of maximum degree $\Delta$ with $t \ge 1$ equals $(2+O(1/\Delta))/\Delta^2$, also when $t$ is prescribed."

No argument is given that the **minimum** (as opposed to the **infimum**) is attained when $t\ge 1$ is unprescribed.  
**Fix:** Change "minimum" to "infimum" for unprescribed $t\ge 1$. For *prescribed* $t\ge 1$ and fixed $\Delta$, the minimum *does* exist: by Section 6(b), removing clique components (keeping at most one $K_{\Delta+1}$ component to preserve maximum degree $\Delta$) leaves a graph of bounded size $\le 3t(1+\Delta^2)+(\Delta+1)$, so only finitely many graphs need be considered.

*(Also add the one-line justifications for $b<a$ in Step 2 and monotonicity of $g(a)$ in Step 4 Case IIb.)*

---

## 5. Attaining example (Section 5) — **PROVED**

For $H = K_D - yz$ with $D = \Delta + 1 \ge 3$:
- $\deg(y) = \deg(z) = D-2 = \Delta-1$, and all $D-2 \ge 1$ other vertices have degree $D-1 = \Delta$. Thus the maximum degree is exactly $\Delta = D-1$ *(note: the referee prompt wrote "maximum degree exactly $D$", whereas the proof and claim correctly give $\Delta = D-1$)*.
- Every induced $P_3$ contains the unique non-edge $\{y,z\}$, and at least one exists ($D\ge 3$), so $t(H)=1$.
- Under a uniform ordering with first two vertices $v_1, v_2$: if $\{v_1,v_2\}=\{y,z\}$, then $v_1,v_2$ are local minima and every other vertex is adjacent to $v_1$, so $X=2$. Otherwise, $v_1$ is a local minimum and every other vertex except possibly $v_2$ is adjacent to $v_1$ (and if $v_1\in\{y,z\}$ then its non-neighbour is distinct from $v_2$, hence adjacent to $v_2$ which precedes it), so $X=1$.
- Thus $X - 1 \sim \mathrm{Bernoulli}(p)$ with $p = 1/\binom{D}{2} = 2/(D(D-1))$, and $\mathrm{Var}(X) = p(1-p)$.
- Cross-checked with the Section 1 formula: $2(D-2)/(D^2(D-1)^2) + 2(D-2)/(D(D-1)^2) = 2(D-2)(D+1)/(D^2(D-1)^2) = p(1-p)$.
- Taking $t$ disjoint copies preserves maximum degree $\Delta$, gives packing number $t$ (every $P_3$ is connected), and adds variances by independence of the induced orders on the copies.

**Additional observation (relevant to `claim.md`):** $K_D - e$ attains the sharp *asymptotic* constant $2/\Delta^2 \cdot (1+O(1/\Delta))$, **not** the exact finite-$\Delta$ minimum: at $\Delta=2$, $C_6$ beats $P_3$ ($1.2 < 2$); and for all $D\ge 6$ and $m\in [2, \lfloor D/3\rfloor]$, $K_D - mK_2$ has $\Delta = D-1$, $t = m$, and
$$\frac{D^2\mathrm{Var}(X)}{t} = \frac{2D}{D-1}\left(1 - \frac{2m}{D(D-1)}\right),$$
strictly smaller than $K_D - e$ ($m=1$). In particular, $K_D - 2K_2$ strictly beats $2(K_D - e)$ for every $D\ge 6$ and $t=2$ (e.g., at $D=6$: $2.08$ vs $2.24$; at $D=50$: $2.037484$ vs $2.039150$).

---

## 6. The 6-cycle value and Section 6 — **PROVED**

- **The 6-cycle $C_6$:** $\Delta=2$, $D=3$, $t=2$. All vertices have $a_v=3$, so edge terms vanish. There are 6 non-adjacent pairs at distance 2 (each with $c=1$, contributing $2/(3\cdot 3\cdot 5) = 2/45$) and 3 antipodal pairs ($c=0$). Thus $\mathrm{Var}(X) = 12/45 = 4/15 = 1.2 \cdot 2/9 = 1.2\,t/(\Delta+1)^2$. Confirmed by brute-force enumeration of all $6!=720$ permutations.
- **6(a) Vertex deletion:** A graph is a disjoint union of cliques iff it is $P_3$-free (shortest path between distance-$\ge 2$ vertices starts with an induced $P_3$). Any hitting set meets all $t$ disjoint $P_3$'s ($s\ge t$), and deleting all $3t$ vertices of a maximum packing leaves no $P_3$ ($s\le 3t$). Thus $\mathrm{Var}(X) \ge (11/36)(s/3)/D^2 = (11/108)s/D^2$ (also holds trivially when $s=t=0$).
- **6(b) Normal limits for bounded degree:** Fix $\Delta$, with $\Delta(G_i)\le \Delta$ and $\mathrm{Var}(X_i)>0$ (so $t_i\ge 1$ and $\Delta\ge 2$). Dropping clique components shifts $X_i$ by a constant, leaving $\mathrm{Var}(X_i)$, $t(G_i)$, and the standardized law unchanged. Let $U$ be a maximum packing in the remaining $n'$-vertex graph $G'_i$ ($|U|=3t$). Each clique component $C$ of $G'_i - U$ must have a vertex adjacent to $U$ (otherwise $C$ would be a clique component of $G'_i$), giving at most $3t\Delta$ such cliques, and that attachment vertex has at most $\Delta-1$ neighbours in $C$, so $|C|\le \Delta$. Hence $n' \le 3t(1+\Delta^2)$.
  - *If:* By Corollary 2 of de Panafieu et al. (`arXiv:2611.17989`, pp. 8–9, proof p. 22), the Kolmogorov distance between $(T-\mathbb{E}T)/\sqrt{\mathrm{Var}(T)}$ (where $T = n-X$, so the distance for $(X-\mathbb{E}X)/\sqrt{\mathrm{Var}(X)}$ is identical by symmetry of $N(0,1)$) and $N(0,1)$ is at most $C\Delta^4 n'/\mathrm{Var}(X)^{3/2}$ for an absolute constant $C$. Applying Theorem 2 gives $O_\Delta(t^{-1/2}) \to 0$ as $t\to\infty$. *(Citation note: see Part 8 — Rinott 1994 should be cited alongside Baldi–Rinott 1989.)*
  - *Only if:* If $t$ stays bounded along a subsequence, so does $n'$. Then $X_i$ is a deterministic shift of $X'_i \in \{0,\dots,n'\}$, so its support has uniformly bounded cardinality $\le M$. No sequence of random variables taking at most $M$ values can converge in distribution to $N(0,1)$.

---

## 7. Independent exhaustive and random checks — **PROVED**

All checks were written from scratch in exact rational arithmetic (`fractions.Fraction`) without reusing `verify.py` or `networkx`. Scripts are saved in `out/`.

- **`out/independent_check.py`** (11.69s, 1 thread):
  - **Exact brute force ($n\le 6$):** All **208** non-isomorphic graphs on $1\le n\le 6$ (counts: 1, 2, 4, 11, 34, 156); enumerating all $n!$ permutations matched the Section 1 identity exactly for all 208 graphs.
  - **Exhaustive exact check ($n\le 7$):** All **1,252** non-isomorphic graphs on $1\le n\le 7$ (adding 1,044 graphs at $n=7$). All 44 graphs with $t=0$ have $\mathrm{Var}(X)=0$. All 1,208 graphs with $t\ge 1$ satisfy the Section 2 allocation inequality ($\sum_T \varphi(T) \le \mathrm{Var}(X)$), the local bound $\varphi(T) \ge 11/(36D^2)$ on every triple, and $\mathrm{Var}(X) \ge (11/36)t/D^2$. Global minimum of $D^2\mathrm{Var}(X)/t$ is $6/5 = 1.2$, attained at $n=6$ ($C_6$) and $n=7$ ($C_6\sqcup K_1$).
  - **Random & structured larger graphs:** **270** graphs on $n=8\dots 24$ (150 Erdős–Rényi, 60 near-regular random pairings, 60 cycles/paths/complete bipartite/$K_n$ minus matching/perturbed cliques). All passed the Section 2 distribution check and the $11/36$ bound (exact $t$ for $n\le 14$, maximal-packing lower bound for $n>14$). Minimum ratio seen: $1.2$ ($C_{24}$).
  - **Specific families:** Verified $C_4, C_5, C_6, C_7, C_8, C_9, C_{10}, C_{12}, C_{15}$, $P_3\dots P_9$, $K_D - e$ ($D=3,4,5,6,7,10,20$), $C_6[K_m]$ ($m=1,2,3,4,5,10,50$), disjoint unions of cliques with isolated vertices, and all exact arithmetic checks in Sections 3 and 4 (including $a_{\min}=2659 > 2604$, $12\cdot 217 = 2604$, $48\cdot 217 = 10416$, $g(2604) = 0.53402855 > 1/4$).
- **`out/extra_checks.py`**:
  - Verified $K_D - mK_2$ vs $m(K_D - e)$ for $D\in\{6,7,8,9,10,12,20,50\}$ (exact `max_p3_packing` checked for $D\le 12$, confirming $t=m$ and strictly smaller $D^2\mathrm{Var}(X)/t$ than $K_D - e$).
  - Verified Step 3 mixed-set distinctness & $|S\cap T|=1$ and Step 4 Case I distinctness on **483** random triples.
  - Verified Step 3 bad-pair exclusion bound $\le 2\min(m,q-1)$ on **500** random partitions (max ratio attained: $1.000$).
- **`out/fetch_refs.py`** and **`out/check_arxiv_pdf.py`**: Fetched and read `arXiv:2611.17989` (PDF, 38 pages).

---

## 8. Prior work up to 22 December 2026 — **GAP (you can fix it: give the fix)**

1. **de Panafieu, Mathieu, Potop-Butucaru, and Tixeuil (`arXiv:2611.17989v1`, 13 Nov 2026, 38 pp.)** — read directly from PDF:
   - **Theorem 2 (p. 7, proof p. 21) and Lemma 2 (p. 10, proof p. 24):** Give the exact non-adjacent pair probability $J(a,b,c)$ and covariance $b/((a+b+1)(b+c+1)(a+b+c+2))$, matching the non-adjacent term in Section 1 (with $a_u=a+b+1$, $a_v=b+c+1$, $c_{uv}=b$). They do *not* rewrite the diagonal plus edge terms as $\sum_{uv\in E}(1/a_u - 1/a_v)^2$.
   - **Theorem 4 (p. 9, proof p. 23):** Proves $\mathrm{Var}(T)=0$ iff $G$ is a disjoint union of cliques (using a single induced $P_3$ to show non-constancy; no quantitative lower bound).
   - **Theorems 5 & 6 (p. 10):** Variance *upper* bound $\mathrm{Var}(T) \le n(n+2)/12$, uniquely maximized by $St_n$.
   - **Corollary 2 (pp. 8–9, proof p. 22):** States the exact Kolmogorov distance bound $C\Delta^4 n / \mathrm{Var}(T)^{3/2}$ used in Section 6(b), citing **`[BR89, Rin94]`**. The proof on p. 22 bounds $d_K \le O(nD^2/\sigma^3 + \sqrt{n}D^{3/2}/\sigma^2 + D/\sigma)$ with $D=\Delta^2+1$, and uses Efron–Stein ($\sigma^2 \le n(\Delta+1)^2/2 \le nD$) to dominate the lower-order terms. (Note: the line "Since $\sigma^2 \le n(\Delta+1)^2/2$ ... and $(\Delta+1)^2 \le 2D$ ... and $D^2 \le 4\Delta^4$" holds for all $\Delta\ge 1$, and $\mathrm{Var}>0$ implies $\Delta\ge 2$.)
   - No quantitative positive-variance lower bound in terms of $t(G)$ or $\Delta$ appears in `2611.17989`.
2. **Baldi & Rinott (1989)** (*Ann. Probab.* 17(4), 1646–1650) vs **Rinott (1994)** (*J. Comput. Appl. Math.* 55(2), 135–143): Standard summaries confirm Baldi–Rinott (1989) gives $n^{-1/4}$-type ($\sqrt{nD^2/\sigma^3}$) dependency-graph bounds, while **Rinott (1994)** refines this to the linear $O(nD^2/\sigma^3 + \sqrt{n}D^{3/2}/\sigma^2 + D/\sigma)$ rate for bounded summands used in Corollary 2 of `2611.17989`.
3. **Baldi, Rinott & Stein (1989)** (*Karlin Festschrift*, Academic Press, pp. 59–81; Stanford Tech. Report 306, Nov 1988): Only the abstract/summary was freely accessible. It proves that for regular graphs the number of local maxima of i.i.d. continuous vertex labels is asymptotically normal iff its variance is large, and gives counterexamples for non-regular graphs. (We cannot verify whether any minor remark about variance lower bounds appears inside the unretrieved full text.)
4. **Other areas searched:** Goldstein (2005, *J. Appl. Probab.* 42(3), 661–683), Caro–Wei variance/refinements, random-order/greedy independent sets, Luby's algorithm, and Efron–Stein/Hoeffding variance bounds. None found gives a quantitative lower bound on $\mathrm{Var}(X)$ in terms of $t(G)$ and $\Delta$, nor the sharp constant $2/\Delta^2$ or $11/36$.

**Fix:** In Section 6(b), cite **Rinott (1994)** alongside **Baldi–Rinott (1989)** (since Corollary 2 of `2611.17989` relies on `[BR89, Rin94]` for the linear-in-$nD^2/\sigma^3$ bound). Optionally note Theorem 2, Lemma 2, Theorem 4, and Corollary 2 explicitly.

---

## 9. Sentence-by-sentence review of `claim.md` — **GAP (you can fix it: give the fix)**

1. *"Order the vertices of a finite simple graph uniformly at random."* — Accurate.
2. *"Let X count the vertices that precede all their neighbours, Δ be the maximum degree, and t the maximum number of vertex-disjoint induced three-vertex paths."* — Accurate.
3. *"**Claim.** The smallest possible value of Var(X)/t over graphs with maximum degree Δ and t ≥ 1 is 2/Δ² up to a factor 1+O(1/Δ), for every prescribed t."* — Accurate (uniformly in $t\ge 1$). For *unprescribed* $t\ge 1$, write "infimum" rather than "smallest possible value" unless attainment is proved (for prescribed $t$, the minimum exists).
4. *"Copies of a complete graph minus one edge attain it."* — **Imprecise (fix):** They attain the asymptotic value $(2/\Delta^2)(1+O(1/\Delta))$, **not** the exact finite-$\Delta$ minimum (see $C_6$ at $\Delta=2$ and $K_D - 2K_2$ for all $D\ge 6$, $t=2$). Reword to: *"Copies of a complete graph minus one edge achieve this asymptotic bound."*
5. *"Moreover, every graph satisfies Var(X) ≥ (11/36)·t/(Δ+1)²."* — Accurate (holds trivially at $t=0$ since $\mathrm{Var}(X)\ge 0$, and proved for $t\ge 1$).
6. *"**Scope.** The bound with 11/36 holds for all graphs."* — Accurate.
7. *"The constant 2 is only a large-Δ statement: the proof's error term becomes useful only at very large Δ (it assumes Δ+1 ≥ 10⁷)."* — Accurate (Theorem 3 states $K=2\cdot 10^7$ unconditionally, and $2-10416/D$ for $D=\Delta+1\ge 10^7$).
8. *"For small Δ the constant 2 is false; the 6-cycle has Var(X) = 1.2·t/(Δ+1)²."* — Accurate (exact value $4/15 = 1.2\cdot 2/9$).
9. *"The best constant for all Δ is unknown."* — Consistent with everything found; accurate.
10. *"**Evidence.** Complete written proof."* — Accurate subject to the minor precision fixes noted in Parts 4 and 8.
11. *"The variance formula used was checked by enumerating all orderings for every graph with up to 6 vertices, and the 11/36 bound exactly on all 1,252 graphs with up to 7 vertices and 244 larger random ones."* — Matches `verify.py` (which uses `nx.graph_atlas_g()[1:]` for $1\le n\le 7$, brute force for $n\le 6$, and filters 250 random graphs for $t\ge 1$). Note: we did not re-run `verify.py` directly, so we do not independently confirm the exact count `244`; our independent script verified all 1,252 graphs on $1\le n\le 7$, brute force on all 208 graphs on $1\le n\le 6$, and 270 random/special graphs on $8\le n\le 24$.
12. *"**Closest prior work.** de Panafieu, Mathieu, Potop-Butucaru and Tixeuil (arXiv 2611.17989, 2026) give the pair probabilities, prove that the variance is zero exactly for disjoint unions of cliques, and give upper bounds."* — Accurate (Theorem 2/Lemma 2, Theorem 4, Theorems 5–6). Also note it provides Corollary 2 used in Section 6(b).
13. *"Baldi, Rinott and Stein (1989) treat regular graphs."* — Accurate but brief; they prove asymptotic normality $\iff$ large variance on regular graphs and give non-regular counterexamples (from the accessible abstract/summary).
14. *"We found no lower bound for positive variance in either (for the latter, only the conference summary was accessible)."* — Accurate for `2611.17989` (verified directly on the 38-page PDF) and consistent with the accessible summary of BRS89.
15. *"The difference is the quantitative lower bound with its sharp leading constant."* — Accurate. (Suggest also noting Rinott 1994 for the dependency-graph normal approximation cited in Section 6(b).)

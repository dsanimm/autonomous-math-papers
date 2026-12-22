# Proof

## 0. Setting and conventions

`A` is Hermitian, `b != 0`. `K_m = span{b, Ab, ..., A^{m-1}b}`, `V_m` an orthonormal basis, `T_m = V_m^* A V_m`. The Lanczos approximation to `f(A)b` is `f_m = V_m f(T_m) V_m^* b`. Exact arithmetic throughout.

Let `Λ` be the set of eigenvalues `λ` of `A` for which the spectral component `P_λ b` is nonzero, and `μ(λ) = ||P_λ b||^2 > 0` for `λ` in `Λ`. If `m >= |Λ|` then `f_m = f(A)b` and all statements are trivial. Assume `1 <= m < |Λ|`. For a function `h`, `||h(A)b||^2 = Σ_Λ μ h^2`, and with a positive weight `ρ`, `||h(A)b||_ρ^2 := (h(A)b)^* ρ(A) h(A)b = Σ_Λ μ ρ h^2`.

`q >= 1` is an integer, `t_1..t_q` are real, `A + t_i I` is positive definite for each `i`, `τ = min t_i`, and

    f(z) = 1 / ((z+t_1)(z+t_2)...(z+t_q)).

`κ_τ` is the condition number of `A + τI`.

**Theorem 1.** For every `b` and `m >= 1`:

(a) `||f(A)b - f_m||_{A+τI} <= sqrt(q) min_{x in K_m} ||f(A)b - x||_{A+τI}`,

(b) `||f(A)b - f_m||_2 <= sqrt(q κ_τ) min_{x in K_m} ||f(A)b - x||_2`.

**Theorem 2.** If `A` is positive definite and `f` is a product of `q` functions of the form `∫_{[0,∞)} dσ(t)/(z+t)` with nonnegative measures `σ` satisfying `∫ dσ(t)/(1+t) < ∞` (or an integral `∫_{[0,∞)} dσ(t)/(z+t)^q` finite for `z>0`), then `||f(A)b - f_m||_2 <= sqrt(q κ(A)) min_{x in K_m} ||f(A)b - x||_2`. In particular this holds for `f(z) = z^{-α}`, `α > 0`, with `q = ⌈α⌉`, because `z^{-α} = (z^{-α/q})^q` and `z^{-s}` is of the required form for `0 < s <= 1`.

**Theorem 3 (the order cannot be improved, for any m).** Let `f(z) = z^{-q}`. For fixed `q >= 1`, `m >= 1`, let `R_A(κ)` and `R_2(κ)` be the suprema of the two error ratios (A-norm, 2-norm) over positive definite `A` of size `m+1` with condition number `κ` and all `b` for which the best error is nonzero. Then

    liminf_{κ→∞} R_A(κ)^2    >= max_{0<y<1} [ (1-y^q)^2/(1-y) + y^{2q-1} ]  >= (q+1)/4,
    liminf_{κ→∞} R_2(κ)^2/κ  >= max_{0<y<1}   y (1-y^q)^2/(1-y)              >= q/4.

So `sqrt(q)` and `sqrt(qκ)` have the right order in `q` and `κ`, with constants off by at most a factor 2 as `κ→∞`.

## 1. Reduction to m+1 eigenvalues

Let `ω` be the monic polynomial of degree `m` with `Σ_Λ μ ω r = 0` for every polynomial `r` of degree `<= m-1`. Its zeros `θ_1 < ... < θ_m` are the eigenvalues of `T_m`; they are simple and lie strictly between `min Λ` and `max Λ`. It is standard that `f_m = p(A)b`, with `p` the polynomial of degree `<= m-1` interpolating `f` at the `θ_j`. Put `e = f - p`. This `e` depends on `ω` only.

Let `M_ω` be the set of all `ν: Λ -> [0,∞)` with `Σ_Λ ν ω r = 0` for all `deg r <= m-1`. Then `μ` is in `M_ω`. For `ν` in `M_ω` let

    N(ν) = Σ ν ρ e^2,      D(ν) = min_{deg r <= m-1} Σ ν ρ (e - r)^2.

The squared error ratio of the theorem is `N(μ)/D(μ)`, because `f(A)b - x = (e - r)(A)b` runs over all admissible errors. `N` is linear and `D`, a minimum of linear functions, satisfies `D(ν+ν') >= D(ν)+D(ν')`.

`M_ω` is a polyhedral cone inside the nonnegative orthant, so `μ` is a finite sum of elements `ν` spanning extreme rays. Hence *if `N(ν) <= C D(ν)` for every extreme `ν`, then `N(μ) = ΣN(ν) <= CΣD(ν) <= C D(μ)`.*

Extreme `ν`. Let `S` be the support. Extremality means that the `m` equations restricted to `S` have a one-dimensional solution space, so `|S| <= m+1`. Let `S'` be the points of `S` that are not zeros of `ω`. If `S'` is empty then `e = 0` on `S`, `N(ν) = 0` and there is nothing to prove. If `1 <= |S'| <= m`, pick `r` of degree `<= m-1` equal to `ω` on `S'`: then `Σ ν ω^2 = 0`, a contradiction. So `S = S'` has exactly `m+1` points `x_0 < x_1 < ... < x_m`, none a zero of `ω`, and `ν_i := ν(x_i) > 0`.

## 2. The exact ratio for m+1 points

Let `X = {x_0..x_m}` and `δ_i = Π_{k≠i}(x_i - x_k)`. For a function `h`, `h[X] = Σ h(x_i)/δ_i` is its divided difference. It is 0 for polynomials of degree `<= m-1` and 1 for monic polynomials of degree `m`; up to scaling, `(1/δ_i)` is the only vector orthogonal to all polynomials of degree `<= m-1` on `X`.

Therefore `ν_i ω(x_i) = c/δ_i` with a constant `c ≠ 0`. Put `g_i := ω(x_i)/δ_i = c/(ν_i δ_i^2)`. Then `Σ g_i = ω[X] = 1`, so `c > 0` and all `g_i > 0`. Consequently `ω(x_i)` has the sign of `δ_i`, which alternates with `i`, so `ω` has exactly one zero in each gap:

    x_{i-1} < θ_i < x_i,   i = 1..m.                                                     (1)

Write `Φ(n_0,...,n_m) := |f[n_0,...,n_m]|`. All divided differences of `f` with `m+1` nodes to the right of the poles have the strict sign `(-1)^m` (see (4)). The interpolation error is `e(z) = ω(z) f[θ_1,...,θ_m,z]`, so `|e(x_i)| = |ω(x_i)| ψ_i` with `ψ_i := Φ(x_i,θ_1,...,θ_m) > 0`, and `e(x_i)/δ_i = (-1)^m g_i ψ_i`. Since `p[X] = 0`,

    Σ g_i ψ_i = |e[X]| = |f[X]| = Φ(X).                                                 (2)

The orthogonal complement of the polynomials of degree `<= m-1` in the inner product with weights `ν_iρ_i` (`ρ_i=ρ(x_i)`) is spanned by `(1/(ν_iρ_iδ_i))_i`. Hence `D(ν) = (Σ e(x_i)/δ_i)^2 / Σ 1/(ν_iρ_iδ_i^2)`. Substituting `ν_i = c/(g_iδ_i^2)`,

    N(ν)/D(ν) = [Σ g_i ρ_i ψ_i^2] [Σ g_i/ρ_i] / Φ(X)^2.                                  (3)

(For `q=1` and general `ρ` this is the identity of Chen and Persson, arXiv:2608.07160, eq. (15).)

## 3. Three facts about Φ

Shift: replacing `A` by `A+τI` and `t_i` by `t_i-τ` changes neither `K_m`, `f_m`, `f(A)b` nor the norms. So assume `τ = 0`, `t_q = 0`, `t_i >= 0`, and `A` positive definite; all nodes are positive.

For `r_k(z) = 1/(z+t_k)`, `r_k[n_a..n_b] = (-1)^{b-a} Π_{l=a}^b 1/(n_l+t_k)`. The Leibniz rule for a product of `q` functions gives

    Φ(n_0..n_m) = Σ_{0=i_0<=i_1<=...<=i_q=m}  Π_{k=1}^q Π_{l=i_{k-1}}^{i_k} 1/(n_l+t_k),   (4)

also for repeated nodes, by continuity. So `Φ > 0`, `Φ` is symmetric (divided differences are), and nonincreasing in every node.

**(F1)** `Φ(n_0,n_0,n_1,...,n_{m-1}) <= (q/n_0) Φ(n_0,n_1,...,n_{m-1})`.
Proof. `d/dx f[x,R] = f[x,x,R]`, so the left side is `-∂/∂n_0` of `Φ(n_0,...,n_{m-1})`. In each term of (4) the node `n_0` occurs in at most `q` factors `1/(n_0+t_k)`, each with logarithmic derivative at least `-1/n_0`.

**(F2)** Let `G(n_0..n_m) := Φ(n_0..n_m) Π_l n_l`. Then `G` is symmetric, nonincreasing in every argument, and `G(n_0..n_m) >= G(n_0..n_{m-1})`.
Proof. Split off the factor `k=q`, for which `t_q=0`. Let `H(n_0..n_i)` be the absolute divided difference of `r_1...r_{q-1}` (for `q=1` the function 1, so `H=1` for one node and `0` for more). Then `Φ(n_0..n_m) = Σ_{i=0}^m H(n_0..n_i) Π_{l=i}^m 1/n_l`, so

    G(n_0..n_m) = Σ_{i=0}^m H(n_0..n_i) Π_{l<i} n_l.

The terms `i<m` add up to `G(n_0..n_{m-1})`, and the term `i=m` is nonnegative. Only the term `i=m` contains `n_m`, and `H` is nonincreasing in `n_m` by (4) for `q-1` factors. By symmetry `G` is nonincreasing in each argument.

**(F3)** `G(x_0,θ_1..θ_m) <= q G(X)`.
Proof. By (1), `θ_i > x_{i-1}`. With (F2), (F1), (F2):
`G(x_0,θ_1..θ_m) <= G(x_0,x_0,x_1..x_{m-1}) = x_0 Π_{l<m}x_l Φ(x_0,x_0,x_1..x_{m-1}) <= q G(x_0..x_{m-1}) <= q G(X)`.

## 4. Proof of Theorem 1

Take `ρ(z)=z`. First, `x_iψ_i = G(x_i,θ_1..θ_m)/Πθ_j`, so by (F2) `x_iψ_i <= x_0ψ_0`, and with (2) `Σ g_i x_i ψ_i^2 <= x_0ψ_0 Φ(X)`. Second, `Σ g_i/x_i = (ω/z)[X]`. Now `ω(z)/z` is a polynomial of degree `m-1` plus `ω(0)/z`, `ω(0) = (-1)^mΠθ_j`, and `(1/z)[X] = (-1)^m/Πx_i`; so `Σ g_i/x_i = Πθ_j/Πx_i`. Inserting in (3),

    N/D <= x_0ψ_0 · (Πθ_j/Πx_i) / Φ(X) = G(x_0,θ_1..θ_m)/G(X) <= q     by (F3).

With Section 1 this is (a). For (b), let `λ_min, λ_max` be the extreme eigenvalues of (the shifted) `A` and `y` the 2-norm best approximation. By (a), `||f(A)b-f_m||_2 <= λ_min^{-1/2}||f(A)b-f_m||_A <= λ_min^{-1/2} sqrt(q)||f(A)b-y||_A <= sqrt(qκ)||f(A)b-y||_2`. ∎

## 5. Proof of Theorem 2

Sections 1 and 2 use only that the divided differences of `f` with `m+1` nodes on `(0,∞)` have strict sign `(-1)^m`. This holds for mixtures of the functions `f_t(z) = Π 1/(z+t_k)`, `t in [0,∞)^q`, because `f[N] = ∫ f_t[N] dσ`. (If all measures vanish there is nothing to prove.) Take `ρ=1` in (3). `Σg_i=1`, and `ψ_i <= ψ_0` because `Φ` is nonincreasing in each node, so with (2) `N/D <= Φ(x_0,θ_1..θ_m)/Φ(X)`.

For one `f_t` with `τ=min t_k`, apply (F1) and (F2) with nodes shifted by `τ`:

    Φ_t(x_0,θ_1..θ_m) <= Φ_t(x_0,x_0,x_1..x_{m-1}) <= q/(x_0+τ) · Φ_t(x_0..x_{m-1}),
    Φ_t(X) >= Φ_t(x_0..x_{m-1})/(x_m+τ).

So `Φ_t(x_0,θ_1..θ_m) <= q (x_m+τ)/(x_0+τ) Φ_t(X) <= q κ(A) Φ_t(X)`, as `τ>=0`. Both sides are linear in the mixture, so the inequality integrates. (Integrability: for nodes at least a>0 every term of (4) is at most a^{-m}Π_k 1/(a+t_k), which has a finite integral because 1/(a+t) ≤ max(1,1/a)/(1+t). This also covers repeated nodes by dominated convergence. A constant term in a Stieltjes function only adds products of fewer factors, whose bound has a smaller q.) ∎

## 6. Proof of Theorem 3

By Section 2, any nodes `x_0<...<x_m` and any `g_i>0` with `Σg_i=1` are realised: define `ω` by `ω(x_i)=g_iδ_i` (it is monic of degree `m` since `ω[X]=1`), and `b` by `|b_i|^2 = 1/(g_iδ_i^2)`; then `Σ|b_i|^2ω(x_i)r(x_i) = r[X] = 0` for `deg r<=m-1`. So (3) holds for these data, with `θ_j` the zeros of `ω`.

Fix `y in (0,1)`, `θ=1/y`. Let `κ>θ`, `x_0=1`, `x_m=κ`, let `x_1..x_{m-1}` be distinct and tend to `κ`, `g_0=(θ-1)/(κ-1)`, `g_i=(1-g_0)/m` for `i>=1`. As `x_i→κ`, `ω(z)=Σ_i g_iΠ_{k≠i}(z-x_k)` tends to `(z-κ)^{m-1}[g_0(z-κ)+(1-g_0)(z-1)] = (z-κ)^{m-1}(z-θ)`. Expression (3) is continuous in these data, so its limit is a lower bound for the supremum at this `κ`.

For `f=z^{-q}` and a node set `N` of `m+1` nodes, `Φ(N) = h_{q-1}(1/n_0,...,1/n_m)/Πn_l`, with `h` the complete homogeneous symmetric polynomial. In the limit the Ritz values are `θ` and `m-1` copies of `κ`. Let first the nodes tend to `κ`, then `κ→∞`, and multiply all `ψ` and `Φ(X)` by `κ^{m-1}θ` (this leaves (3) unchanged):

* `ψ_0 → h_{q-1}(1,y) = (1-y^q)/(1-y) =: s`,
* `ψ_i = κ^{-1}(y^{q-1}+o(1))` for `i>=1`,
* `κ g_0 → θ-1 = (1-y)/y`, `Σ_{i>=1} g_i → 1`.

So `κΣg_iψ_i → s(1-y)/y + y^{q-1} = 1/y`.

A-norm: `κΣg_iρ_iψ_i^2 → s^2(1-y)/y + y^{2q-2}` and `κΣg_i/ρ_i → (1-y)/y + 1 = 1/y`. The ratio (3) tends to `y^2·(1/y)·[s^2(1-y)/y + y^{2q-2}] = (1-y^q)^2/(1-y) + y^{2q-1}`.

2-norm: `κΣg_iψ_i^2 → s^2(1-y)/y`, `Σg_i=1`. The ratio (3) divided by `κ` tends to `y^2 s^2(1-y)/y = y(1-y^q)^2/(1-y)`.

Simple lower values: take `y=2^{-1/q}`. As `2^s <= 1+s` on `[0,1]`, `y/(1-y) = 1/(2^{1/q}-1) >= q` and `1/(1-y) = 1 + y/(1-y) >= q+1`. So the second maximum is at least `q/4` and the first at least `(q+1)/4`. ∎

## 7. Why the numerator is constant

For `f(z)=z/(z+1)^2` no finite factor over `K_m` exists. Take `A=diag(1/2,2)`, `b` with two nonzero entries, `m=1`. Then `f(1/2)=f(2)=2/9`, so `f(A)b=(2/9)b` lies in `K_1` and the best error is 0, but `T_1=θ in (1/2,2)` gives `f_1=f(θ)b` with `f(θ)>2/9`. Results for general numerators, such as Amsel et al., Theorem 4, compare with the best element of a smaller space `K_{m-q+1}`.

#!/usr/bin/env python3
"""
Standalone original-model verification script for:
  "Listing All Nice Vertices in General and Planar Cubic Graphs:
   Warm-Start Blossom Repair, Selected Gram Inversion, and Shared Kasteleyn Counting"
  (Addressing Problem 1 of Chen, Lu & Zhang, Discrete Math. 348, 2025, 114553).

Pure Python standard library (zero third-party dependencies). Runs in < 5 seconds.
Usage:
  python -B verify.py
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
import math
import random
import sys
import time
from typing import Dict, List, Optional, Sequence, Set, Tuple

PRIME = (1 << 31) - 1  # 2147483647


# =============================================================================
# 1. Self-contained Edmonds Blossom Maximum Matching (single-root & full)
# =============================================================================

def find_augmenting_path_from_root(
    adj: Dict[int, List[int]], match: Dict[int, int], root: int
) -> Optional[List[int]]:
    """Return an augmenting path starting at free vertex `root`, or None."""
    if root in match:
        return None
    parent: Dict[int, int] = {}
    base: Dict[int, int] = {v: v for v in adj}
    used: Set[int] = {root}
    blossom: Set[int] = set()
    q: deque[int] = deque([root])

    def lca(a: int, b: int) -> int:
        seen: Set[int] = set()
        while True:
            a = base[a]
            seen.add(a)
            if a not in match:
                break
            a = parent[match[a]]
        while True:
            b = base[b]
            if b in seen:
                return b
            b = parent[match[b]]

    def mark_path(v: int, b: int, children: int) -> None:
        while base[v] != b:
            blossom.add(base[v])
            blossom.add(base[match[v]])
            parent[v] = children
            children = match[v]
            v = parent[match[v]]

    while q:
        v = q.popleft()
        for to in adj[v]:
            if base[v] == base[to] or match.get(v) == to:
                continue
            if to == root or (to in match and match[to] in parent):
                curbase = lca(v, to)
                blossom.clear()
                mark_path(v, curbase, to)
                mark_path(to, curbase, v)
                for u in list(adj.keys()):
                    if base[u] in blossom:
                        base[u] = curbase
                        if u not in used:
                            used.add(u)
                            q.append(u)
            elif to not in parent:
                parent[to] = v
                if to not in match:
                    # Reconstruct augmenting path from `to` back to `root`
                    path: List[int] = []
                    cur: Optional[int] = to
                    while cur is not None:
                        pv = parent[cur]
                        path.append(cur)
                        path.append(pv)
                        cur = match.get(pv)
                    path.reverse()
                    return path
                mto = match[to]
                used.add(mto)
                q.append(mto)
    return None


def flip_path(match: Dict[int, int], path: Sequence[int]) -> None:
    for i in range(0, len(path), 2):
        u, v = path[i], path[i + 1]
        match[u] = v
        match[v] = u


def maximum_matching(adj: Dict[int, List[int]]) -> Dict[int, int]:
    """Compute a maximum cardinality matching from scratch via Edmonds blossom."""
    match: Dict[int, int] = {}
    # Greedy seed
    for u in sorted(adj):
        if u not in match:
            for v in adj[u]:
                if v not in match:
                    match[u] = v
                    match[v] = u
                    break
    for v in sorted(adj):
        if v not in match:
            p = find_augmenting_path_from_root(adj, match, v)
            if p is not None:
                flip_path(match, p)
    return match


def induced_subgraph(adj: Dict[int, List[int]], drop: Set[int]) -> Dict[int, List[int]]:
    return {u: [w for w in nbrs if w not in drop] for u, nbrs in adj.items() if u not in drop}


def ground_truth_nice_vertices(adj: Dict[int, List[int]]) -> Set[int]:
    """Original-model oracle: fresh maximum matching on G - N[v] for each v."""
    nice: Set[int] = set()
    for v in adj:
        drop = {v} | set(adj[v])
        H = induced_subgraph(adj, drop)
        if not H:
            nice.add(v)
            continue
        m = maximum_matching(H)
        if len(m) == len(H):
            nice.add(v)
    return nice


# =============================================================================
# 2. Theorem 1: Warm-Start Blossom Repair & Exposure Accounting
# =============================================================================

def warm_start_nice_vertices(
    adj: Dict[int, List[int]], forced_match: Optional[Dict[int, int]] = None
) -> Tuple[Set[int], int, Dict[int, int]]:
    """
    Run Theorem 1 warm-start algorithm.
    Returns (nice_set, deficiency_d, searches_per_vertex).
    Also asserts exact exposure formula f = d + 4 - 2(i + t) and search caps.
    """
    n = len(adj)
    M = dict(forced_match) if forced_match is not None else maximum_matching(adj)
    d = n - len(M)
    assert d % 2 == 0
    if d >= 4:
        return set(), d, {v: 0 for v in adj}

    cap = 1 if d == 0 else 2
    nice: Set[int] = set()
    searches: Dict[int, int] = {}

    for v in sorted(adj):
        S = {v} | set(adj[v])
        assert len(S) == 4, "Warm-start theorem requires simple cubic graph"
        # Count internal edges i, boundary-crossing edges c, free vertices t
        i_cnt = 0
        c_cnt = 0
        t_cnt = 0
        for u in S:
            if u not in M:
                t_cnt += 1
            elif M[u] in S:
                i_cnt += 1
            else:
                c_cnt += 1
        assert i_cnt % 2 == 0
        i_edges = i_cnt // 2
        assert 2 * i_edges + c_cnt + t_cnt == 4
        assert i_edges + t_cnt >= 1, f"Violated i+t >= 1 at v={v}"

        H = induced_subgraph(adj, S)
        M0 = {u: w for u, w in M.items() if u not in S and w not in S}
        f = len(H) - len(M0)
        assert f == d - t_cnt + c_cnt == d + 4 - 2 * (i_edges + t_cnt)
        assert f <= d + 2

        used_searches = 0
        ok = True
        while len(M0) < len(H):
            free_v = next(u for u in sorted(H) if u not in M0)
            p = find_augmenting_path_from_root(H, M0, free_v)
            used_searches += 1
            if p is None:
                ok = False
                break
            flip_path(M0, p)

        assert used_searches <= cap, f"Search cap {cap} exceeded at v={v}: {used_searches}"
        if ok:
            assert len(M0) == len(H)
            nice.add(v)
        searches[v] = used_searches

    return nice, d, searches


# =============================================================================
# 3. Theorem 2: Symbolic G^3 Gram Matrix LDL^T + Takahashi Selected Inversion
# =============================================================================

def graph_power(adj: Dict[int, List[int]], k: int) -> Dict[int, Set[int]]:
    """Return adjacency sets of G^k (excluding self-loops)."""
    power: Dict[int, Set[int]] = {}
    for s in adj:
        dist = {s: 0}
        q = deque([s])
        while q:
            u = q.popleft()
            if dist[u] == k:
                continue
            for w in adj[u]:
                if w not in dist:
                    dist[w] = dist[u] + 1
                    q.append(w)
        power[s] = {u for u, d in dist.items() if 1 <= d <= k}
    return power


def mod_inv(a: int, p: int = PRIME) -> int:
    a %= p
    if a == 0:
        raise ZeroDivisionError("Zero pivot in modular field")
    return pow(a, p - 2, p)


def sparse_ldlt_takahashi_mod(
    n: int,
    A_entries: Dict[Tuple[int, int], int],
    sym_adj: Dict[int, Set[int]],
    order: Sequence[int],
    p: int = PRIME,
) -> Dict[Tuple[int, int], int]:
    """
    Symbolic clique-closure LDL^T factorization and Takahashi selected inversion
    for symmetric matrix A over F_p in the given elimination ordering.
    Returns symmetric dict Z[(u, v)] for all filled entries (including diagonal).
    """
    pos = {v: idx for idx, v in enumerate(order)}
    # Symbolic clique closure
    C: List[List[int]] = [[] for _ in range(n)]
    later: List[Set[int]] = [set() for _ in range(n)]
    for u, nbrs in sym_adj.items():
        pu = pos[u]
        for w in nbrs:
            pw = pos[w]
            if pw > pu:
                later[pu].add(pw)

    for i in range(n):
        ci = sorted(later[i])
        C[i] = ci
        for idx_a in range(len(ci)):
            a = ci[idx_a]
            for idx_b in range(idx_a + 1, len(ci)):
                later[a].add(ci[idx_b])

    # Numeric LDL^T in eliminated order
    L: List[Dict[int, int]] = [{} for _ in range(n)]
    D: List[int] = [0] * n
    # Working lower-triangular + diagonal entries indexed by (row >= col)
    work: Dict[Tuple[int, int], int] = {}
    for (u, v), val in A_entries.items():
        pu, pv = pos[u], pos[v]
        if pu >= pv:
            work[(pu, pv)] = val % p
        else:
            work[(pv, pu)] = val % p

    for i in range(n):
        d_ii = work.get((i, i), 0) % p
        if d_ii == 0:
            raise ZeroDivisionError(f"Zero pivot at step {i}")
        D[i] = d_ii
        inv_d = mod_inv(d_ii, p)
        ci = C[i]
        for j in ci:
            l_ji = (work.get((j, i), 0) * inv_d) % p
            L[i][j] = l_ji
        for idx_a, a in enumerate(ci):
            l_ai = L[i][a]
            if l_ai == 0:
                continue
            dl = (d_ii * l_ai) % p
            for idx_b in range(idx_a, len(ci)):
                b = ci[idx_b]
                l_bi = L[i][b]
                if l_bi == 0:
                    continue
                work[(b, a)] = (work.get((b, a), 0) - dl * l_bi) % p

    # Takahashi selected inversion (backward pass)
    Z_ord: Dict[Tuple[int, int], int] = {}
    for i in range(n - 1, -1, -1):
        ci = C[i]
        for j in ci:
            s = 0
            for k in ci:
                z_jk = Z_ord[(j, k)] if j >= k else Z_ord[(k, j)]
                s = (s + z_jk * L[i][k]) % p
            Z_ord[(j, i)] = (-s) % p
        s_diag = 0
        for k in ci:
            s_diag = (s_diag + Z_ord[(k, i)] * L[i][k]) % p
        Z_ord[(i, i)] = (mod_inv(D[i], p) - s_diag) % p

    # Map back to original vertex labels (symmetric)
    Z: Dict[Tuple[int, int], int] = {}
    for (a, b), val in Z_ord.items():
        ua, ub = order[a], order[b]
        Z[(ua, ub)] = val
        Z[(ub, ua)] = val
    return Z


def gram_g3_nice_vertices(
    adj: Dict[int, List[int]], seed: int = 2026, power: int = 3
) -> Tuple[Set[int], int]:
    """
    Theorem 2 randomized Gram-matrix solver on symbolic graph G^power over F_p.
    Returns (nice_set, missing_Z_entries_count).
    """
    rng = random.Random(seed)
    verts = sorted(adj)
    n = len(verts)

    # Skew-symmetric Tutte matrix T
    T: Dict[Tuple[int, int], int] = {}
    for u in verts:
        for v in adj[u]:
            if u < v:
                val = rng.randrange(1, PRIME)
                T[(u, v)] = val
                T[(v, u)] = (-val) % PRIME

    # Symmetric Gram matrix A = T^T T = -T^2
    A: Dict[Tuple[int, int], int] = {}
    for u in verts:
        for k in adj[u]:
            t_uk = T[(u, k)]
            for v in adj[k]:
                # (-T^2)_{uv} = - sum_k T_{uk} T_{kv} = sum_k T_{uk} T_{vk}
                A[(u, v)] = (A.get((u, v), 0) + t_uk * T[(v, k)]) % PRIME

    sym = graph_power(adj, power)
    Z = sparse_ldlt_takahashi_mod(n, A, sym, verts, PRIME)

    nice: Set[int] = set()
    missing = 0
    for v in verts:
        S = [v] + sorted(adj[v])
        B: Dict[Tuple[int, int], int] = {}
        for a_idx in range(4):
            a = S[a_idx]
            for b_idx in range(a_idx + 1, 4):
                b = S[b_idx]
                s = 0
                for k in adj[a]:
                    if (k, b) not in Z:
                        missing += 1
                    else:
                        s = (s - T[(a, k)] * Z[(k, b)]) % PRIME
                B[(a_idx, b_idx)] = s
        pf = (
            B[(0, 1)] * B[(2, 3)]
            - B[(0, 2)] * B[(1, 3)]
            + B[(0, 3)] * B[(1, 2)]
        ) % PRIME
        if pf != 0:
            nice.add(v)
    return nice, missing


# =============================================================================
# 4. Theorem 3: Deterministic Kasteleyn Orientation + Exact Q Selected Inversion
# =============================================================================

def kasteleyn_orientation_from_faces(
    adj: Dict[int, List[int]], bounded_faces: Sequence[Sequence[int]]
) -> Dict[Tuple[int, int], int]:
    """
    Construct a clockwise-odd Kasteleyn orientation from the list of bounded faces
    (each face given as a cyclic vertex list in clockwise order).
    Uses a dual spanning tree rooted at the outer face.
    Returns skew-symmetric signed adjacency dict K[(u, v)] in {+1, -1}.
    """
    # Map undirected edge -> incident bounded face indices
    edge_faces: Dict[Tuple[int, int], List[int]] = {}
    num_f = len(bounded_faces)
    for fi, face in enumerate(bounded_faces):
        L = len(face)
        for idx in range(L):
            u, v = face[idx], face[(idx + 1) % L]
            e = (u, v) if u < v else (v, u)
            edge_faces.setdefault(e, []).append(fi)

    # Dual graph: node num_f is the outer face
    OUTER = num_f
    dual_adj: Dict[int, List[Tuple[int, Tuple[int, int]]]] = {i: [] for i in range(num_f + 1)}
    for e, flist in edge_faces.items():
        if len(flist) == 2:
            f1, f2 = flist
            dual_adj[f1].append((f2, e))
            dual_adj[f2].append((f1, e))
        elif len(flist) == 1:
            f1 = flist[0]
            dual_adj[f1].append((OUTER, e))
            dual_adj[OUTER].append((f1, e))
        else:
            raise ValueError(f"Edge {e} in {len(flist)} bounded faces")

    # BFS dual spanning tree rooted at OUTER
    parent_face: Dict[int, int] = {}
    parent_edge: Dict[int, Tuple[int, int]] = {}
    order: List[int] = []
    seen = {OUTER}
    q = deque([OUTER])
    while q:
        f = q.popleft()
        order.append(f)
        for nf, e in dual_adj[f]:
            if nf not in seen:
                seen.add(nf)
                parent_face[nf] = f
                parent_edge[nf] = e
                q.append(nf)
    assert len(seen) == num_f + 1, "Dual graph not connected"

    # Initial arbitrary orientation: u -> v for u < v
    orient: Dict[Tuple[int, int], int] = {}
    for u in adj:
        for v in adj[u]:
            if u < v:
                orient[(u, v)] = 1

    # Satisfy bounded faces from leaves to root
    for fi in reversed(order):
        if fi == OUTER:
            continue
        face = bounded_faces[fi]
        L = len(face)
        cw_count = 0
        for idx in range(L):
            u, v = face[idx], face[(idx + 1) % L]
            if u < v:
                if orient[(u, v)] == 1:
                    cw_count += 1
            else:
                if orient[(v, u)] == -1:
                    cw_count += 1
        if cw_count % 2 == 0:
            pe = parent_edge[fi]
            orient[pe] *= -1

    # Verify every bounded face is clockwise-odd
    for fi, face in enumerate(bounded_faces):
        L = len(face)
        cw = 0
        for idx in range(L):
            u, v = face[idx], face[(idx + 1) % L]
            if (u < v and orient[(u, v)] == 1) or (u > v and orient[(v, u)] == -1):
                cw += 1
        assert cw % 2 == 1, f"Bounded face {fi} not clockwise-odd"

    K: Dict[Tuple[int, int], int] = {}
    for (u, v), sgn in orient.items():
        K[(u, v)] = sgn
        K[(v, u)] = -sgn
    return K


def sparse_ldlt_takahashi_exact_q(
    n: int,
    A_entries: Dict[Tuple[int, int], Fraction],
    sym_adj: Dict[int, Set[int]],
    order: Sequence[int],
) -> Tuple[Dict[Tuple[int, int], Fraction], List[Fraction]]:
    """Exact rational LDL^T + Takahashi selected inversion on SPD matrix A = K^T K."""
    pos = {v: idx for idx, v in enumerate(order)}
    C: List[List[int]] = [[] for _ in range(n)]
    later: List[Set[int]] = [set() for _ in range(n)]
    for u, nbrs in sym_adj.items():
        pu = pos[u]
        for w in nbrs:
            pw = pos[w]
            if pw > pu:
                later[pu].add(pw)
    for i in range(n):
        ci = sorted(later[i])
        C[i] = ci
        for idx_a in range(len(ci)):
            a = ci[idx_a]
            for idx_b in range(idx_a + 1, len(ci)):
                later[a].add(ci[idx_b])

    L: List[Dict[int, Fraction]] = [{} for _ in range(n)]
    D: List[Fraction] = [Fraction(0)] * n
    work: Dict[Tuple[int, int], Fraction] = {}
    for (u, v), val in A_entries.items():
        pu, pv = pos[u], pos[v]
        if pu >= pv:
            work[(pu, pv)] = val
        else:
            work[(pv, pu)] = val

    for i in range(n):
        d_ii = work.get((i, i), Fraction(0))
        assert d_ii > 0, f"Non-positive pivot {d_ii} in SPD K^T K"
        D[i] = d_ii
        ci = C[i]
        for j in ci:
            L[i][j] = work.get((j, i), Fraction(0)) / d_ii
        for idx_a, a in enumerate(ci):
            l_ai = L[i][a]
            if l_ai == 0:
                continue
            dl = d_ii * l_ai
            for idx_b in range(idx_a, len(ci)):
                b = ci[idx_b]
                l_bi = L[i][b]
                if l_bi == 0:
                    continue
                work[(b, a)] = work.get((b, a), Fraction(0)) - dl * l_bi

    Z_ord: Dict[Tuple[int, int], Fraction] = {}
    for i in range(n - 1, -1, -1):
        ci = C[i]
        for j in ci:
            s = Fraction(0)
            for k in ci:
                z_jk = Z_ord[(j, k)] if j >= k else Z_ord[(k, j)]
                s += z_jk * L[i][k]
            Z_ord[(j, i)] = -s
        s_diag = Fraction(0)
        for k in ci:
            s_diag += Z_ord[(k, i)] * L[i][k]
        Z_ord[(i, i)] = Fraction(1) / D[i] - s_diag

    Z: Dict[Tuple[int, int], Fraction] = {}
    for (a, b), val in Z_ord.items():
        ua, ub = order[a], order[b]
        Z[(ua, ub)] = val
        Z[(ub, ua)] = val
    return Z, D


def kasteleyn_exact_counts(
    adj: Dict[int, List[int]], bounded_faces: Sequence[Sequence[int]]
) -> Tuple[int, Dict[int, int]]:
    """Return (M(G), {v: M(G - N[v])}) via Theorem 3 exact Q sparse selected inversion."""
    verts = sorted(adj)
    n = len(verts)
    K = kasteleyn_orientation_from_faces(adj, bounded_faces)
    A: Dict[Tuple[int, int], Fraction] = {}
    for u in verts:
        for k in adj[u]:
            k_uk = K[(u, k)]
            for v in adj[k]:
                A[(u, v)] = A.get((u, v), Fraction(0)) + Fraction(k_uk * K[(v, k)])

    sym = graph_power(adj, 3)
    Z, D = sparse_ldlt_takahashi_exact_q(n, A, sym, verts)

    det_A = Fraction(1)
    for d_ii in D:
        det_A *= d_ii
    assert det_A.denominator == 1
    det_int = det_A.numerator
    m_sq = math.isqrt(det_int)
    assert m_sq * m_sq == det_int
    M_total = math.isqrt(m_sq)
    assert M_total * M_total == m_sq

    res_counts: Dict[int, int] = {}
    for v in verts:
        S = [v] + sorted(adj[v])
        B: Dict[Tuple[int, int], Fraction] = {}
        for a_idx in range(4):
            a = S[a_idx]
            for b_idx in range(a_idx + 1, 4):
                b = S[b_idx]
                s = Fraction(0)
                for k in adj[a]:
                    s -= Fraction(K[(a, k)]) * Z[(k, b)]
                B[(a_idx, b_idx)] = s
        pf = B[(0, 1)] * B[(2, 3)] - B[(0, 2)] * B[(1, 3)] + B[(0, 3)] * B[(1, 2)]
        cnt = abs(pf) * M_total
        assert cnt.denominator == 1, f"Non-integer Kasteleyn count {cnt}"
        res_counts[v] = cnt.numerator
    return M_total, res_counts


def count_perfect_matchings_dp(adj: Dict[int, List[int]]) -> int:
    """Exact bitmask DP count of perfect matchings (for n <= 20)."""
    verts = sorted(adj)
    n = len(verts)
    if n == 0:
        return 1
    if n % 2 == 1:
        return 0
    idx = {v: i for i, v in enumerate(verts)}
    nbr_bits = [0] * n
    for u in verts:
        ui = idx[u]
        for w in adj[u]:
            nbr_bits[ui] |= 1 << idx[w]

    memo: Dict[int, int] = {0: 1}

    def dfs(mask: int) -> int:
        if mask in memo:
            return memo[mask]
        # Pick lowest set bit
        lsb = mask & -mask
        u = lsb.bit_length() - 1
        rest = mask ^ lsb
        total = 0
        cand = rest & nbr_bits[u]
        while cand:
            b = cand & -cand
            total += dfs(rest ^ b)
            cand ^= b
        memo[mask] = total
        return total

    return dfs((1 << n) - 1)


# =============================================================================
# 5. Named Cubic Graphs, Planar Embeddings, and Counterexamples
# =============================================================================

def make_adj(n: int, edges: Sequence[Tuple[int, int]]) -> Dict[int, List[int]]:
    adj: Dict[int, List[int]] = {i: [] for i in range(n)}
    for u, v in edges:
        assert u != v and v not in adj[u]
        adj[u].append(v)
        adj[v].append(u)
    for u in adj:
        adj[u].sort()
    return adj


def assert_cubic(adj: Dict[int, List[int]], name: str) -> None:
    for u, nbrs in adj.items():
        assert len(nbrs) == 3, f"{name}: vertex {u} has degree {len(nbrs)}"


def build_k4() -> Tuple[Dict[int, List[int]], List[List[int]]]:
    edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    # Outer face: (0, 1, 2) counterclockwise -> bounded faces clockwise:
    faces = [[0, 1, 3], [1, 2, 3], [2, 0, 3]]
    return make_adj(4, edges), faces


def build_k33() -> Dict[int, List[int]]:
    edges = [(i, 3 + j) for i in range(3) for j in range(3)]
    return make_adj(6, edges)


def build_prism() -> Tuple[Dict[int, List[int]], List[List[int]]]:
    # Outer triangle 0-1-2, inner triangle 3-4-5
    edges = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]
    faces = [[3, 4, 5], [0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]]
    return make_adj(6, edges), faces


def build_cube() -> Tuple[Dict[int, List[int]], List[List[int]]]:
    # Outer 4-cycle 0-1-2-3, inner 4-cycle 4-5-6-7
    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7),
    ]
    faces = [
        [4, 5, 6, 7],
        [0, 1, 5, 4],
        [1, 2, 6, 5],
        [2, 3, 7, 6],
        [3, 0, 4, 7],
    ]
    return make_adj(8, edges), faces


def build_mixed_10() -> Tuple[Dict[int, List[int]], List[List[int]]]:
    """Cube with vertex 4 replaced by a triangle (4, 8, 9): 7/10 nice vertices."""
    # Original neighbors of 4 in cube: 0 (outer), 5 (inner), 7 (inner)
    # Replace 4 with triangle (4-8-9): 0-4, 5-8, 7-9
    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (8, 5), (5, 6), (6, 7), (7, 9),
        (0, 4), (1, 5), (2, 6), (3, 7),
        (4, 8), (8, 9), (9, 4),
    ]
    faces = [
        [4, 8, 9],
        [8, 5, 6, 7, 9],
        [0, 1, 5, 8, 4],
        [1, 2, 6, 5],
        [2, 3, 7, 6],
        [3, 0, 4, 9, 7],
    ]
    return make_adj(10, edges), faces


def build_petersen() -> Dict[int, List[int]]:
    edges = []
    for i in range(5):
        edges.append((i, (i + 1) % 5))
        edges.append((5 + i, 5 + (i + 2) % 5))
        edges.append((i, 5 + i))
    return make_adj(10, edges)


def build_dodecahedron() -> Tuple[Dict[int, List[int]], List[List[int]]]:
    # Outer 5-cycle: 0-1-2-3-4
    # Middle 10-cycle: 5-6-7-8-9-10-11-12-13-14 (even connected to outer, odd to inner)
    # Inner 5-cycle: 15-16-17-18-19
    edges = []
    for i in range(5):
        edges.append((i, (i + 1) % 5))
        edges.append((i, 5 + 2 * i))
        edges.append((15 + i, 15 + (i + 1) % 5))
        edges.append((15 + i, 5 + (2 * i + 1) % 10))
    for i in range(10):
        edges.append((5 + i, 5 + (i + 1) % 10))

    faces = [[15, 16, 17, 18, 19]]
    # 5 inner-middle pentagons
    for i in range(5):
        a = 15 + i
        b = 15 + (i + 1) % 5
        m1 = 5 + (2 * i + 1) % 10
        m2 = 5 + (2 * i + 2) % 10
        m3 = 5 + (2 * i + 3) % 10
        faces.append([a, m1, m2, m3, b])
    # 5 outer-middle pentagons
    for i in range(5):
        o1 = i
        o2 = (i + 1) % 5
        m1 = 5 + 2 * i
        m2 = 5 + (2 * i + 1) % 10
        m3 = 5 + (2 * i + 2) % 10
        faces.append([o1, o2, m3, m2, m1])
    return make_adj(20, edges), faces


def build_bridged_d2_16() -> Tuple[Dict[int, List[int]], Dict[int, int]]:
    """
    16-vertex 3-lobe star with d=2 and explicit forced maximum matching
    requiring 2 unit-path augmentations at center vertex 0.
    """
    edges: List[Tuple[int, int]] = []
    for lobe in range(3):
        base = 1 + 5 * lobe
        port = base
        a, b, c, d_v = base + 1, base + 2, base + 3, base + 4
        edges.append((0, port))
        # Subdivided K4: remove edge (a, b) and insert port
        edges.extend([
            (port, a), (port, b),
            (a, c), (a, d_v), (b, c), (b, d_v), (c, d_v),
        ])
    adj = make_adj(16, edges)
    # Forced maximum matching of size 7 (d=2):
    # Match 0 to lobe-0 port (1); cover lobe-0 rest (2-4, 3-5)
    # In lobes 1 and 2, match port internally (6-7, 11-12) and one more edge (8-9, 13-14),
    # leaving 10 and 15 free. Deleting N[0]={0,1,6,11} exposes 7 and 12 alongside 10 and 15 (f=4).
    pairs = [(0, 1), (2, 4), (3, 5), (6, 7), (8, 9), (11, 12), (13, 14)]
    forced: Dict[int, int] = {}
    for u, v in pairs:
        forced[u] = v
        forced[v] = u
    return adj, forced


def build_bridged_d4_34() -> Dict[int, List[int]]:
    """
    34-vertex cubic graph with deficiency d=4:
    Three centers (0, 1, 2) connected to a central triangle-free hub vertex 3,
    and each center connected to two 5-vertex subdivided-K4 odd lobes (6 lobes total).
    Deleting {0, 1, 2} leaves 7 odd components (6 lobes + isolated vertex 3),
    so Tutte's theorem forces d >= 7 - 3 = 4.
    """
    edges: List[Tuple[int, int]] = [(0, 3), (1, 3), (2, 3)]
    nxt = 4
    for center in (0, 1, 2):
        for _ in range(2):
            port, a, b, c, d_v = nxt, nxt + 1, nxt + 2, nxt + 3, nxt + 4
            nxt += 5
            edges.append((center, port))
            edges.extend([
                (port, a), (port, b),
                (a, c), (a, d_v), (b, c), (b, d_v), (c, d_v),
            ])
    assert nxt == 34
    return make_adj(34, edges)


# =============================================================================
# 6. Main Verification Driver
# =============================================================================

def main() -> int:
    t0 = time.perf_counter()
    checks_passed = 0

    def record(msg: str) -> None:
        nonlocal checks_passed
        checks_passed += 1
        print(f"  [PASS #{checks_passed:02d}] {msg}")

    print("=== 1. Theorem 1 (General Cubic Warm-Start, Exposure Formula & Caps) ===")
    k4, k4_faces = build_k4()
    k33 = build_k33()
    prism, prism_faces = build_prism()
    cube, cube_faces = build_cube()
    mixed10, mixed10_faces = build_mixed_10()
    petersen = build_petersen()
    dodec, dodec_faces = build_dodecahedron()
    d2_16, d2_forced = build_bridged_d2_16()
    d4_34 = build_bridged_d4_34()

    general_suite = [
        ("K4", k4, 0, 4, None),
        ("K3,3", k33, 0, 0, None),
        ("Prism", prism, 0, 6, None),
        ("Cube", cube, 0, 0, None),
        ("Mixed_10", mixed10, 0, 7, None),
        ("Petersen", petersen, 0, 10, None),
        ("Dodecahedron", dodec, 0, 20, None),
        ("Bridged_d2_16 (default)", d2_16, 2, 1, None),
        ("Bridged_d2_16 (forced M)", d2_16, 2, 1, d2_forced),
        ("Bridged_d4_34", d4_34, 4, 0, None),
    ]
    total_general_decisions = 0
    for name, adj, exp_d, exp_nice_cnt, forced in general_suite:
        assert_cubic(adj, name)
        gt = ground_truth_nice_vertices(adj)
        warm, d, searches = warm_start_nice_vertices(adj, forced_match=forced)
        assert d == exp_d, f"{name}: expected d={exp_d}, got {d}"
        assert warm == gt, f"{name}: warm {warm} != ground truth {gt}"
        assert len(warm) == exp_nice_cnt, f"{name}: expected {exp_nice_cnt} nice, got {len(warm)}"
        total_general_decisions += len(adj)
        if name == "Petersen":
            assert all(c == 1 for c in searches.values()), "Petersen sharpness failed"
        if name == "Bridged_d2_16 (forced M)":
            assert searches[0] == 2, f"Expected 2 augmentations at center 0, got {searches[0]}"
        record(f"{name:26s} n={len(adj):2d}, d={d}, nice={len(warm):2d}/{len(adj):2d}, max_searches={max(searches.values())}")

    print("\n=== 2. Non-Cubic Boundary Counterexamples ===")
    # (a) Degree-5 center with d=0 leaving f=4 free vertices and matchable residual
    deg5_edges = [
        (0, 1), (0, 2), (0, 3), (0, 4), (0, 5),
        (2, 6), (3, 7), (4, 8), (5, 9),
        (6, 7), (8, 9),
    ]
    deg5 = make_adj(10, deg5_edges)
    M_deg5 = {0: 1, 1: 0, 2: 6, 6: 2, 3: 7, 7: 3, 4: 8, 8: 4, 5: 9, 9: 5}
    H_deg5 = induced_subgraph(deg5, {0, 1, 2, 3, 4, 5})
    M0_deg5 = {u: w for u, w in M_deg5.items() if u in H_deg5 and w in H_deg5}
    assert len(M_deg5) == 10 and len(H_deg5) - len(M0_deg5) == 4
    assert len(maximum_matching(H_deg5)) == 4
    record("Degree-5 center (d=0): residual leaves f=4 free vertices yet is perfect-matchable")

    # (b) K_{1,5} has d=4 yet deleting N[0] leaves empty (matchable) graph
    k15 = make_adj(6, [(0, i) for i in range(1, 6)])
    M_k15 = maximum_matching(k15)
    assert len(k15) - len(M_k15) == 4
    assert len(induced_subgraph(k15, {0, 1, 2, 3, 4, 5})) == 0
    record("Star K_{1,5} (d=4): deleting N[0] leaves empty (matchable) graph")

    print("\n=== 3. Theorem 2 (Planar G^3 Gram Matrix LDL^T + Takahashi) ===")
    planar_suite = [
        ("K4", k4, k4_faces),
        ("Prism", prism, prism_faces),
        ("Cube", cube, cube_faces),
        ("Mixed_10", mixed10, mixed10_faces),
        ("Dodecahedron", dodec, dodec_faces),
    ]
    for name, adj, _ in planar_suite:
        gt = ground_truth_nice_vertices(adj)
        got, missing = gram_g3_nice_vertices(adj, seed=2026, power=3)
        assert missing == 0 and got == gt, f"{name}: Gram G^3 mismatch"
        # Specialization check: x = 1_M => -T^2 = I_n
        M = maximum_matching(adj)
        assert len(M) == len(adj)
        for u in adj:
            for v in adj:
                val = 0
                for k in adj[u]:
                    if M[u] == k and M[v] == k:
                        # T_{uk} = +1 if u<k else -1; (-T^2)_{uv} = sum_k T_{uk} T_{vk}
                        s_uk = 1 if u < k else -1
                        s_vk = 1 if v < k else -1
                        val += s_uk * s_vk
                assert val == (1 if u == v else 0), f"{name}: x=1_M failed at ({u},{v})"
        record(f"{name:14s} G^3 Gram+Takahashi exact ({len(got)}/{len(adj)} nice) & x=1_M => -T^2=I_n")

    # G^2 truncation failure on Dodecahedron
    assert 7 in dodec[1] and {1, 4} <= set(dodec[0])
    assert 4 not in dodec[7] and set(dodec[7]).isdisjoint(dodec[4])
    _, missing_g2 = gram_g3_nice_vertices(dodec, seed=2026, power=2)
    assert missing_g2 > 0, "Expected missing Z entries under G^2 on Dodecahedron"
    record(f"Dodecahedron G^2 truncation refutation: {missing_g2} missing Z entries (this ordering needs distance-three entries)")

    # K4 zero-first-Gram-pivot hazard with Pf(T) = 1
    c_val = 2041534867
    assert (1 * 1 + 2 * 2 + c_val * c_val) % PRIME == 0
    # T with upper triangle (0,1)=1, (0,2)=2, (0,3)=c_val, (1,2)=0, (1,3)=0, (2,3)=1 => Pf(T) = 1*1 = 1
    pf_k4 = (1 * 1 - 2 * 0 + c_val * 0) % PRIME
    assert pf_k4 == 1
    record("K4 hazard: Pf(T) = 1 (invertible) yet first Gram pivot 1^2 + 2^2 + 2041534867^2 == 0 (mod 2^31-1)")

    print("\n=== 4. Theorem 3 (Deterministic Kasteleyn Exact Counting over Q) ===")
    total_kasteleyn = 0
    for name, adj, faces in planar_suite:
        M_tot_k, res_k = kasteleyn_exact_counts(adj, faces)
        M_tot_dp = count_perfect_matchings_dp(adj)
        assert M_tot_k == M_tot_dp, f"{name}: M(G) {M_tot_k} != DP {M_tot_dp}"
        for v in sorted(adj):
            H = induced_subgraph(adj, {v} | set(adj[v]))
            dp_v = count_perfect_matchings_dp(H)
            assert res_k[v] == dp_v, f"{name} v={v}: Kasteleyn {res_k[v]} != DP {dp_v}"
            total_kasteleyn += 1
        vals = sorted(set(res_k.values()))
        record(f"{name:14s} M(G)={M_tot_k:2d}, all {len(adj):2d} residual counts exact vs DP (values={vals})")

    elapsed = time.perf_counter() - t0
    print(
        f"\nALL {checks_passed} CHECKS PASSED in {elapsed:.3f}s "
        f"({total_general_decisions} general decisions, {total_kasteleyn} exact Kasteleyn counts)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

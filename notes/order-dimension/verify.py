"""Standalone verification script for the order-dimension constructions:
Order-Dimension Amplification and Rigidity in Antichain Amalgamations
of Locally Distributive Posets.

Checks:
  1. Baker's theorem (dim DM(P) = dim P and exact coordinate realizer lifting)
     on 6 control posets via exact SAT.
  2. Section 2 common-maximal split S_k constructions for (d, k) in
     {(2,3), (2,4), (3,4), (3,5), (3,6)} plus the explicit 6-point witness.
  3. Section 3 single-target routed S_k constructions for all 10 pairs
     3 <= k <= 6, 2 <= d < k: chain intervals, Z^d and Z^k embeddings,
     |DM(P)| = 2^k + 2k - d, and exact SAT on P and DM(P) for k in {3, 4}.
  4. Section 3 d=2 rigidity exhaustive check for (k, d) = (3, 2) and (4, 2).
"""

from __future__ import annotations

import itertools
import sys
import time
from typing import Dict, FrozenSet, Iterable, List, Optional, Sequence, Set, Tuple

from pysat.solvers import Glucose4


# ---------------------------------------------------------------------------
# Core poset, Dedekind-MacNeille completion, and exact SAT dimension utilities
# ---------------------------------------------------------------------------

def transitive_closure(n: int, edges: Iterable[Tuple[int, int]]) -> List[int]:
    """Return strict reachability bitmasks: bit j in mask[i] iff i < j."""
    adj = [0] * n
    for u, v in edges:
        if u != v:
            adj[u] |= 1 << v
    changed = True
    while changed:
        changed = False
        for i in range(n):
            m = adj[i]
            cur = m
            while cur:
                lsb = cur & -cur
                j = lsb.bit_length() - 1
                m |= adj[j]
                cur ^= lsb
            if m != adj[i]:
                adj[i] = m
                changed = True
    for i in range(n):
        assert not ((adj[i] >> i) & 1), f"Cycle detected at vertex {i}"
    return adj


def leq_masks(strict_adj: Sequence[int]) -> List[int]:
    return [strict_adj[i] | (1 << i) for i in range(len(strict_adj))]


def check_all_intervals_chains(strict_adj: Sequence[int], max_len: Optional[int] = None) -> None:
    n = len(strict_adj)
    leq = leq_masks(strict_adj)
    for x in range(n):
        for y in range(n):
            if not ((leq[x] >> y) & 1):
                continue
            # Elements z with x <= z <= y
            interval = [z for z in range(n) if ((leq[x] >> z) & 1) and ((leq[z] >> y) & 1)]
            if max_len is not None:
                assert len(interval) <= max_len, f"Interval [{x},{y}] has size {len(interval)} > {max_len}"
            for a, b in itertools.combinations(interval, 2):
                comp = ((leq[a] >> b) & 1) or ((leq[b] >> a) & 1)
                assert comp, f"Interval [{x},{y}] is not a chain: {a} || {b}"


def dm_completion(strict_adj: Sequence[int]) -> Tuple[List[int], List[int]]:
    """Compute DM(P) as bitmasks of subsets of P and its strict inclusion poset."""
    n = len(strict_adj)
    leq = leq_masks(strict_adj)
    # Principal ideals: down[x] = {y : y <= x}
    down = [0] * n
    for y in range(n):
        for x in range(n):
            if (leq[y] >> x) & 1:
                down[x] |= 1 << y
    full = (1 << n) - 1
    cuts: Set[int] = {full} | set(down)
    queue = list(cuts)
    while queue:
        c = queue.pop()
        for d in down:
            inter = c & d
            if inter not in cuts:
                cuts.add(inter)
                queue.append(inter)
    cut_list = sorted(cuts, key=lambda m: (m.bit_count(), m))
    m = len(cut_list)
    dm_adj = [0] * m
    for i in range(m):
        ci = cut_list[i]
        for j in range(m):
            if i != j and (ci & cut_list[j]) == ci:
                dm_adj[i] |= 1 << j
    return cut_list, dm_adj


def verify_realizer(strict_adj: Sequence[int], orders: Sequence[Sequence[int]]) -> bool:
    """Verify that `orders` is a valid realizer of `strict_adj`."""
    n = len(strict_adj)
    if not orders:
        return False
    ranks: List[List[int]] = []
    for order in orders:
        if len(order) != n or set(order) != set(range(n)):
            return False
        r = [0] * n
        for pos, x in enumerate(order):
            r[x] = pos
        ranks.append(r)
    for x in range(n):
        for y in range(n):
            if x == y:
                continue
            all_less = all(r[x] < r[y] for r in ranks)
            is_less = bool((strict_adj[x] >> y) & 1)
            if all_less != is_less:
                return False
    return True


def sat_realizer(strict_adj: Sequence[int], t: int) -> Optional[List[List[int]]]:
    """Return a realizer of size t via Glucose4, or None if dim(P) > t."""
    n = len(strict_adj)
    if n <= 1:
        return [[0] * n for _ in range(t)]
    # Variable v(k, i, j) for 0 <= k < t, 0 <= i < j < n: True iff i <_k j
    pair_idx: Dict[Tuple[int, int], int] = {}
    idx = 0
    for i in range(n):
        for j in range(i + 1, n):
            pair_idx[(i, j)] = idx
            idx += 1
    num_pairs = idx

    def var(k: int, i: int, j: int) -> int:
        if i < j:
            return k * num_pairs + pair_idx[(i, j)] + 1
        return -(k * num_pairs + pair_idx[(j, i)] + 1)

    clauses: List[List[int]] = []
    # Transitivity (forbid directed 3-cycles) in each linear order
    for k in range(t):
        for i in range(n):
            for j in range(i + 1, n):
                for l in range(j + 1, n):
                    vij = var(k, i, j)
                    vjl = var(k, j, l)
                    vil = var(k, i, l)
                    clauses.append([-vij, -vjl, vil])
                    clauses.append([vij, vjl, -vil])
    # Forced comparisons & incomparable reversals
    for i in range(n):
        for j in range(i + 1, n):
            ij = bool((strict_adj[i] >> j) & 1)
            ji = bool((strict_adj[j] >> i) & 1)
            if ij:
                for k in range(t):
                    clauses.append([var(k, i, j)])
            elif ji:
                for k in range(t):
                    clauses.append([-var(k, i, j)])
            else:
                # Must have at least one order with i < j and at least one with j < i
                clauses.append([var(k, i, j) for k in range(t)])
                clauses.append([-var(k, i, j) for k in range(t)])

    with Glucose4(bootstrap_with=clauses) as solver:
        if not solver.solve():
            return None
        model = set(solver.get_model())
    orders: List[List[int]] = []
    for k in range(t):
        out_deg = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                if var(k, i, j) in model:
                    out_deg[j] += 1
                else:
                    out_deg[i] += 1
        order = sorted(range(n), key=lambda x: out_deg[x])
        orders.append(order)
    assert verify_realizer(strict_adj, orders), "SAT realizer failed re-intersection check"
    return orders


def exact_dimension(strict_adj: Sequence[int], max_t: int = 6) -> Tuple[int, List[List[int]]]:
    for t in range(1, max_t + 1):
        res = sat_realizer(strict_adj, t)
        if res is not None:
            return t, res
    raise RuntimeError(f"Dimension exceeds {max_t}")


def verify_coord_embedding(strict_adj: Sequence[int], coords: Sequence[Tuple[int, ...]]) -> None:
    n = len(strict_adj)
    assert len(coords) == n
    for x in range(n):
        for y in range(n):
            if x == y:
                continue
            le_coord = all(cx <= cy for cx, cy in zip(coords[x], coords[y]))
            is_less = bool((strict_adj[x] >> y) & 1)
            assert le_coord == is_less, (
                f"Coordinate embedding mismatch at ({x},{y}): "
                f"coord_le={le_coord}, poset_lt={is_less}, {coords[x]} vs {coords[y]}"
            )


def standard_example_adj(k: int) -> List[int]:
    edges = [(i, k + j) for i in range(k) for j in range(k) if i != j]
    return transitive_closure(2 * k, edges)


# ---------------------------------------------------------------------------
# Check 1: Baker's Theorem + explicit realizer lifting
# ---------------------------------------------------------------------------

def check_baker_theorem() -> int:
    controls: Dict[str, Tuple[int, List[Tuple[int, int]], int]] = {
        "M3": (5, [(0, 1), (0, 2), (0, 3), (1, 4), (2, 4), (3, 4)], 2),
        "N5": (5, [(0, 1), (1, 2), (2, 4), (0, 3), (3, 4)], 2),
        "S3": (6, [(i, 3 + j) for i in range(3) for j in range(3) if i != j], 3),
        "S4": (8, [(i, 4 + j) for i in range(4) for j in range(4) if i != j], 4),
        "2+2+2": (6, [(0, 1), (2, 3), (4, 5)], 2),
        "C4": (8, [(0, 4), (0, 5), (1, 5), (1, 6), (2, 6), (2, 7), (3, 7), (3, 4)], 3),
    }
    passed = 0
    for name, (n, edges, expected_dim) in controls.items():
        adj = transitive_closure(n, edges)
        dim_p, realizer_p = exact_dimension(adj)
        assert dim_p == expected_dim, f"{name}: dim(P)={dim_p} != {expected_dim}"

        cuts, dm_adj = dm_completion(adj)
        dim_dm, _ = exact_dimension(dm_adj)
        assert dim_dm == dim_p, f"{name}: dim(DM)={dim_dm} != dim(P)={dim_p}"

        # Verify Baker's explicit realizer lift v_j(X) = max({0} U {r_j(x) : x in X})
        lifted: List[List[int]] = []
        for order in realizer_p:
            rank = [0] * n
            for pos, x in enumerate(order):
                rank[x] = pos + 1
            def v(mask: int) -> int:
                m = 0
                cur = mask
                while cur:
                    lsb = cur & -cur
                    x = lsb.bit_length() - 1
                    if rank[x] > m:
                        m = rank[x]
                    cur ^= lsb
                return m
            lifted_order = sorted(range(len(cuts)), key=lambda idx: (v(cuts[idx]), cuts[idx].bit_count(), idx))
            lifted.append(lifted_order)
        assert verify_realizer(dm_adj, lifted), f"{name}: Baker lift failed"
        passed += 1
    return passed


# ---------------------------------------------------------------------------
# Check 2: Section 2 common-maximal split S_k constructions
# ---------------------------------------------------------------------------

def block_realizer_for_piece(k: int, idx_set: List[int]) -> List[List[int]]:
    """Explicit realizer from Section 2 for Q_I on idx_set U {k..2k-1}."""
    r = len(idx_set)
    b_all = list(range(k, 2 * k))
    outside_b = [k + h for h in range(k) if h not in idx_set]
    verts = idx_set + b_all
    v2pos = {v: p for p, v in enumerate(verts)}
    if r == 1:
        i = idx_set[0]
        leaves = [k + h for h in range(k) if h != i]
        o1 = [k + i, i] + leaves
        o2 = [i] + list(reversed(leaves)) + [k + i]
        return [[v2pos[v] for v in o1], [v2pos[v] for v in o2]]
    orders: List[List[int]] = []
    for t_idx, i in enumerate(idx_set):
        other_a = [h for h in idx_set if h != i]
        other_b = [k + h for h in idx_set if h != i]
        out_b = list(reversed(outside_b)) if t_idx == 1 else list(outside_b)
        seq = other_a + [k + i, i] + out_b + other_b
        orders.append([v2pos[v] for v in seq])
    return orders


def check_section2() -> int:
    passed = 0
    for d, k in [(2, 3), (2, 4), (3, 4), (3, 5), (3, 6)]:
        adj = standard_example_adj(k)
        check_all_intervals_chains(adj, max_len=2)
        cuts, dm_adj = dm_completion(adj)
        assert len(cuts) == 2 ** k, f"S_{k}: |DM|={len(cuts)} != {2**k}"

        i1 = list(range(d))
        i2 = list(range(d, k))
        for idx_set, cap in [(i1, d), (i2, d)]:
            verts = idx_set + list(range(k, 2 * k))
            sub_edges = [
                (u_i, v_i)
                for u_i, u in enumerate(verts)
                for v_i, v in enumerate(verts)
                if (adj[u] >> v) & 1
            ]
            sub_adj = transitive_closure(len(verts), sub_edges)
            realizer = block_realizer_for_piece(k, idx_set)
            assert len(realizer) <= cap
            assert verify_realizer(sub_adj, realizer), f"Section 2 block realizer failed for ({d},{k})"
        if k <= 4:
            dim_p, _ = exact_dimension(adj)
            dim_dm, _ = exact_dimension(dm_adj)
            assert dim_p == k and dim_dm == k
        passed += 1

    # Explicit d=2, k=3 small witness from Example 2.2
    s3_adj = standard_example_adj(3)
    s3_realizer = [[1, 2, 3, 0, 4, 5], [0, 2, 4, 1, 3, 5], [0, 1, 5, 2, 3, 4]]
    assert verify_realizer(s3_adj, s3_realizer)
    cuts, _ = dm_completion(s3_adj)
    assert sorted(cuts) == [0, 1, 2, 4, 14, 21, 35, 63]
    passed += 1
    return passed


# ---------------------------------------------------------------------------
# Check 3: Section 3 single-target routed S_k constructions
# ---------------------------------------------------------------------------

def build_section3(k: int, d: int):
    """Build the Theorem 3.2 amalgam and return posets, metadata, and embeddings."""
    m = k - d + 2
    B = list(range(1, m + 1))
    E = list(range(m + 1, k + 1))
    # Vertex indexing (0-based):
    #   a_1..a_k -> 0..k-1
    #   z_0..z_{2k-d-1} -> k..3k-d-1
    #   b_1..b_k -> 3k-d..4k-d-1
    z_specs: List[Tuple[int, FrozenSet[int], str, int]] = []
    # (target i in 1..k, subset S subset of 1..k, kind in {'prefix','suffix','extra'}, param)
    for i in range(1, k + 1):
        if i == 1:
            S = frozenset(range(2, k + 1))
            z_specs.append((i, S, "suffix", 2))
        elif i == m:
            S = frozenset(set(range(1, k + 1)) - {m})
            z_specs.append((i, S, "prefix", m - 1))
        elif i in E:
            S = frozenset(set(range(1, k + 1)) - {i})
            z_specs.append((i, S, "extra", i))
        else:
            s_left = frozenset(list(range(1, i)) + E)
            s_right = frozenset(range(i + 1, m + 1))
            z_specs.append((i, s_left, "prefix", i - 1))
            z_specs.append((i, s_right, "suffix", i + 1))

    num_z = len(z_specs)
    assert num_z == 2 * k - d
    n = 2 * k + num_z
    assert n == 4 * k - d

    edges_p1: List[Tuple[int, int]] = []
    edges_p2: List[Tuple[int, int]] = []
    for idx, (target_i, S, _, _) in enumerate(z_specs):
        z_v = k + idx
        b_v = k + num_z + (target_i - 1)
        for h in S:
            edges_p1.append((h - 1, z_v))
        edges_p2.append((z_v, b_v))

    adj_p = transitive_closure(n, edges_p1 + edges_p2)

    # Induced P1 (0..k+num_z-1) and P2 (k..n-1)
    n1 = k + num_z
    adj_p1 = transitive_closure(n1, edges_p1)
    n2 = num_z + k
    adj_p2 = transitive_closure(n2, [(u - k, v - k) for u, v in edges_p2])

    # Z^d embedding of P1
    coords_p1: List[Tuple[int, ...]] = []
    for j in range(1, k + 1):
        if j <= m:
            coords_p1.append((j, m + 1 - j) + tuple(0 for _ in E))
        else:
            coords_p1.append((0, 0) + tuple(2 if h == j else 0 for h in E))
    for target_i, S, kind, param in z_specs:
        if kind == "prefix":
            base = (param, 3 * m - param)
            extra = tuple(2 if h in S else 1 for h in E)
            coords_p1.append(base + extra)
        elif kind == "suffix":
            base = (2 * m + param, m + 1 - param)
            extra = tuple(2 if h in S else 1 for h in E)
            coords_p1.append(base + extra)
        else:
            base = (4 * m, 4 * m)
            extra = tuple(0 if h == target_i else 2 for h in E)
            coords_p1.append(base + extra)

    # Z^k embedding of P
    coords_p: List[Tuple[int, ...]] = []
    for h in range(1, k + 1):
        coords_p.append(tuple(2 if c == h else 0 for c in range(1, k + 1)))
    for target_i, S, _, _ in z_specs:
        coords_p.append(tuple(0 if c == target_i else (2 if c in S else 1) for c in range(1, k + 1)))
    for i in range(1, k + 1):
        coords_p.append(tuple(0 if c == i else 3 for c in range(1, k + 1)))

    return adj_p, adj_p1, adj_p2, z_specs, coords_p1, coords_p


def check_section3() -> int:
    passed = 0
    for k in range(3, 7):
        for d in range(2, k):
            adj_p, adj_p1, adj_p2, z_specs, coords_p1, coords_p = build_section3(k, d)
            num_z = 2 * k - d
            # Induced S_k on a_i and b_i
            for i in range(k):
                for j in range(k):
                    bi = k + num_z + j
                    assert bool((adj_p[i] >> bi) & 1) == (i != j)
            # Chain intervals of size <= 3
            check_all_intervals_chains(adj_p, max_len=3)
            # Coordinate embeddings
            verify_coord_embedding(adj_p1, coords_p1)
            verify_coord_embedding(adj_p, coords_p)
            # Explicit 2-realizer of P2 (disjoint union of k stars)
            by_target: Dict[int, List[int]] = {i: [] for i in range(1, k + 1)}
            for idx, (ti, _, _, _) in enumerate(z_specs):
                by_target[ti].append(idx)
            o1: List[int] = []
            o2: List[int] = []
            for i in range(1, k + 1):
                o1.extend(by_target[i])
                o1.append(num_z + i - 1)
            for i in range(k, 0, -1):
                o2.extend(reversed(by_target[i]))
                o2.append(num_z + i - 1)
            assert verify_realizer(adj_p2, [o1, o2])
            # Exact |DM(P)|
            cuts, dm_adj = dm_completion(adj_p)
            assert len(cuts) == (1 << k) + 2 * k - d
            # Exact SAT verification for k <= 4 (including DM(P))
            if k <= 4:
                dp1, _ = exact_dimension(adj_p1)
                dp2, _ = exact_dimension(adj_p2)
                dp, _ = exact_dimension(adj_p)
                ddm, _ = exact_dimension(dm_adj)
                assert (dp1, dp2, dp, ddm) == (d, 2, k, k), f"SAT mismatch at ({k},{d})"
            passed += 1
    return passed


# ---------------------------------------------------------------------------
# Check 4: Exhaustive d=2 rigidity check for k=3, 4
# ---------------------------------------------------------------------------

def set_partitions(elements: List[int], max_parts: int) -> List[List[FrozenSet[int]]]:
    """All partitions of `elements` into 1..max_parts nonempty subsets."""
    if not elements:
        return [[]]
    first, rest = elements[0], elements[1:]
    res: List[List[FrozenSet[int]]] = []
    for part in set_partitions(rest, max_parts):
        if len(part) < max_parts:
            res.append(part + [frozenset([first])])
        for idx in range(len(part)):
            nxt = list(part)
            nxt[idx] = nxt[idx] | {first}
            res.append(nxt)
    return res


def check_rigidity_d2() -> int:
    """Verify Theorem 3.4 exhaustively for k=3 (3!/2=3) and k=4 (4!/2=12)."""
    passed = 0
    for k, expected_count in [(3, 3), (4, 12)]:
        # For d=2, each target i needs a partition of [k]\{i} into r_i >= 1 nonempty parts
        # with sum r_i <= 2k - 2. Every target has r_i <= 2 (if any r_i >= 3, sum > 2k-2
        # unless >= 3 targets have r_i = 1, which is already impossible for dim P1 <= 2).
        # We test all r_i >= 1 with sum r_i <= 2k - 2.
        max_total = 2 * k - 2
        per_target_parts: List[List[List[FrozenSet[int]]]] = []
        for i in range(k):
            comp = [h for h in range(k) if h != i]
            per_target_parts.append(set_partitions(comp, max_parts=min(len(comp), max_total - (k - 1))))

        below_feasible = 0
        at_feasible = 0
        for choice in itertools.product(*per_target_parts):
            total_z = sum(len(p) for p in choice)
            if total_z > max_total:
                continue
            # Build P1 on {0..k-1} U {k..k+total_z-1}
            edges: List[Tuple[int, int]] = []
            z_id = k
            for parts in choice:
                for S in parts:
                    for h in S:
                        edges.append((h, z_id))
                    z_id += 1
            adj_p1 = transitive_closure(k + total_z, edges)
            if sat_realizer(adj_p1, 2) is not None:
                if total_z < max_total:
                    below_feasible += 1
                else:
                    at_feasible += 1

        assert below_feasible == 0, f"k={k}: found {below_feasible} solutions below 2k-2"
        assert at_feasible == expected_count, f"k={k}: found {at_feasible} != {expected_count}"
        passed += 1
    return passed


def main() -> int:
    t0 = time.perf_counter()
    c1 = check_baker_theorem()
    c2 = check_section2()
    c3 = check_section3()
    c4 = check_rigidity_d2()
    dt = time.perf_counter() - t0
    total = c1 + c2 + c3 + c4
    print(f"PASS: Baker controls={c1}, Section 2={c2}, Section 3={c3}, d=2 Rigidity={c4} "
          f"(total={total} checks passed in {dt:.2f}s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

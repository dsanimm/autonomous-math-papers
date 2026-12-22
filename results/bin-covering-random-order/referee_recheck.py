"""Independent integer passage certificates and rational parameter bounds."""

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
import json
from pathlib import Path
import random
import time

import numpy as np


N = 400
S = 10**12
ROOT = Path(__file__).resolve().parents[1]


def ceildiv(a, b):
    return -((-a) // b)


def passages(max_index, denominator, half):
    """Integer candidates, followed by a separate, outward-rounded check."""
    cap = N // 2 if half else N
    k = np.arange(1, cap + 1, dtype=np.int64)[:, None]
    out = []
    for start in range(0, max_index + 1, 96):
        mass = np.arange(start, min(start + 96, max_index + 1), dtype=np.int64)
        rates = N * mass
        normalizer = denominator * k + rates
        one = np.empty((N + 1, len(mass)), dtype=np.int64)
        two = np.empty_like(one)
        one[0] = S * (denominator * cap) // (denominator * cap + rates)
        two[0] = one[0] * (denominator * cap) // (denominator * cap + rates)
        for r in range(1, N + 1):
            width = min(r, cap)
            step = denominator * k[:width]
            divisor = normalizer[:width]
            lag = slice(r - width, r)
            one[r] = ((step * S + rates * one[lag][::-1]) // divisor).max(axis=0)
            two[r] = ((step * one[r] + rates * two[lag][::-1]) // divisor).max(axis=0)

        def lift(candidate, target):
            assert (np.diff(candidate, axis=0) >= 0).all()
            at_node = np.full_like(candidate, N * S)
            for r in range(1, N + 1):
                width = min(r, cap)
                diff = candidate[r] - candidate[r - width:r][::-1]
                at_node[r] = (N * diff // k[:width]).min(axis=0)
            lower = np.minimum(at_node[:-1], at_node[1:])
            shortfall = target - candidate[:-1] - mass * lower // denominator
            crossing = ceildiv(target * (denominator * cap), denominator * cap + rates)
            offset = np.maximum(0, np.maximum(shortfall, crossing - candidate[:-1])).max(axis=0)
            return candidate + offset

        u_one = lift(one, S)
        u_two = lift(two, u_one[1:])
        out.extend(np.minimum(S, (u_one if half else u_two)[-1]))
    return np.minimum.accumulate(out)


def verify_majorant(nodes, psi):
    j = np.arange(1601, dtype=np.int64)
    worst = 1.0
    for i in range(800):
        a = j[j <= 2 * (i + 1)]
        index = 100 * np.maximum(4 * i - 2 * (a + 1), 0) // (401 + a)
        cell, offset = divmod(i + 1, 5)
        left = int(nodes[cell])
        v = 5 * left if offset == 0 else (5 - offset) * left + offset * int(nodes[cell + 1])
        lhs = v * 200 * (400 + a)**2
        rhs = 400**2 * psi[index]
        assert (lhs >= rhs).all(), i
        worst = min(worst, ((lhs - rhs) / (S * (400 + a)**2)).min())
    print(f"Exact majorant check. Minimum margin {worst:.10g}", flush=True)


class ParameterBounds:
    def __init__(self, nodes, table):
        self.nodes = [Q(int(x), 10**9) for x in nodes]
        self.table = [Q(int(x), S) for x in table]
        self.prefix = [Q(0)]
        for a, b in zip(self.nodes, self.nodes[1:]):
            self.prefix.append(self.prefix[-1] + (a + b) / 40)

    @lru_cache(maxsize=8192)
    def integral(self, x):
        if x >= 8:
            return self.prefix[-1] + (x - 8) * self.nodes[-1]
        j = (20 * x).__floor__()
        delta = x - Q(j, 20)
        return self.prefix[j] + delta * self.nodes[j] + 10 * delta**2 * (
            self.nodes[j + 1] - self.nodes[j]
        )

    def parts(self, b0, b1, w0, w1):
        wmax = min(w1, b1)
        a = (3 + wmax) / 2
        m = (2 - b1 - wmax) / (2 * b1)
        p = self.table[min(3200, (2000 * m).__floor__())]
        c = 4 / b1 - 4
        q = 1 - w0 / b1
        return a, (p + self.kappa(c, q)) / b0

    def kappa(self, c, q):
        return (self.integral(c / 2 + 2*q) - self.integral(c / 2)
                + self.integral(c + 2) - self.integral(c + 2*q)) / 2

    def phi(self, x):
        if x >= 8:
            return self.nodes[-1]
        j = (20*x).__floor__()
        return self.nodes[j] + (20*x-j) * (self.nodes[j+1]-self.nodes[j])

    def strip_upper(self, lo, hi, p, q_intercept, q_slope):
        """Use concavity of the primitive for an affine upper bound on kappa."""
        if lo == hi:
            return lo * (p + self.kappa(4*lo-4, q_intercept+q_slope*lo))
        mid = (lo + hi) / 2
        tangent_constant = tangent_slope = Q(0)
        for intercept, slope in ((2*q_intercept-2, 2+2*q_slope), (-2, 4)):
            x = intercept + slope*mid
            derivative = self.phi(x) * slope
            tangent_constant += self.integral(x) - derivative*mid
            tangent_slope += derivative
        for intercept, slope in ((-2, 2), (2*q_intercept-4, 4+2*q_slope)):
            f0 = self.integral(intercept + slope*lo)
            f1 = self.integral(intercept + slope*hi)
            derivative = (f1-f0)/(hi-lo)
            tangent_constant -= f0 - derivative*lo
            tangent_slope -= derivative
        linear = p + tangent_constant/2
        quadratic = tangent_slope/2
        values = [z*(linear+quadratic*z) for z in (lo, hi)]
        if quadratic < 0:
            vertex = -linear/(2*quadratic)
            if lo < vertex < hi:
                values.append(vertex*(linear+quadratic*vertex))
        return max(values)

    def bound(self, goal):
        """Partition by exact mass-rate table index, then subdivide beta."""
        min_w = 2 * goal - 3
        seen = 0
        for i, p in enumerate(self.table):
            m0, m1 = Q(i, 2000), Q(i + 1, 2000)
            low = max(min_w, 1 / (1 + m1))
            high = min(Q(1), (2 - min_w) / (1 + 2*m0))
            if low > high:
                continue
            lo, hi = 1/high, 1/low
            crossing = (1+2*m1)/(2-min_w)
            stack = []
            if lo <= crossing:
                stack.append((lo, min(hi, crossing), Q(1), -min_w, 0))
            if hi > crossing:
                stack.append((max(lo, crossing), hi, 2+2*m1, Q(-2), 0))
            while stack:
                lo, hi, qi, qs, depth = stack.pop()
                seen += 1
                if self.strip_upper(lo, hi, p, qi, qs) <= goal:
                    continue
                if depth >= 20 or seen >= 50000:
                    return False, seen, (i, float(1/hi), float(1/lo))
                mid = (lo + hi) / 2
                stack.extend(((lo, mid, qi, qs, depth + 1), (mid, hi, qi, qs, depth + 1)))
        return True, seen, None


def poisson_time(configurations, capacity):
    """Exact forward propagation of visit probabilities at each partial sum."""
    counts = Counter(item for config in configurations for item in config)
    rates = [(size, Q(number, sum(counts.values()))) for size, number in sorted(counts.items())]
    occupied = [Q(0)] * capacity
    occupied[0] = Q(1)
    for gap in range(capacity):
        for size, probability in rates:
            if gap + size >= capacity:
                break
            occupied[gap + size] += occupied[gap] * probability
    return sum(occupied) * len(configurations) / sum(counts.values())


def stress():
    n = 256
    halves = (128, 128)
    almost_one = (255, 1)
    tiny = (240,) + (1,) * 16
    many_tiny = (129,) + (1,) * 127
    geometric = (193, 32, 16, 8, 4, 2, 1)
    scales = [(n-y, y) for y in (1, 2, 4, 8, 16, 32, 64, 127)]
    cases = {
        "two halves": [halves],
        "near-one pair": [almost_one],
        "large plus 16 tiny": [tiny],
        "large plus 127 tiny": [many_tiny],
        "near-one with halves": [almost_one, halves],
        "many tiny with halves": [many_tiny, halves],
        "geometric with halves": [geometric, halves],
        "mixed pair scales": scales,
        "mixed pair scales with halves": scales + [halves] * 5,
    }
    rng = random.Random(20261222)
    for name, configs in cases.items():
        theta = poisson_time(configs, n)
        repeats = 3072 // len(configs)
        items = [x for conf in configs for x in conf] * repeats
        optimum = repeats * len(configs)
        counts = []
        for _ in range(12):
            rng.shuffle(items)
            mass = covered = 0
            for x in items:
                mass += x
                if mass >= n:
                    covered += 1
                    mass = 0
            counts.append(covered)
        threshold = .6 if all(max(c) > n / 2 for c in configs) else .57
        assert 1/theta >= Q(str(threshold))
        print(f"{name}: theta={float(theta):.8f}, Poisson={float(1/theta):.8f}, "
              f"finite mean={sum(counts)/(12*optimum):.6f}, "
              f"range=[{min(counts)/optimum:.6f},{max(counts)/optimum:.6f}], K={optimum}",
              flush=True)


if __name__ == "__main__":
    start = time.monotonic()
    nodes = json.loads((ROOT / "phi_majorant.json").read_text(encoding="utf-8"))["values"]
    d = np.diff(nodes)
    assert len(nodes) == 161 and nodes[0] >= 10**9 and nodes[-1] >= 0
    assert (d <= 0).all() and (np.diff(d) >= 0).all()
    verify_majorant(nodes, passages(800, 100, False))
    bounds = ParameterBounds(nodes, passages(3200, 2000, True))
    print(f"Passage and majorant elapsed {time.monotonic()-start:.1f}s", flush=True)
    all_large = 1 + bounds.integral(Q(2)) / 2
    assert all_large < Q(5, 3)
    print(f"All large {all_large} = {float(all_large):.10f}", flush=True)
    beta, w = Q(3971, 6400), Q(1957, 3840)
    lower = min(bounds.parts(beta, beta, w, w))
    print(f"Rational point lower {float(lower):.10f} at {beta}, {w}", flush=True)
    goal = Q(17487, 10000)
    verified, boxes, stop = bounds.bound(goal)
    print(f"Rational upper {goal} verified={verified} in {boxes} boxes, stop={stop}", flush=True)
    assert verified
    stress()
    print(f"Total elapsed {time.monotonic()-start:.1f}s", flush=True)

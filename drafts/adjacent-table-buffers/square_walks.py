"""Construct and replay adjacent exchanges for squares and near squares.

No graph search. A move is the pair of occupied cells on the starting diagonal.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product


def inverse(moves):
    return [((i, b), (j, a)) for (i, a), (j, b) in reversed(moves)]


def reflect(q, kind):
    """Reverse the labels 1..q in a D or N diagonal using only that block."""
    if q <= 1:
        return []
    if kind == "N":
        exchange = solve("D", q, 0, (1, 1), (q, q))
        return exchange + reflect(q, "D")
    exchange = mapped("N", q-2, 0, (1, 1), (q, q), lambda i, j: (i-1, j-1))
    return exchange + [((i+1, a+1), (j+1, b+1))
                       for (i, a), (j, b) in reflect(q-2, "N")]


def mapped(kind, q, h, x, y, coordinates):
    """Solve in translated or reflected coordinates, return the actual moves."""
    a, b = coordinates(*x), coordinates(*y)
    # Each coordinate transform is a signed permutation plus a translation.
    i, j = coordinates(0, 0)
    u, v = coordinates(1, 0)
    r, s = coordinates(0, 1)

    def original(p, t):
        return ((p-i)*(u-i)+(t-j)*(v-j), (p-i)*(r-i)+(t-j)*(s-j))

    return [(original(*p), original(*t)) for p, t in solve(kind, q, h, a, b)]


def join(x, y, l, a, b, r, h, core, left, right, by_rows=False, reverse=False):
    """Use two shorter intervals and a common interior buffer."""
    def cell(label, pos):
        return (pos, label) if by_rows else (label, pos)

    axis = 0 if by_rows else 1
    if x[axis] > y[axis]:
        x, y = y, x
    p, i = x[::-1] if by_rows else x
    s, j = y[::-1] if by_rows else y
    change = core(cell(r, a), cell(h, b))
    if j < l:
        path = left(x, y)
    elif i > 0:
        path = change + right(x, y) + inverse(change)
    else:
        path = (left(x, cell(h, b))
                + core(cell(r, a), cell(p, b))
                + right(cell(p, a), y)
                + core(cell(s, a), cell(r, b))
                + left(cell(h, i), cell(s, b)))
    if reverse:
        path = inverse(change) + path + change
    return path


@lru_cache(None)
def solve(kind, q, h, x, y):
    if x[0] == y[0] or x[1] == y[1]:
        return []
    if kind == "N":
        if q == 0:
            return [(x, y)]
        return solve("T", q, q, x, y)
    if kind == "C" and q == 1:
        # The end labels cross by alternating with the spare in the first column.
        if x[1] == 2:
            x, y = y, x
        if abs(x[0] - y[0]) == 1:
            return [(x, y)]
        return [((1, 1), y), (x, (1, 2))]
    if kind == "D":
        assert q >= 2
        flip = [((i+1, a+1), (j+1, b+1)) for (i, a), (j, b) in reflect(q-2, "N")]
        return join(x, y, q+1, 1, q, 1, q,
                    lambda a, b: mapped("N", q-2, 0, a, b, lambda i, j: (i-1, j-1)),
                    lambda a, b: solve("C", q-1, 0, a, b),
                    lambda a, b: flip + mapped("C", q-1, 0, a, b, lambda i, j: (q+1-i, j))
                    + inverse(flip), by_rows=True)
    if kind == "C":
        flip = [((i+1, a+1), (j+1, b+1)) for (i, a), (j, b) in reflect(q-2, "N")]
        return join(x, y, q+1, 1, q, q, 1,
                    lambda a, b: mapped("C", q-1, 0, a, b, lambda i, j: (q+1-j, q+1-i)),
                    lambda a, b: flip + mapped("T", q-1, 0, a, b, lambda i, j: (q-i, j-1))
                    + inverse(flip),
                    lambda a, b: mapped("N", q-1, 0, a, b, lambda i, j: (i-1, j-1)),
                    by_rows=True, reverse=True)
    assert kind == "T"
    flip = reflect(q, "D")
    return join(x, y, q+1, 1, q, 1, h,
                lambda a, b: solve("D", q, 0, a, b),
                lambda a, b: mapped("C", q, 0, a, b, lambda i, j: (q+1-i, q+1-j)),
                lambda a, b: flip + mapped("C", q, 0, a, b, lambda i, j: (q+1-i, j))
                + inverse(flip))


def diagonal(kind, q):
    cells = [(i, i) for i in range(1, q+1) for _ in range(2)]
    if kind == "D":
        cells = cells[1:-1]
    if kind == "C":
        cells = cells[1:]
    return cells


def replay(initial, moves, rows, cols):
    table = Counter(initial)
    for (i, a), (j, b) in moves:
        assert i in rows and j in rows and a in cols and b in cols
        assert abs(i-j) == abs(a-b) == 1
        assert table[i, a] > 0 and table[j, b] > 0
        table[i, a] -= 1
        table[j, b] -= 1
        table[i, b] += 1
        table[j, a] += 1
    return +table


def spread(cells, q):
    counts = Counter(cells)
    moves = []
    for i in range(1, q):
        if counts[i, i] and counts[i+1, i+1] and max(counts[i, i], counts[i+1, i+1]) == 2:
            moves.append(((i, i), (i+1, i+1)))
            counts[i, i] -= 1
            counts[i+1, i+1] -= 1
    return moves


def run(limit=5):
    for q in range(1, limit+1):
        count = longest = 0
        for kind in ("D", "C", "N"):
            rows = range(q+2)
            cols = range(int(kind != "N"), q+1+int(kind != "D"))
            cells = diagonal(kind, q)
            assert len(cells) == len(rows)+len(cols)-4
            use = kind
            if kind == "N" and q == 1:
                cells, use = [(1, 1), (0, 1)], "T"
            split = spread(cells, q)
            buffer = replay(cells, split, rows, cols)
            assert all(v == 1 for v in buffer.values())
            if kind != "C" and q > 1:
                inside = range(1, q+1)
                assert replay(cells, reflect(q, kind), inside, inside) == Counter(
                    (i, q+1-j) for i, j in cells)
            for (i, j), (a, b) in product(combinations(rows, 2), combinations(cols, 2)):
                moves = inverse(split) + solve(use, q, 0, (i, a), (j, b)) + split
                actual = replay([*buffer, (i, a), (j, b)], moves, rows, cols)
                assert actual == Counter([*buffer, (i, b), (j, a)])
                count += 1
                longest = max(longest, len(moves))
        print("rows", q+2, "rectangles", count, "longest constructed walk", longest, flush=True)
        solve.cache_clear()


if __name__ == "__main__":
    run()

"""Direct breadth-first checks of the proposed buffers. Python 3, no packages."""
from collections import deque
from itertools import combinations, product


def reachable(rows, n, edges, stock, x, y, i, j):
    """Search nonnegative tables with stock plus two tokens, in row-major order."""
    def table(a, b):
        counts = [0] * (rows * n)
        for r, c in stock + [(x, a), (y, b)]:
            counts[r * n + c] += 1
        return tuple(counts)

    start, goal = table(i, j), table(j, i)
    moves = []
    for r, s in edges:
        for c in range(n - 1):
            a, b = r * n + c, s * n + c
            moves.extend([(a, b+1, a+1, b), (a+1, b, a, b+1)])
    queue = deque([start])
    seen = {start}
    while queue:
        t = queue.popleft()
        if t == goal:
            return True
        for a, b, c, d in moves:
            if t[a] and t[b]:
                u = list(t)
                u[a] -= 1
                u[b] -= 1
                u[c] += 1
                u[d] += 1
                v = tuple(u)
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
    return False


def placements(n):
    if n == 2:
        for i, j in product(range(2), repeat=2):
            yield [(0, i), (1, j)]
    elif n == 3:
        for r in (0, 1):
            yield [(0, 1), (1, 1), (r, 1)]
    else:
        p, q = n//2 - 1, n//2
        fixed = list(product((0, 1), (p, q)))
        rest = [i for i in range(1, n-1) if i not in (p, q)]
        for zero_columns in combinations(rest, n-1-p-2):
            yield fixed + [(int(i not in zero_columns), i) for i in rest]


def check():
    if not __debug__:
        raise RuntimeError("Run without -O so that assertions are active.")
    edges = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5)]
    total = 0
    for n, expected in [(2, 4), (3, 2), (4, 1), (5, 1), (7, 3)]:
        stocks = list(placements(n))
        assert len({tuple(sorted(s)) for s in stocks}) == len(stocks) == expected
        count = 0
        for stock in stocks:
            assert len(stock) == n
            for x, y in combinations(range(6), 2):
                for i, j in combinations(range(n), 2):
                    assert reachable(6, n, edges, stock, x, y, i, j), (stock, x, y, i, j)
                    count += 1
        print("columns", n, "placements", len(stocks), "rectangles", count)
        total += count
    assert total == 1335
    print("double-star rectangles reached", total)

    # Remove one of the four spares. The two leaves are at distance three.
    short = [(0, 1), (1, 1), (0, 2)]
    assert not reachable(6, 4, edges, short, 2, 4, 0, 3)
    print("one spare short: unreachable as expected")

    # A different placement can fail even with the proposed number of units.
    bent = [(0, 1), (1, 1), (2, 1), (2, 2), (2, 3)]
    path = [(0, 1), (1, 2), (2, 3)]
    for x, y in combinations(range(4), 2):
        for i, j in combinations(range(5), 2):
            if not reachable(4, 5, path, bent, x, y, i, j):
                print("failed alternative placement on 4 by 5: rows", x, y, "columns", i, j)
                return
    raise AssertionError("expected a failing rectangle")


if __name__ == "__main__":
    check()

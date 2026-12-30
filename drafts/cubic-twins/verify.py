"""Exact finite checks for the two blocks and examples of their cyclic joins.

Run with Python 3.10+ and assertions enabled. No packages or input files.
"""
from collections import Counter
from itertools import product

if not __debug__:
    raise SystemExit("Run without -O")


def edges(text):
    return {tuple(map(int, e)) for e in text.split()}


base = edges("01 02 03 12 13 24 35 46 47 58 59 67 68 79 89")
ports = {"A": (0, 2), "B": (4, 6)}
cycle = (2, 0, 1, 3, 5, 8, 9, 7, 6, 4)
witness = {
    # Deleted vertices, then one part of the remaining bipartition
    "A": ({0, 4, 5}, {2, 3, 6, 9}),
    "B": ({0, 5}, {1, 4, 6, 9}),
}


def color_partitions(kind):
    """Count independent-block partitions by class count and port equality."""
    left, right = ports[kind]
    graph = base - {ports[kind]}
    earlier = [[u for u, v in graph if v == i] for i in range(10)]
    counts = [[0] * 11 for _ in range(2)]
    a = []

    def visit(k):
        i = len(a)
        if i == 10:
            counts[int(a[left] == a[right])][k] += 1
            return
        for c in range(k + 1):
            if all(a[u] != c for u in earlier[i]):
                a.append(c)
                visit(max(k, c + 1))
                a.pop()

    visit(0)
    return counts


def block_extrema(kind):
    graph = base - {ports[kind]}
    independent = deletions = 0
    for labels in product(range(3), repeat=10):
        # Label 2 marks a deleted vertex.
        size = labels.count(2)
        if all(labels[u] != 2 or labels[v] != 2 for u, v in graph):
            independent = max(independent, size)
        if all(labels[u] == 2 or labels[u] != labels[v] for u, v in graph):
            deletions = max(deletions, 10 - size)
    return independent, 10 - deletions


def check_ring(word):
    n = 10 * len(word)
    graph, chosen, deleted, colors = set(), set(), set(), {}
    for i, kind in enumerate(word):
        first = 10 * i
        p, q = ports[kind]
        graph.update((first + a, first + b) for a, b in base - {(p, q)})
        nxt = (i + 1) % len(word)
        graph.add(tuple(sorted((first + q, 10 * nxt + ports[word[nxt]][0]))))
        chosen.update(first + v for v in (2, 3, 6, 9))
        omit, side = witness[kind]
        deleted.update(first + v for v in omit)
        for v in range(10):
            colors[first + v] = 2 if v in omit else ((v in side) ^ (i % 2))

    assert Counter(v for pair in graph for v in pair) == {v: 3 for v in range(n)}
    assert len(chosen) == 4 * len(word)
    assert all(u not in chosen or v not in chosen for u, v in graph)
    assert all(colors[u] != colors[v] for u, v in graph)
    assert len(deleted) == 2 * len(word) + word.count("A")
    # Recover the Hamilton cycle by retaining the prescribed intra-block edges.
    keep = {tuple(sorted((u, v))) for u, v in zip(cycle, cycle[1:] + cycle[:1])}
    assert ports["A"] in keep and ports["B"] in keep and keep <= base
    adj = [set() for _ in range(n)]
    for u, v in graph:
        if u // 10 != v // 10 or (u % 10, v % 10) in keep:
            adj[u].add(v)
            adj[v].add(u)
    assert all(len(s) == 2 for s in adj)
    seen, queue = {0}, [0]
    while queue:
        for v in adj[queue.pop()] - seen:
            queue.append(v)
            seen.add(v)
    assert len(seen) == n
    return graph


def max_cut(n, graph):
    # Fix vertex n-1 on one side, then enumerate other sides in Gray-code order.
    incident = [0] * n
    for j, (u, v) in enumerate(sorted(graph)):
        incident[u] |= 1 << j
        incident[v] |= 1 << j
    best = crossing = 0
    for i in range(1, 1 << (n - 1)):
        crossing ^= incident[(i & -i).bit_length() - 1]
        best = max(best, crossing.bit_count())
    return best


def evaluate(row, q):
    product_so_far, answer = 1, 0
    for i, count in enumerate(row):
        answer += count * product_so_far
        product_so_far *= q - i
    return answer


def fixed_blocks():
    """Enumerate local cuts/independent sets, then maximize along cyclic joins."""
    blocks = {k: (10, pair, base - {pair}) for k, pair in ports.items()}
    for h, kind in [(3, "T"), (4, "C")]:
        prism = {(j + i, j + (i+1) % h) for j in (0, h) for i in range(h)}
        prism.update((i, h+i) for i in range(1, h))
        assert all((i,i+1) in prism for i in range(2*h-1) if i != h-1)
        assert (h-1, 2*h-1) in prism
        blocks[kind] = (2*h, (0, h), prism)

    cost = {}
    for kind, (n, (u, v), graph) in blocks.items():
        for labels in product((0, 1), repeat=n):
            state = labels[u], labels[v]
            cut = sum(labels[a] != labels[b] for a, b in graph)
            ok = all(labels[a] * labels[b] == 0 for a, b in graph)
            pair = sum(labels) if ok else -10000, cut
            table = cost.setdefault(kind, {})
            table[state] = tuple(map(max, table.get(state, pair), pair))

    def optimize(word, cut):
        def join(a, b):
            return int(a != b) if cut else (-10000 if a*b else 0)
        value = {s: v[cut] for s, v in cost[word[0]].items()}
        for k in word[1:]:
            value = {(a, d): max(value[a, b] + join(b, c) + cost[k][c, d][cut]
                                  for b, c in product((0, 1), repeat=2))
                     for a, d in product((0, 1), repeat=2)}
        return max(v + join(b, a) for (a, b), v in value.items())

    total = 0
    for size in range(2, 7):
        for word in product("ABTC", repeat=size):
            p, s, j, b = [word.count(c) for c in "TCAB"]
            if not (p or s) or p*s or (b+j) % 2:
                continue
            n = sum(blocks[k][0] for k in word)
            a = optimize(word, False)
            deletion = 3*n//2 - optimize(word, True)
            low, high = n-2*a, min(3*n//2-3*a, (n-a)//2)
            assert a == 4*(b+j) + 2*p + 4*s
            assert deletion == low+j and high-low == j+b
            total += 1
    print("Additional ring words with fixed blocks", total)


if __name__ == "__main__":
    diff, same = color_partitions("A")
    assert [diff, same] == color_partitions("B")
    print("Different port colors", diff)
    print("Equal port colors    ", same)
    # Ten evaluations suffice for the contracted polynomial of degree at most 9.
    for q in range(1, 11):
        r = q - 2
        expected = q * (r + 1) * r**2 * (r**2 + 1) * (r**3 + 2*r**2 + 2*r - 1)
        assert evaluate(same, q) == expected
    for kind, cost in [("A", 3), ("B", 2)]:
        assert block_extrema(kind) == (4, cost)
    for k in (2, 4, 6, 8):
        for word in product("AB", repeat=k):
            graph = check_ring(word)
            if k == 2:
                cut = max_cut(20, graph)
                assert cut == 26 - word.count("A")
                print("".join(word), "maximum cut", cut)
        print("Ring length", k, "words", 2**k)
    fixed_blocks()

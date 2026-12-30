"""Finite checks for the candidate proof in proof.md. Standard library only."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, permutations
from math import comb


def certificate(m, n, degree):
    """Seek an integer functional taking value 1 on every buffered V minus U.

    It must be constant on connected components of actual tables. This direct
    linear-algebra check does not project to a path or assume the lower bound.
    """
    component = {}

    def label(start):
        if start not in component:
            number = len(component)
            component[start] = number
            todo = [start]
            while todo:
                a = todo.pop()
                for p, q in combinations(range(len(a)), 2):
                    i, j = divmod(a[p], n)
                    k, l = divmod(a[q], n)
                    if k != i+1 or abs(j-l) != 1:
                        continue
                    b = list(a)
                    b[p], b[q] = i*n+l, k*n+j
                    b = tuple(sorted(b))
                    if b not in component:
                        component[b] = number
                        todo.append(b)
        return component[start]

    edges = defaultdict(list)
    for s in combinations_with_replacement(range(m*n), degree):
        a = label((0, *s, m*n-1))
        b = label(tuple(sorted((*s, n-1, (m-1)*n))))
        if a == b:
            return None
        edges[a].append((b, 1))
        edges[b].append((a, -1))
    potential = {}
    for start in edges:
        if start not in potential:
            potential[start] = 0
            todo = [start]
            while todo:
                a = todo.pop()
                for b, delta in edges[a]:
                    value = potential[a] + delta
                    if b not in potential:
                        potential[b] = value
                        todo.append(b)
                    elif potential[b] != value:
                        return None
    total = sum(map(len, edges.values()))//2
    assert total == comb(m*n + degree - 1, degree)
    return total, len(component)


def stock(n):
    # Rows 0 and 1 are the adjacent centers. All columns are zero-based.
    a, b = n//2-1, n//2
    size = n-1-a
    cells = [(i, j) for i in (0, 1) for j in (a, b)]
    extra = [j for j in range(1, n-1) if j not in (a, b)]
    cells.extend((int(k >= size-2), j) for k, j in enumerate(extra))
    assert len(set(cells)) == len(cells) == n
    return cells


def route(n, home, items):
    """Return a canonical table by actual legal moves, including redistribution."""
    a, b = n//2-1, n//2
    col = [[] for _ in range(n)]
    for x, i in stock(n) + list(items):
        col[i].append(x)
    moves = 0

    def swap(i, x, j, y):
        nonlocal moves
        assert abs(j-i) == 1 and (home.get(x) == y or home.get(y) == x or {x,y} == {0,1})
        col[i].remove(x)
        col[j].remove(y)
        col[i].append(y)
        col[j].append(x)
        moves += 1

    def arrange(wanted=(), label=0):
        # Adjacent swaps sort the expanded slots. A swap inside a column is free.
        slots = [j for j, s in enumerate(col) for x in s if x in (0,1)]
        assert set(range(1, n-1)).issubset(slots)
        bits = [x for s in col for x in s if x in (0,1)]
        target = [None]*len(slots)
        for j in wanted:
            target[slots.index(j)] = label
        zeros = bits.count(0)-target.count(0)
        assert 0 <= zeros <= target.count(None)
        for i, x in enumerate(target):
            if x is None:
                target[i] = int(zeros == 0)
                zeros -= int(zeros > 0)
        for i, x in enumerate(target):
            j = bits.index(x, i)
            while j > i:
                if slots[j-1] != slots[j]:
                    swap(slots[j-1], bits[j-1], slots[j], bits[j])
                bits[j-1], bits[j] = bits[j], bits[j-1]
                j -= 1
        assert bits == target

    leaves = sorted((x,i) for x,i in items if x in home)
    seats = [(a,b)[home[x]] for x,i in leaves]
    if len(set(seats)) < len(seats):
        seats = [a,b] if leaves[0][1] < leaves[1][1] else [b,a]
    for (x,i), j in zip(leaves, seats):
        step = 1 if i < j else -1
        walk = range(i+step, j+step, step)
        arrange(walk, home[x])
        for k in walk:
            swap(k-step, x, k, home[x])
    if seats == [b,a] and home[leaves[0][0]] == home[leaves[1][0]]:
        (x,_),(y,_) = leaves
        arrange([a], home[x])
        swap(b, x, a, home[x])
        swap(a, y, b, home[x])
    arrange()
    return tuple(tuple(sorted(s)) for s in col), moves


def check_routes(n):
    home = {2:0, 3:0, 4:1, 5:1}
    total = longest = 0
    for x,y in combinations(range(6), 2):
        for i,j in combinations(range(n), 2):
            u,p = route(n, home, [(x,i),(y,j)])
            v,q = route(n, home, [(x,j),(y,i)])
            assert u == v, (n, x, y, i, j)
            total += 1
            longest = max(longest, p+q)
    return total, longest


def three_rows(n, c):
    def add(base, pair):
        table = list(base)
        for x in pair:
            table[x] += 1
        return table

    # Each non-middle token walks along an interval of middle-row tokens.
    buffer = [0]*(3*n)
    buffer[c] = 1
    buffer[n+1:2*n-1] = [1]*(n-2)
    for i,j in permutations(range(n),2):
        for r,s in ((0,1),(1,2),(0,2)):
            a = list(add(buffer,(r*n+i,s*n+j)))
            def walk(row, x, y):
                step = 1 if x < y else -1
                for k in range(x,y,step):
                    assert a[row*n+k] and a[n+k+step]
                    a[row*n+k] -= 1
                    a[n+k+step] -= 1
                    a[row*n+k+step] += 1
                    a[n+k] += 1
            if r == 0 and s == 2:
                walk(2,j,c)
                walk(0,c,j)
                walk(0,i,c)
                walk(2,c,i)
            elif r == 0:
                walk(0,i,j)
            else:
                walk(2,j,i)
            assert a == add(buffer,(s*n+i,r*n+j))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError('Run without -O so that assertions are active.')
    for n in range(3, 21):
        for c in range(1, n-1):
            three_rows(n, c)
    print("three rows, all internal pivots and ordered endpoints, n=3..20")
    for m,n in ((2,4),(3,3),(3,4),(3,5),(4,4),(4,5),(5,5)):
        number = states = 0
        for d in range(m+n-4):
            terms, visits = certificate(m,n,d)
            number += terms
            states += visits
        print("corner", m, n, "monomials", number, "tables", states, flush=True)
        if m*n <= 16:
            assert certificate(m,n,m+n-4) is None
            print('  no such integer functional at degree', m+n-4)
    counts = [check_routes(n) for n in range(4,21)]
    print("six-vertex double star, n=4..20", sum(x for x,_ in counts), "rectangles",
          "max adjacent swaps", max(y for _,y in counts))

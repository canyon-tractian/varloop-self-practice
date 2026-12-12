import random
import itertools

SPEC = '''
count_linear_extensions_of_poset_with_bounded_width(n, covers, w)

Given a poset on elements 0, 1, ..., n-1 represented by cover relations, count linear extensions that respect the bounded-width rule.

Arguments:
- n: nonnegative integer, the number of elements.
- covers: list of tuples (u, v) meaning u immediately precedes v in the poset. These are cover relations, not necessarily all comparable pairs.
- w: nonnegative integer width limit.

Definitions:
- A linear extension is a permutation pi of range(n) such that if u immediately precedes v in covers, then position(u) < position(v).
- For a prefix S of placed elements, the minimal elements of the remaining poset are {x not in S : every predecessor of x is in S}. The width of the prefix is the number of such minimal elements.
- The bounded-width rule requires that every prefix, including the empty prefix and the full prefix, has width at most w.

Return value:
- The number of linear extensions satisfying the bounded-width rule, as a Python int.

Input size limits:
- 0 <= n <= 18.
- 0 <= w <= n.
- covers are valid cover relations of an acyclic poset.
- The largest tests use n = 18 with w = 6, 7, or 8. A correct solution must handle all three in about a second.

Worked example:
count_linear_extensions_of_poset_with_bounded_width(3, [(0, 2)], 2) == 3
count_linear_extensions_of_poset_with_bounded_width(3, [(0, 2)], 1) == 0
'''

ENTRY = "count_linear_extensions_of_poset_with_bounded_width"

def brute(n, covers, w):
    preds = [set() for _ in range(n)]
    for u, v in covers:
        preds[v].add(u)

    count = 0
    for perm in itertools.permutations(range(n)):
        pos = [0] * n
        for i, x in enumerate(perm):
            pos[x] = i

        ok = True
        for u, v in covers:
            if pos[u] >= pos[v]:
                ok = False
                break
        if not ok:
            continue

        placed = set()
        valid = True
        for k in range(n + 1):
            if k > 0:
                placed.add(perm[k - 1])
            minimal = []
            for x in range(n):
                if x in placed:
                    continue
                if all(p in placed for p in preds[x]):
                    minimal.append(x)
            if len(minimal) > w:
                valid = False
                break

        if valid:
            count += 1
    return count

def gen_small(rng):
    return [
        (0, [], 0),
        (1, [], 0),
        (1, [], 1),
        (2, [(0, 1)], 1),
        (2, [(0, 1)], 0),
        (2, [], 2),
        (2, [], 1),
        (3, [(0, 1), (1, 2)], 1),
        (3, [(0, 1), (1, 2)], 2),
        (3, [], 3),
        (3, [], 2),
        (3, [(0, 2)], 2),
        (3, [(0, 2)], 1),
        (4, [(0, 2), (1, 2)], 3),
        (4, [(0, 2), (1, 2)], 2),
        (4, [(0, 1), (0, 2), (1, 3), (2, 3)], 2),
        (4, [(0, 1), (0, 2), (1, 3), (2, 3)], 3),
        (4, [(0, 1), (0, 2), (1, 3), (2, 3)], 1),
        (5, [(0, 3), (1, 3), (2, 3)], 4),
        (5, [(0, 3), (1, 3), (2, 3)], 3),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], 1),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], 2),
        (5, [], 5),
        (5, [], 4),
        (5, [(0, 2), (1, 2), (2, 4)], 3),
        (5, [(0, 2), (1, 2), (2, 4)], 2),
        (5, [(0, 2), (1, 2), (2, 4)], 1),
        (5, [(0, 2), (1, 2), (2, 3), (3, 4)], 3),
        (5, [(0, 2), (1, 2), (2, 3), (3, 4)], 2),
        (5, [(0, 2), (1, 2), (2, 3), (3, 4)], 1),
    ]

def gen_large(rng):
    n = 18
    covers = []
    for a in range(6):
        for b in range(6, 12):
            covers.append((a, b))
    for b in range(6, 12):
        for c in range(12, 18):
            covers.append((b, c))
    return [
        (n, covers, 6),
        (n, covers, 7),
        (n, covers, 8),
    ]

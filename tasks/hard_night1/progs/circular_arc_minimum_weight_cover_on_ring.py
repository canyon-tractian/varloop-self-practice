import random

SPEC = '''
Task: circular_arc_minimum_weight_cover_on_ring(n, arcs)

Integer points 0, 1, ..., n-1 lie on a circle of length n, in clockwise order. An arc is a triple (s, e, w). It covers the integer points s, s+1, ..., e in clockwise order modulo n, inclusive. If s == e, the arc covers only point s. If e == (s - 1) mod n, the arc covers all n points. Weights are nonnegative integers.

Return the minimum total weight of a subset of arcs whose union covers every integer point 0, ..., n-1, or -1 if no such subset exists.

Input limits: 1 <= n <= 1500; 0 <= len(arcs) <= 250; 0 <= s, e < n; 0 <= w <= 10^9. Arcs may repeat. The largest inputs must be solved in about a second.

Worked example: circular_arc_minimum_weight_cover_on_ring(4, [(0, 1, 2), (2, 3, 3), (0, 3, 10)]) returns 5, because the first two arcs cover all points with total weight 5.
'''

ENTRY = "circular_arc_minimum_weight_cover_on_ring"


def brute(n, arcs):
    m = len(arcs)
    best = None
    for mask in range(1, 1 << m):
        total = 0
        covered = [False] * n
        for i in range(m):
            if (mask >> i) & 1:
                s, e, w = arcs[i]
                total += w
                length = (e - s) % n + 1
                for k in range(length):
                    covered[(s + k) % n] = True
        if all(covered):
            if best is None or total < best:
                best = total
    return -1 if best is None else best


def gen_small(rng):
    return [
        (1, []),
        (1, [(0, 0, 7)]),
        (2, []),
        (2, [(0, 0, 3)]),
        (2, [(0, 1, 4)]),
        (2, [(1, 0, 9)]),
        (3, []),
        (3, [(0, 1, 2)]),
        (3, [(0, 2, 5)]),
        (3, [(0, 1, 2), (1, 2, 3)]),
        (4, [(0, 1, 1), (2, 3, 2)]),
        (4, [(0, 1, 5), (2, 3, 1)]),
        (4, [(0, 3, 100), (0, 1, 1), (2, 3, 1)]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1)]),
        (5, [(0, 2, 4), (2, 4, 3), (4, 0, 2)]),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 0, 1)]),
        (6, [(0, 5, 100), (0, 2, 1), (3, 5, 1)]),
        (6, [(0, 2, 1), (3, 5, 1)]),
        (6, [(0, 2, 1), (2, 5, 1)]),
        (6, [(0, 2, 1), (3, 4, 1)]),
        (7, [(0, 6, 50), (0, 3, 10), (4, 6, 10)]),
        (7, [(0, 2, 1), (3, 5, 1), (6, 1, 1)]),
        (8, [(0, 7, 1000), (0, 3, 2), (4, 7, 2)]),
        (8, [(0, 3, 1), (4, 7, 1)]),
        (8, [(0, 3, 1), (3, 7, 1)]),
        (8, [(0, 3, 1), (4, 6, 1)]),
        (5, [(0, 4, 1), (0, 2, 10), (3, 4, 10)]),
        (5, [(0, 4, 1), (0, 4, 2)]),
        (5, [(0, 4, 5), (1, 0, 5)]),
        (4, [(0, 0, 0), (1, 1, 0), (2, 2, 0), (3, 3, 0)]),
        (3, [(0, 0, 0), (1, 1, 0), (2, 2, 0)]),
        (6, [(0, 5, 0)]),
    ]


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 1500
        arcs = []
        for _ in range(250):
            s = rng.randrange(n)
            e = rng.randrange(n)
            w = rng.randint(0, 100)
            arcs.append((s, e, w))
        out.append((n, arcs))
    return out

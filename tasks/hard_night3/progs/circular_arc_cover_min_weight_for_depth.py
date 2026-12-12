SPEC = '''
circular_arc_cover_min_weight_for_depth(n, arcs, d)

A circle has n labeled points 0, 1, ..., n-1 in clockwise order. An arc (s, e, w) covers the clockwise inclusive set {s, s+1, ..., e} modulo n; its length is (e - s) % n + 1. Each arc may be used at most once and has positive integer weight w. Choose a subset of arcs so that every point is covered at least d times. Return the minimum total weight of chosen arcs, or -1 if no subset achieves depth d.

Input limits: 1 <= n <= 100000, 0 <= len(arcs) <= 100000, 1 <= d <= 5, and 1 <= w <= 10^9. The solution must handle the largest inputs in about one second.

Worked example: circular_arc_cover_min_weight_for_depth(5, [(0, 2, 4), (2, 4, 3), (4, 1, 5)], 1) returns 7, by choosing arcs (0, 2, 4) and (2, 4, 3).
'''

ENTRY = "circular_arc_cover_min_weight_for_depth"

def brute(n, arcs, d):
    m = len(arcs)
    best = None
    for mask in range(1, 1 << m):
        counts = [0] * n
        weight = 0
        for i in range(m):
            if (mask >> i) & 1:
                s, e, w = arcs[i]
                weight += w
                length = (e - s) % n + 1
                for j in range(length):
                    counts[(s + j) % n] += 1
        if all(c >= d for c in counts):
            if best is None or weight < best:
                best = weight
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        (1, [], 1),
        (1, [(0, 0, 5)], 1),
        (1, [(0, 0, 5)], 2),
        (2, [(0, 1, 3)], 1),
        (2, [(0, 0, 2), (1, 1, 4)], 1),
        (2, [(0, 0, 2), (1, 1, 4)], 2),
        (3, [(0, 1, 1), (1, 2, 2), (2, 0, 3)], 1),
        (4, [(0, 3, 5), (0, 3, 5)], 1),
        (3, [(0, 2, 4), (0, 2, 7)], 2),
        (5, [(0, 2, 4), (2, 4, 3), (4, 1, 5)], 1),
        (4, [(0, 1, 2), (2, 3, 2), (0, 3, 9)], 1),
        (5, [(0, 4, 10), (0, 2, 1), (2, 4, 1)], 1),
        (6, [(0, 5, 8), (0, 2, 1), (3, 5, 1)], 1),
        (4, [(0, 0, 1), (1, 1, 1), (2, 2, 1), (3, 3, 1)], 2),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 0, 1)], 1),
    ]
    while len(cases) < 28:
        n = rng.randint(1, 6)
        m = rng.randint(0, 7)
        d = rng.randint(1, 2)
        arcs = []
        for _ in range(m):
            s = rng.randint(0, n - 1)
            e = rng.randint(0, n - 1)
            w = rng.randint(1, 6)
            arcs.append((s, e, w))
        cases.append((n, arcs, d))
    return cases

def gen_large(rng):
    n = 100000
    arcs_all = [(0, n - 1, rng.randint(1, 1000000)) for _ in range(100000)]
    arcs_half = [(0, n // 2 - 1, rng.randint(1, 1000000)) for _ in range(100000)]
    arcs_sorted = [(0, n - 1, i + 1) for i in range(100000)]
    return [
        (n, arcs_all, 3),
        (n, arcs_half, 1),
        (n, arcs_sorted, 5),
    ]

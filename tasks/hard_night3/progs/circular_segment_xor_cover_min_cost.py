SPEC = '''
circular_segment_xor_cover_min_cost(n, marked, forced)

You are given a circle of n positions labeled 0, 1, ..., n-1. The marked list contains unique positions that must be covered. A circular interval is specified by a start position s and an end position e, both in [0, n-1], and covers the inclusive forward arc from s through s+1, ..., e modulo n. If s == e, the interval covers only position s.

The cost of an interval is s XOR e.

The forced list contains pairs (i, j) of marked positions. For a valid interval, every forced pair (i, j) must appear in forward order: i occurs before j in the interval's forward traversal. Pairs have i != j.

Return the minimum cost of a circular interval that covers every marked position and satisfies every forced pair. Return -1 if no such interval exists.

Input limits: 1 <= n <= 3400; marked is a subset of [0, n-1]; forced has at most 64 pairs; all forced endpoints are marked. The solution must handle the largest inputs in about one second.

Worked example:
circular_segment_xor_cover_min_cost(5, [0, 1, 2], [(0, 2)]) == 1
The interval from 3 forward through 4, 0, 1, 2 covers 0, 1, 2 and has 0 before 2; its cost is 3 XOR 2 == 1.
'''

ENTRY = "circular_segment_xor_cover_min_cost"


def brute(n, marked, forced):
    marked_set = set(marked)

    def in_interval(p, s, e):
        span = (e - s) % n
        return (p - s) % n <= span

    def before(i, j, s, n):
        return (i - s) % n < (j - s) % n

    best = None
    for s in range(n):
        for e in range(n):
            if not all(in_interval(p, s, e) for p in marked_set):
                continue
            ok = True
            for i, j in forced:
                if not before(i, j, s, n):
                    ok = False
                    break
            if not ok:
                continue
            cost = s ^ e
            if best is None or cost < best:
                best = cost
    return -1 if best is None else best


def gen_small(rng):
    return [
        (1, [], []),
        (1, [0], []),
        (2, [], []),
        (2, [0], []),
        (2, [0, 1], []),
        (3, [0, 1], []),
        (3, [0, 2], []),
        (4, [0, 1, 2, 3], []),
        (4, [0, 2], []),
        (5, [0, 1, 2, 3, 4], []),
        (5, [0, 2, 4], []),
        (5, [1, 3], []),
        (6, [0, 1, 2, 3, 4, 5], []),
        (6, [0, 3], []),
        (7, [0, 3, 6], []),
        (7, [1, 2, 3, 4, 5], []),
        (4, [0, 1, 2, 3], [(0, 1)]),
        (4, [0, 1, 2, 3], [(0, 2), (1, 3)]),
        (4, [0, 1, 2, 3], [(0, 1), (1, 0)]),
        (5, [0, 1, 2, 3, 4], [(0, 4)]),
        (5, [0, 1, 2, 3, 4], [(4, 0)]),
        (5, [0, 1, 2], [(0, 2)]),
        (5, [0, 1, 2], [(2, 0)]),
        (6, [0, 2, 4], [(0, 4)]),
        (6, [0, 2, 4], [(4, 0)]),
        (8, [0, 4], [(0, 4)]),
        (8, [0, 4], [(4, 0)]),
        (3, [0, 1, 2], [(0, 1), (1, 2)]),
        (3, [0, 1, 2], [(0, 2), (2, 0)]),
        (9, [0, 1, 2, 3, 4, 5, 6, 7, 8], [(0, 8)]),
        (9, [0, 1, 2, 3, 4, 5, 6, 7, 8], [(8, 0)]),
    ]


def gen_large(rng):
    return [
        (3000, list(range(3000)), [(0, 2999)]),
        (3200, list(range(0, 3200, 2)), [(0, 3198)]),
        (3400, list(range(1, 3400, 2)), [(1, 3399)]),
    ]

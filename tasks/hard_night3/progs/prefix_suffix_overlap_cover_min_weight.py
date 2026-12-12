import random

SPEC = '''
prefix_suffix_overlap_cover_min_weight(n, p, s, queries)

Given n (1 <= n <= 1500), p and s are lists of length n with nonnegative integer costs, and queries is a list of q (0 <= q <= 1500) inclusive 0-based intervals [l, r] with 0 <= l <= r < n.

A prefix ending at i (0 <= i < n) covers indices 0..i and costs p[i]. A suffix starting at j (0 <= j < n) covers indices j..n-1 and costs s[j].

One may choose a prefix end P in [-1, n-1] and a suffix start S in [0, n] with P < S. The covered set is indices 0..P if P >= 0, union indices S..n-1 if S < n. The uncovered gap is indices P+1..S-1; it is empty when S = P + 1. P = -1 means no prefix is chosen and S = n means no suffix is chosen, with cost 0 for the absent side.

A query [l, r] is covered iff it does not intersect the gap, equivalently r <= P or l >= S. Return the minimum total cost of a valid choice. If queries is empty, return 0. If no choice covers all queries, return -1.

Limits: n <= 1500, q <= 1500, costs are nonnegative integers up to 10^9. The solution must handle the largest sizes in about a second.

Worked example:
n = 5
p = [10, 2, 3, 4, 5]
s = [9, 8, 7, 6, 1]
queries = [[0, 4]]
The only possible gap is empty, so S = P + 1 or one side may be absent. The minimum cost is 5, achieved by choosing P = 4 and S = 5 (prefix ending at 4 covers all indices).
'''

ENTRY = "prefix_suffix_overlap_cover_min_weight"

def brute(n, p, s, queries):
    best = None
    for P in range(-1, n):
        for S in range(0, n + 1):
            if not (P < S):
                continue
            ok = True
            for l, r in queries:
                if not (r <= P or l >= S):
                    ok = False
                    break
            if not ok:
                continue
            cost = 0
            if P >= 0:
                cost += p[P]
            if S < n:
                cost += s[S]
            if best is None or cost < best:
                best = cost
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        (1, [7], [3], []),
        (1, [7], [3], [[0, 0]]),
        (2, [5, 1], [4, 2], [[0, 1]]),
        (2, [5, 1], [4, 2], [[0, 0], [1, 1]]),
        (3, [1, 1, 1], [1, 1, 1], [[0, 2]]),
        (3, [9, 8, 7], [6, 5, 4], [[0, 0], [2, 2]]),
        (4, [2, 2, 2, 2], [2, 2, 2, 2], [[1, 2]]),
        (5, [10, 2, 3, 4, 5], [9, 8, 7, 6, 1], [[0, 4]]),
        (5, [1, 100, 1, 100, 1], [100, 1, 100, 1, 100], [[0, 4], [1, 3]]),
        (6, [0, 5, 0, 5, 0, 5], [5, 0, 5, 0, 5, 0], [[0, 5]]),
        (7, [3, 1, 4, 1, 5, 9, 2], [6, 5, 3, 5, 8, 9, 7], [[2, 4], [0, 6]]),
        (2, [0, 0], [0, 0], [[0, 1]]),
        (3, [100, 0, 100], [0, 100, 0], [[0, 2]]),
        (4, [4, 3, 2, 1], [1, 2, 3, 4], [[0, 3]]),
        (5, [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [[0, 1], [3, 4]]),
        (6, [2, 1, 2, 1, 2, 1], [1, 2, 1, 2, 1, 2], [[0, 5]]),
        (7, [7, 6, 5, 4, 3, 2, 1], [1, 2, 3, 4, 5, 6, 7], [[0, 6], [2, 4]]),
        (3, [5, 5, 5], [5, 5, 5], [[0, 0], [1, 1], [2, 2]]),
        (4, [8, 7, 6, 5], [5, 6, 7, 8], [[0, 2], [1, 3]]),
        (5, [3, 3, 3, 3, 3], [3, 3, 3, 3, 3], [[0, 4], [1, 3]]),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 7)
        p = [rng.randint(0, 5) for _ in range(n)]
        s = [rng.randint(0, 5) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append([l, r])
        cases.append((n, p, s, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1500
        p = [rng.randint(0, 1000) for _ in range(n)]
        s = [rng.randint(0, 1000) for _ in range(n)]
        q = 1500
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append([l, r])
        cases.append((n, p, s, queries))
    return cases

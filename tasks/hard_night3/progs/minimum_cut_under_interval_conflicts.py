import random

SPEC = '''
minimum_cut_under_interval_conflicts(n, weights, intervals)

You are given n+1 vertices on a line, labeled 0, 1, ..., n.
For each i in 1..n, edge i connects vertex i-1 to vertex i and has positive integer weight weights[i-1].
Cutting edge i is a cut segment between adjacent vertices; cut segments on different edges are automatically disjoint.

A conflict interval [l, r], where 0 <= l < r <= n, is covered by edge i iff l < i <= r.
You must choose a set of edges so that every conflict interval is covered by at least one chosen edge.
Return the minimum possible sum of the weights of the chosen edges.

Rules:
- weights has length n and every weight is a positive integer.
- intervals is a list of [l, r] pairs with 0 <= l < r <= n.
- The answer is always finite.
- Input limits: 0 <= n <= 2000, 0 <= len(intervals) <= 2000, weights <= 10^9.
- The solution must handle the largest inputs in about one second.

Worked example:
minimum_cut_under_interval_conflicts(3, [5, 1, 4], [[0, 2], [1, 3]])
returns 1, because edge 2 covers both [0, 2] and [1, 3].
'''

ENTRY = "minimum_cut_under_interval_conflicts"


def brute(n, weights, intervals):
    best = None
    for mask in range(1, 1 << n):
        chosen = [i + 1 for i in range(n) if (mask >> i) & 1]
        ok = True
        for l, r in intervals:
            if not any(l < i <= r for i in chosen):
                ok = False
                break
        if ok:
            total = sum(weights[i - 1] for i in chosen)
            if best is None or total < best:
                best = total
    if intervals:
        return best
    return 0


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [7], [[0, 1]]),
        (2, [3, 4], [[0, 2]]),
        (2, [3, 4], [[0, 1], [1, 2]]),
        (2, [5, 5], [[0, 2]]),
        (2, [10 ** 9, 10 ** 9], [[0, 2]]),
        (3, [1, 2, 3], []),
        (4, [1, 2, 3, 4], [[0, 4], [1, 3]]),
        (3, [2, 2, 2], [[0, 3]]),
        (5, [1, 5, 1, 5, 1], [[0, 5]]),
        (3, [9, 1, 9], [[0, 1], [2, 3]]),
        (4, [4, 3, 2, 1], [[0, 2], [2, 4]]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        weights = [rng.randint(1, 9) for _ in range(n)]
        intervals = []
        for _ in range(rng.randint(0, 3)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l + 1, n)
            intervals.append([l, r])
        cases.append((n, weights, intervals))
    return cases[:30]


def gen_large(rng):
    cases = []
    for kind in range(3):
        n = 2000
        weights = [rng.randint(1, 10 ** 9) for _ in range(n)]
        intervals = []
        if kind == 0:
            for _ in range(2000):
                l = rng.randint(0, n - 1)
                r = rng.randint(l + 1, n)
                intervals.append([l, r])
        elif kind == 1:
            for i in range(0, n - 1, 2):
                intervals.append([i, i + 2])
            while len(intervals) < 2000:
                l = rng.randint(0, n - 1)
                r = rng.randint(l + 1, n)
                intervals.append([l, r])
        else:
            intervals.append([0, n])
            for i in range(1, 1000):
                intervals.append([i, n - i])
            while len(intervals) < 2000:
                l = rng.randint(0, n - 1)
                r = rng.randint(l + 1, n)
                intervals.append([l, r])
        cases.append((n, weights, intervals))
    return cases

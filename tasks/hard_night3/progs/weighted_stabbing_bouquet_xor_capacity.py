import random
import itertools

SPEC = '''
Weighted stabbing bouquet under xor-slot capacity constraints.

Input:
- intervals: list of [l, r] with 0 <= l <= r <= 10^9. The intervals are nested: for any two intervals, one contains the other.
- points: list of [x, label, cost] with 0 <= x <= 10^9, 0 <= label < K, cost a positive integer.
- caps: list of K nonnegative integers, the maximum number of chosen points allowed per label.

Choose a subset S of points such that:
1. Every interval [l, r] contains at least one chosen point x, i.e. l <= x <= r.
2. For every label v, the number of chosen points with label v is at most caps[v].

Minimize the sum of the costs of chosen points. Return that minimum cost, or -1 if no subset exists.

Limits: len(intervals) <= 2000, len(points) <= 4001, K <= 3, caps[v] <= 3, coordinates <= 10^9, costs <= 10^6. The largest inputs must be handled in about a second.

Worked example:
intervals = [[1, 10], [3, 8]]
points = [[2, 0, 4], [5, 1, 1], [9, 0, 3]]
caps = [1, 1]
The point at x=5 stabs both intervals and has cost 1; its label 1 has capacity 1. Return 1.
'''

ENTRY = "weighted_stabbing_bouquet_xor_capacity"

def brute(intervals, points, caps):
    if not intervals:
        return 0
    K = len(caps)
    n = len(points)
    best = None
    for mask in range(1, 1 << n):
        chosen = [points[i] for i in range(n) if (mask >> i) & 1]
        counts = [0] * K
        ok = True
        for p in chosen:
            lab = p[1]
            counts[lab] += 1
            if counts[lab] > caps[lab]:
                ok = False
                break
        if not ok:
            continue
        cost = 0
        for p in chosen:
            cost += p[2]
        for l, r in intervals:
            if not any(p[0] >= l and p[0] <= r for p in chosen):
                ok = False
                break
        if not ok:
            continue
        if best is None or cost < best:
            best = cost
    return -1 if best is None else best

def gen_small(rng):
    tuples = [
        ([], [], []),
        ([], [(5, 0, 10)], [1]),
        ([(1, 10)], [], [1]),
        ([(1, 10)], [(5, 0, 7)], [1]),
        ([(1, 10)], [(5, 0, 7), (6, 0, 8)], [1]),
        ([(1, 10)], [(5, 0, 7), (6, 0, 8)], [0]),
        ([(1, 10), (2, 3)], [(2, 0, 5), (4, 1, 6)], [1, 1]),
        ([(1, 10), (2, 3)], [(2, 0, 5), (4, 1, 6)], [0, 1]),
        ([(0, 100), (10, 90), (20, 80)], [(50, 0, 3), (5, 1, 1)], [1, 1]),
        ([(1, 10)], [(5, 0, 5), (6, 1, 5)], [1, 1]),
        ([(0, 0)], [(0, 0, 100)], [1]),
        ([(10 ** 9, 10 ** 9 + 5)], [(10 ** 9 + 2, 0, 9)], [1]),
        ([(0, 100), (10, 90)], [(10, 0, 4), (90, 1, 4), (50, 2, 2)], [1, 1, 1]),
        ([(0, 100), (10, 90)], [(10, 0, 4), (90, 1, 4)], [1, 1]),
        ([(0, 100), (10, 90)], [(5, 0, 1), (95, 1, 1)], [1, 1]),
        ([(0, 100), (10, 90), (20, 80)], [(20, 0, 2), (80, 1, 2), (50, 2, 3)], [1, 1, 1]),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 4)
        K = rng.randint(1, 3)
        caps = [rng.randint(0, 2) for _ in range(K)]
        intervals = []
        l = 0
        r = rng.randint(30, 80)
        for _ in range(n):
            intervals.append([l, r])
            l += rng.randint(1, 10)
            r -= rng.randint(1, 10)
            if l > r:
                intervals.pop()
                break
        if not intervals:
            continue
        points = []
        for _ in range(rng.randint(0, 8)):
            points.append([rng.randint(0, 100), rng.randint(0, K - 1), rng.randint(1, 30)])
        tuples.append((intervals, points, caps))
    return tuples

def gen_large(rng):
    out = []
    for n in (1200, 1500, 2000):
        N = 2 * n
        intervals = [[i, N - i] for i in range(n)]
        K = 3
        caps = [2, 2, 2]
        points = []
        for x in range(N + 1):
            if x == n:
                points.append([x, 0, 1])
            else:
                points.append([x, rng.randint(0, K - 1), rng.randint(2, 1000)])
        out.append((intervals, points, caps))
    return out

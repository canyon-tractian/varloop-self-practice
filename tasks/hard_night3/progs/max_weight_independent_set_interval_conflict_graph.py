import random
import itertools

SPEC = '''
max_weight_independent_set_interval_conflict_graph(intervals, weights)

Given n intervals and n integer vertex weights, build a conflict graph on vertices 0..n-1.
Two vertices i and j conflict iff their intervals overlap with positive length:
max(l_i, l_j) < min(r_i, r_j).
Touching endpoints (r_i == l_j or r_j == l_i) do NOT conflict.
An independent set is a set of pairwise non-conflicting intervals.
Return the maximum possible sum of weights of an independent set.
The empty set is always allowed, so the answer is at least 0 even if some weights are negative.

Function signature:
max_weight_independent_set_interval_conflict_graph(intervals, weights)

Arguments:
- intervals: list of n tuples (l, r), with 0 <= l < r <= 10**9.
- weights: list of n integers, each between -10**9 and 10**9.

Return value:
- one integer: the maximum total weight of a pairwise non-overlapping interval set.

Input size limits:
- 0 <= n <= 200000.
- Coordinates and weights as above.
- The solution must handle n = 200000 in about one second.

Worked example:
intervals = [(1, 4), (2, 5), (4, 7), (5, 8)]
weights = [5, 6, 8, 7]
The maximum independent-set weight is 13, achieved by {0, 2} or {1, 3}.
'''

ENTRY = "max_weight_independent_set_interval_conflict_graph"


def brute(intervals, weights):
    n = len(intervals)
    best = 0
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            ok = True
            total = 0
            for a in range(len(idxs)):
                i = idxs[a]
                li, ri = intervals[i]
                for b in range(a + 1, len(idxs)):
                    j = idxs[b]
                    lj, rj = intervals[j]
                    if max(li, lj) < min(ri, rj):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                total = sum(weights[i] for i in idxs)
                if total > best:
                    best = total
    return best


def gen_small(rng):
    cases = [
        ([], []),
        ([(1, 2)], [10]),
        ([(1, 2)], [-5]),
        ([(1, 2), (2, 3)], [4, 5]),
        ([(1, 3), (2, 4)], [10, 9]),
        ([(1, 3), (2, 4)], [-10, -9]),
        ([(1, 4), (2, 5), (4, 7), (5, 8)], [5, 6, 8, 7]),
        ([(1, 2), (1, 2)], [3, 4]),
        ([(1, 5), (2, 3), (4, 6)], [1, 100, 1]),
        ([(1, 2), (3, 4), (5, 6), (7, 8)], [1, 2, 3, 4]),
        ([(1, 10)] * 4, [5, 5, 5, 5]),
        ([(1, 2), (2, 3), (3, 4), (4, 5)], [-1, -2, -3, -4]),
        ([(1, 3), (3, 5), (5, 7)], [7, 7, 7]),
        ([(1, 4), (2, 3), (3, 4), (4, 5)], [2, 100, 2, 2]),
        ([(1, 2), (1, 3), (2, 4), (3, 5)], [9, 8, 7, 6]),
        ([(0, 1), (1, 2), (2, 3)], [10**9, 10**9, 10**9]),
        ([(0, 10**9)], [-10**9]),
        ([(1, 2), (1, 2), (1, 2)], [1, 2, 3]),
    ]
    for _ in range(12):
        n = rng.randint(0, 7)
        intervals = []
        weights = []
        for _ in range(n):
            l = rng.randint(0, 6)
            r = l + rng.randint(1, 4)
            intervals.append((l, r))
            weights.append(rng.randint(-20, 30))
        cases.append((intervals, weights))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        intervals = []
        weights = []
        for _ in range(n):
            l = rng.randint(0, 10**9)
            r = l + rng.randint(1, 1000)
            intervals.append((l, r))
            weights.append(rng.randint(-100, 1000))
        cases.append((intervals, weights))
    return cases

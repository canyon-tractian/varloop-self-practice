import random

SPEC = '''
weighted_interval_clique_cover_xor_weight(intervals, labels, weights)

You are given n jobs. Job i has an integer inclusive interval [intervals[i][0], intervals[i][1]], a label labels[i] in {0, 1}, and a positive integer weight weights[i].

Two jobs conflict when their intervals overlap and their labels are xor-incompatible. Labels are xor-incompatible exactly when they are different. Intervals overlap when intervals[i][0] <= intervals[j][1] and intervals[j][0] <= intervals[i][1].

A clique is a set of at least two jobs that are pairwise conflicting. A hitting rule is a job index; choosing rule i costs weights[i] and hits every clique containing job i. Choose a minimum-weight set of jobs whose chosen jobs hit every clique. Return the minimum total cost. If there are no cliques, return 0.

Input size limits: 0 <= n <= 100. Interval endpoints are integers with 0 <= left <= right <= 10^9. Labels are 0 or 1. Weights are positive integers. The solution must handle n = 100 in about one second.

Worked example:
intervals = [[0, 10], [1, 2], [5, 20]]
labels = [0, 1, 1]
weights = [5, 3, 4]
The cliques are {0, 1} and {0, 2}. Choosing job 0 costs 5 and hits both cliques; choosing jobs 1 and 2 costs 7. Return 5.
'''

ENTRY = "weighted_interval_clique_cover_xor_weight"


def brute(intervals, labels, weights):
    n = len(intervals)
    edges = []
    for i in range(n):
        l1, r1 = intervals[i]
        for j in range(i + 1, n):
            if labels[i] == labels[j]:
                continue
            l2, r2 = intervals[j]
            if l1 <= r2 and l2 <= r1:
                edges.append((i, j))
    if not edges:
        return 0
    best = None
    for mask in range(1, 1 << n):
        ok = True
        for a, b in edges:
            if not (((mask >> a) & 1) or ((mask >> b) & 1)):
                ok = False
                break
        if ok:
            cost = 0
            for i in range(n):
                if (mask >> i) & 1:
                    cost += weights[i]
            if best is None or cost < best:
                best = cost
    return best


def gen_small(rng):
    cases = [
        ([], [], []),
        ([[0, 0]], [0], [1]),
        ([[0, 5]], [1], [10]),
        ([[0, 5], [1, 2]], [0, 0], [4, 9]),
        ([[0, 1], [2, 3]], [0, 1], [5, 6]),
        ([[0, 5], [1, 2]], [0, 1], [5, 3]),
        ([[0, 5], [1, 2], [3, 4]], [0, 1, 1], [5, 3, 4]),
        ([[0, 10], [1, 2], [5, 20]], [0, 1, 1], [5, 3, 4]),
        ([[0, 10], [1, 2], [3, 4], [5, 6]], [0, 1, 1, 1], [100, 1, 1, 1]),
        ([[0, 10], [1, 2], [3, 4], [5, 6]], [0, 1, 1, 1], [1, 100, 100, 100]),
        ([[0, 10], [1, 2], [3, 4], [5, 6]], [0, 1, 1, 1], [2, 3, 4, 5]),
        ([[0, 10], [1, 2], [3, 4], [5, 6]], [1, 0, 0, 0], [2, 3, 4, 5]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        intervals = []
        labels = []
        weights = []
        for _ in range(n):
            l = rng.randint(0, 10)
            r = l + rng.randint(0, 5)
            intervals.append([l, r])
            labels.append(rng.randint(0, 1))
            weights.append(rng.randint(1, 20))
        cases.append((intervals, labels, weights))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100
        intervals = []
        labels = []
        weights = []
        for _ in range(n):
            l = rng.randint(0, 80)
            r = l + rng.randint(1, 25)
            intervals.append([l, r])
            labels.append(rng.randint(0, 1))
            weights.append(rng.randint(1, 20))
        cases.append((intervals, labels, weights))
    return cases

import random
import math
import itertools
import collections
import string
import re
import fractions
import functools
import heapq
import bisect

SPEC = '''
disjoint_interval_xor_cover_cost(n, weights, labels, forbidden)

You are given n requested points labeled 0 through n-1 on a line. For every inclusive interval [i, j] with 0 <= i <= j < n, weights[i][j] is the nonnegative integer cost of choosing that interval and labels[i][j] is its label, an integer in 0..3. Entries with i > j are ignored.

Choose a set of pairwise disjoint intervals whose union covers every requested point. Because the points are consecutive and the intervals are disjoint on the line, the chosen intervals must form a partition of 0..n-1 into consecutive blocks. The total cost is the sum of the chosen interval weights.

Labels have a pairwise XOR conflict rule: for any two chosen intervals with labels a and b, a XOR b must not appear in forbidden. If such a pair exists, the choice is invalid.

Return the minimum possible total cost as an integer. Return -1 if no valid choice exists.

Input size limits: n is at most 160. Labels are in 0..3. forbidden is a subset of {0, 1, 2, 3}. weights are nonnegative integers up to 1000000. A correct solution must handle the largest sizes in about one second.

Worked example:
disjoint_interval_xor_cover_cost(
    3,
    [[5, 10, 100], [0, 7, 20], [0, 0, 9]],
    [[0, 1, 2], [0, 1, 2], [0, 0, 3]],
    [1]
)
returns 19, using intervals [0, 1] with cost 10 and label 1, and [2, 2] with cost 9 and label 3. Their labels XOR to 2, which is not forbidden.
'''

ENTRY = "disjoint_interval_xor_cover_cost"

def brute(n, weights, labels, forbidden):
    forbidden_set = set(forbidden)
    best = [None]

    def rec(pos, used_labels, cost):
        if pos == n:
            if best[0] is None or cost < best[0]:
                best[0] = cost
            return
        for j in range(pos, n):
            label = labels[pos][j]
            ok = True
            for other in used_labels:
                if (label ^ other) in forbidden_set:
                    ok = False
                    break
            if not ok:
                continue
            rec(j + 1, used_labels | {label}, cost + weights[pos][j])

    rec(0, set(), 0)
    return -1 if best[0] is None else best[0]

def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [[7]], [[2]], [1]),
        (2, [[5, 10], [0, 5]], [[0, 0], [0, 0]], []),
        (3, [[5, 10, 100], [0, 7, 20], [0, 0, 9]], [[0, 1, 2], [0, 1, 2], [0, 0, 3]], [1]),
        (4, [[1, 2, 3, 4], [0, 5, 6, 7], [0, 0, 8, 9], [0, 0, 0, 10]], [[0, 1, 2, 3], [0, 0, 1, 2], [0, 0, 0, 1], [0, 0, 0, 0]], [0, 2]),
        (5, [[3, 4, 5, 6, 7], [0, 8, 9, 10, 11], [0, 0, 12, 13, 14], [0, 0, 0, 15, 16], [0, 0, 0, 0, 17]], [[0, 1, 2, 3, 0], [0, 1, 2, 3, 1], [0, 0, 1, 2, 3], [0, 0, 0, 1, 2], [0, 0, 0, 0, 3]], [1, 3]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        weights = [[0] * n for _ in range(n)]
        labels = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                weights[i][j] = rng.randint(0, 20)
                labels[i][j] = rng.randint(0, 2)
        forbidden = [x for x in range(3) if rng.random() < 0.35]
        cases.append((n, weights, labels, forbidden))
    return cases

def gen_large(rng):
    cases = []
    forbidden_sets = [[1], [2, 3], [0, 1, 2, 3]]
    for forbidden in forbidden_sets:
        n = 160
        weights = [[0] * n for _ in range(n)]
        labels = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                weights[i][j] = rng.randint(1, 1000)
                labels[i][j] = rng.randint(0, 3)
        cases.append((n, weights, labels, list(forbidden)))
    return cases

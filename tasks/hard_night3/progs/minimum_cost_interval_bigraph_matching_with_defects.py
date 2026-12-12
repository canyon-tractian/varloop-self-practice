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
minimum_cost_interval_bigraph_matching_with_defects

Signature:
minimum_cost_interval_bigraph_matching_with_defects(left, right, cost, forbidden)

Inputs:
- left: list of n integer intervals [l, r], with l <= r.
- right: list of n integer intervals [l, r], with l <= r.
- cost: n x n list of integer costs. cost[i][j] is the cost of using left interval i and right interval j.
- forbidden: list of [i, j] pairs. Each pair forbids edge i -> j.

Definitions:
- Two closed intervals [a, b] and [c, d] overlap iff max(a, c) <= min(b, d).
- Edge i -> j is allowed iff left[i] overlaps right[j] and [i, j] is not in forbidden.
- A matching is a perfect matching between the n left vertices and the n right vertices: every left vertex is matched to exactly one right vertex, and every right vertex is used exactly once.
- The cost of a matching is the sum of cost[i][j] over matched edges i -> j.

Return value:
- If no feasible perfect matching exists, return (None, []).
- Otherwise return (total_cost, matching), where matching is a list of [i, j] for i in range(n), giving the right vertex matched to left vertex i.
- Among all minimum-cost matchings, return the lexicographically smallest matching in the order of left indices.

Rules:
- n = len(left) = len(right).
- 0 <= n <= 50.
- Interval endpoints are integers with absolute value at most 10^9.
- Cost entries are integers with absolute value at most 10^6.
- forbidden contains unique [i, j] pairs with 0 <= i, j < n.
- The solution must handle three large cases with n = 50 in about one second total.

Worked example:
left = [[0, 10], [0, 10]]
right = [[0, 5], [5, 10]]
cost = [[1, 2], [3, 4]]
forbidden = [[0, 1]]

Allowed edges are 0 -> 0 cost 1, 1 -> 0 cost 3, and 1 -> 1 cost 4.
The only feasible perfect matching is 0 -> 0 and 1 -> 1, with cost 1 + 4 = 5.
Return (5, [[0, 0], [1, 1]]).
'''

ENTRY = "minimum_cost_interval_bigraph_matching_with_defects"

def brute(left, right, cost, forbidden):
    n = len(left)
    if n != len(right):
        return (None, [])
    if n == 0:
        return (0, [])

    forbidden_set = {tuple(edge) for edge in forbidden}

    def overlap(a, b):
        return max(a[0], b[0]) <= min(a[1], b[1])

    def allowed(i, j):
        return overlap(left[i], right[j]) and (i, j) not in forbidden_set

    best_cost = None
    best_perm = None
    for perm in itertools.permutations(range(n)):
        total = 0
        ok = True
        for i, j in enumerate(perm):
            if not allowed(i, j):
                ok = False
                break
            total += cost[i][j]
        if not ok:
            continue
        if best_cost is None or total < best_cost:
            best_cost = total
            best_perm = perm

    if best_perm is None:
        return (None, [])
    return (best_cost, [[i, best_perm[i]] for i in range(n)])

def gen_small(rng):
    cases = [
        ([], [], [], []),
        ([[0, 10]], [[0, 10]], [[7]], []),
        ([[0, 10]], [[0, 10]], [[7]], [[0, 0]]),
        ([[0, 10], [0, 10]], [[0, 5], [5, 10]], [[1, 1], [1, 1]], []),
        ([[0, 10], [0, 10]], [[0, 5], [5, 10]], [[5, 1], [1, 5]], []),
        ([[0, 10], [0, 10]], [[0, 5], [5, 10]], [[1, 2], [3, 4]], [[0, 0]]),
        ([[0, 1]], [[2, 3]], [[9]], []),
        ([[0, 5]], [[5, 10]], [[4]], []),
        ([[10 ** 9, 10 ** 9 + 5]], [[10 ** 9, 10 ** 9 + 5]], [[123]], []),
        ([[0, 10], [0, 10]], [[0, 5], [5, 10]], [[0, 0], [0, 0]], []),
        ([[0, 10], [0, 10], [0, 10]], [[0, 10], [0, 10], [0, 10]],
         [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
         [[0, 0], [0, 1], [0, 2], [1, 0], [1, 1], [1, 2], [2, 0], [2, 1], [2, 2]]),
        ([[0, 10], [0, 10]], [[0, 10], [0, 10]], [[2, 3], [4, 5]], [[0, 0], [1, 1]]),
        ([[0, 10], [0, 10]], [[0, 10], [0, 10]], [[1, 2], [2, 1]], []),
        ([[0, 10], [0, 10]], [[0, 10], [0, 10]], [[1, 2], [2, 1]], [[0, 0]]),
    ]

    while len(cases) < 30:
        n = rng.randint(1, 4)
        left = []
        right = []
        for _ in range(n):
            a = rng.randint(0, 6)
            left.append([a, a + rng.randint(0, 6)])
        for _ in range(n):
            a = rng.randint(0, 6)
            right.append([a, a + rng.randint(0, 6)])
        cost = [[rng.randint(-5, 9) for _ in range(n)] for _ in range(n)]
        forbidden = []
        for i in range(n):
            for j in range(n):
                if rng.random() < 0.15:
                    forbidden.append([i, j])
        cases.append((left, right, cost, forbidden))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50
        left = [[i, i + 10] for i in range(n)]
        right = [[i, i + 10] for i in range(n)]
        cost = [[0 if i == j else rng.randint(1, 100) for j in range(n)] for i in range(n)]
        forbidden = []
        seen = set()
        while len(forbidden) < 80:
            i = rng.randint(0, n - 1)
            j = rng.randint(0, n - 1)
            if i == j or (i, j) in seen:
                continue
            seen.add((i, j))
            forbidden.append([i, j])
        cases.append((left, right, cost, forbidden))
    return cases

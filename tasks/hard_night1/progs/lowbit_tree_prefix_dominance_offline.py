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

SPEC = r'''
Function signature:
    lowbit_tree_prefix_dominance_offline(points, queries) -> list[int]

Input:
    points: list of n tuples (x, y, l, r), where 0 <= x, y, l, r <= 10^9 and l <= r.
            Point i is active at time t iff l <= t <= r.
    queries: list of m tuples (t, a, b), where 0 <= t, a, b <= 10^9.

Output:
    Return a list of m integers. For query j = (t, a, b), the j-th integer is the number of
    points (x, y, l, r) that are active at time t and satisfy x <= a and y <= b.

Rules:
    - Points may have duplicate coordinates and duplicate intervals.
    - Queries are answered independently.
    - All comparisons are inclusive.
    - The function must handle n, m up to 20000, with coordinates and times up to 10^9,
      in about one second for the largest inputs.

Worked example:
    points = [(1, 2, 0, 10), (3, 4, 2, 5), (2, 1, 0, 10)]
    queries = [(0, 2, 3), (3, 2, 2), (6, 1, 10)]
    Returns [2, 2, 1].
'''

ENTRY = "lowbit_tree_prefix_dominance_offline"


def brute(points, queries):
    out = []
    for t, a, b in queries:
        cnt = 0
        for x, y, l, r in points:
            if l <= t <= r and x <= a and y <= b:
                cnt += 1
        out.append(cnt)
    return out


def gen_small(rng):
    cases = [
        ([], []),
        ([], [(0, 0, 0)]),
        ([(5, 5, 0, 10)], []),
        ([(5, 5, 0, 10)], [(0, 5, 5)]),
        ([(5, 5, 0, 10)], [(11, 5, 5)]),
        ([(5, 5, 0, 10)], [(0, 4, 5)]),
        ([(5, 5, 0, 10)], [(0, 5, 4)]),
        ([(5, 5, 0, 10)], [(0, 5, 5)]),
        ([(1, 1, 0, 10), (1, 1, 0, 10)], [(0, 1, 1)]),
        ([(1, 2, 0, 10), (2, 1, 0, 10)], [(0, 1, 1)]),
        ([(0, 0, 0, 10**9)], [(10**9, 10**9, 10**9)]),
        ([(10**9, 10**9, 0, 10**9)], [(10**9, 0, 0)]),
        ([(1, 1, 5, 5)], [(5, 1, 1)]),
        ([(1, 1, 5, 5)], [(4, 1, 1)]),
        ([(1, 1, 5, 5)], [(6, 1, 1)]),
        ([(2, 3, 1, 4)], [(1, 2, 3)]),
        ([(2, 3, 1, 4)], [(4, 2, 3)]),
        ([(2, 3, 1, 4)], [(5, 2, 3)]),
        ([(1, 1, 0, 10), (2, 2, 0, 10), (3, 3, 0, 10)], [(0, 2, 2), (0, 3, 3), (0, 1, 1)]),
        ([(1, 1, 0, 2), (1, 1, 3, 5)], [(2, 1, 1), (3, 1, 1), (5, 1, 1)]),
        ([(0, 0, 0, 0)], [(0, 0, 0)]),
        ([(7, 8, 2, 9), (7, 8, 2, 9), (8, 7, 2, 9)], [(5, 7, 8), (5, 8, 7), (5, 8, 8)]),
        ([(4, 4, 0, 10)], [(10, 3, 4), (10, 4, 3), (10, 4, 4)]),
        ([(1, 2, 0, 10), (2, 1, 0, 10), (2, 2, 0, 10)], [(0, 2, 2), (0, 1, 2), (0, 2, 1)]),
        ([(9, 9, 0, 10)], [(10, 8, 8), (10, 9, 8), (10, 9, 9)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 5)
        m = rng.randint(0, 5)
        pts = []
        for _ in range(n):
            l = rng.randint(0, 20)
            r = rng.randint(l, 20)
            pts.append((rng.randint(0, 20), rng.randint(0, 20), l, r))
        qs = [(rng.randint(0, 20), rng.randint(0, 20), rng.randint(0, 20)) for _ in range(m)]
        cases.append((pts, qs))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        m = 20000
        pts = []
        for _ in range(n):
            l = rng.randint(0, 10**9)
            r = rng.randint(l, 10**9)
            pts.append((rng.randint(0, 10**9), rng.randint(0, 10**9), l, r))
        qs = [(rng.randint(0, 10**9), rng.randint(0, 10**9), rng.randint(0, 10**9)) for _ in range(m)]
        cases.append((pts, qs))
    return cases

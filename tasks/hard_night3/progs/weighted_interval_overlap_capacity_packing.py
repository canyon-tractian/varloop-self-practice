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
weighted_interval_overlap_capacity_packing(intervals, L)

You are given a list of half-open integer intervals `intervals`, each written as `[start, end, weight]` with `start < end`, and an integer capacity `L >= 0`.

For a chosen subfamily, the load at point `x` is the number of chosen intervals `[start, end, weight]` such that `start <= x < end`. The subfamily is valid iff its load at every point is at most `L`.

Return the maximum possible sum of weights of a valid subfamily. If several subfamilies attain the maximum, return only the maximum weight.

Input size limits:
- `0 <= len(intervals) <= 1000`
- `0 <= L <= 10`
- `0 <= start < end <= 10**9`
- `0 <= weight <= 10**6`
- All values are integers.
- A solution must handle the largest sizes in about one second.

Worked example:
`intervals = [[1, 3, 5], [2, 4, 7], [3, 5, 9]]`, `L = 1`
returns `14`, by choosing `[1, 3, 5]` and `[3, 5, 9]`.
'''

ENTRY = "weighted_interval_overlap_capacity_packing"

def brute(intervals, L):
    n = len(intervals)
    points = sorted({p for iv in intervals for p in (iv[0], iv[1])})
    best = 0
    for mask in range(1, 1 << n):
        subset = [intervals[i] for i in range(n) if (mask >> i) & 1]
        valid = True
        for p in points:
            load = 0
            for l, r, w in subset:
                if l <= p < r:
                    load += 1
            if load > L:
                valid = False
                break
        if valid:
            best = max(best, sum(w for _, _, w in subset))
    return best

def gen_small(rng):
    cases = [
        ([], 1),
        ([], 0),
        ([[1, 2, 5]], 0),
        ([[1, 2, 5]], 1),
        ([[1, 2, 5]], 2),
        ([[1, 2, 5], [1, 2, 7]], 1),
        ([[1, 2, 5], [1, 2, 7]], 2),
        ([[1, 2, 0], [2, 3, 0]], 1),
        ([[1, 3, 5], [2, 4, 7]], 1),
        ([[1, 3, 5], [3, 5, 9]], 1),
        ([[1, 4, 10], [2, 3, 100], [3, 5, 20]], 1),
        ([[1, 10, 1], [2, 3, 100], [4, 5, 100]], 1),
        ([[1, 2, 5], [2, 3, 5], [3, 4, 5]], 1),
        ([[1, 2, 5], [1, 2, 5], [1, 2, 5]], 2),
        ([[1, 2, 5], [1, 2, 5], [1, 2, 5]], 3),
        ([[1, 2, 5], [1, 2, 5], [1, 2, 5]], 0),
        ([[1, 2, 5], [2, 3, 5], [3, 4, 5], [4, 5, 5]], 2),
        ([[1, 5, 10], [2, 3, 1], [4, 5, 1]], 2),
        ([[1, 2, 5], [1, 2, 5]], 1),
        ([[1, 2, 5], [3, 4, 5]], 1),
        ([[1, 2, 5], [2, 3, 5], [3, 4, 5], [4, 5, 5]], 1),
        ([[1, 2, 5], [2, 3, 5], [3, 4, 5], [4, 5, 5]], 3),
    ]
    for _ in range(12):
        n = rng.randint(0, 5)
        L = rng.randint(0, 3)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 4)
            r = l + rng.randint(1, 3)
            w = rng.randint(0, 9)
            intervals.append([l, r, w])
        cases.append((intervals, L))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1000
        L = rng.choice([1, 5, 10])
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 5000)
            r = l + rng.randint(1, 80)
            w = rng.randint(1, 10 ** 6)
            intervals.append([l, r, w])
        cases.append((intervals, L))
    return cases

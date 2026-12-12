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
minimum_cut_under_conflict_interval_constraints(n, weights, forbidden, required)

You are given a path of n vertices, numbered 1 through n. Each vertex v has a positive integer weight weights[v-1]. A cut segment is a nonempty contiguous block of vertices [i, j], 1 <= i <= j <= n. A segment is allowed only if it does not intersect any forbidden interval. A segment satisfies a required interval (l, r, k) when the whole segment lies inside [l, r]. Vertex-disjoint cut segments may be chosen; no vertex may belong to two chosen segments. A segment may satisfy several required intervals at once if it lies inside all of their intersections.

Return the minimum total weight of the vertices covered by the chosen vertex-disjoint cut segments, or -1 if no such choice exists. Extra segments never help because weights are positive.

Input size limits: n <= 200000; the number of forbidden intervals and required intervals is at most 100000; each required k is at least 1; weights are integers from 1 to 1000000000. The solution must handle the largest sizes in about one second.

Worked example: n=5, weights=[10,1,10,1,10], forbidden=[(2,4)], required=[(1,5,2)]. Allowed vertices are 1 and 5, with weights 10 and 10. Two disjoint singleton segments are needed, so the answer is 20.
'''

ENTRY = "minimum_cut_under_conflict_interval_constraints"

def brute(n, weights, forbidden, required):
    allowed = [True] * (n + 1)
    for l, r in forbidden:
        for v in range(l, r + 1):
            if 1 <= v <= n:
                allowed[v] = False

    segs = []
    for i in range(1, n + 1):
        for j in range(i, n + 1):
            ok = True
            cost = 0
            for v in range(i, j + 1):
                if not allowed[v]:
                    ok = False
                    break
                cost += weights[v - 1]
            if ok:
                segs.append((i, j, cost))

    if not required:
        return 0

    max_needed = sum(k for _, _, k in required)
    max_needed = min(max_needed, len(segs), n)

    best = None
    for size in range(0, max_needed + 1):
        for combo in itertools.combinations(segs, size):
            used = [False] * (n + 1)
            disjoint = True
            for i, j, _ in combo:
                for v in range(i, j + 1):
                    if used[v]:
                        disjoint = False
                        break
                    used[v] = True
                if not disjoint:
                    break
            if not disjoint:
                continue

            ok = True
            for l, r, k in required:
                cnt = 0
                for i, j, _ in combo:
                    if i >= l and j <= r:
                        cnt += 1
                if cnt < k:
                    ok = False
                    break
            if not ok:
                continue

            total = sum(cost for _, _, cost in combo)
            if best is None or total < best:
                best = total

    return -1 if best is None else best

def gen_small(rng):
    return [
        (0, [], [], []),
        (1, [5], [], []),
        (1, [5], [], [(1, 1, 1)]),
        (2, [3, 4], [], [(1, 2, 2)]),
        (2, [3, 4], [(1, 2)], [(1, 2, 1)]),
        (3, [1, 2, 3], [(2, 2)], [(1, 3, 2)]),
        (3, [1, 2, 3], [(1, 3)], [(1, 3, 1)]),
        (4, [1, 2, 3, 4], [(2, 3)], [(1, 4, 2)]),
        (4, [1, 2, 3, 4], [], [(1, 2, 1), (3, 4, 1)]),
        (4, [1, 2, 3, 4], [], [(1, 4, 2)]),
        (4, [5, 1, 4, 2], [], [(1, 4, 2)]),
        (5, [1, 2, 3, 4, 5], [(2, 4)], [(1, 5, 2)]),
        (5, [1, 2, 3, 4, 5], [(2, 4)], [(1, 5, 3)]),
        (6, [1, 2, 3, 4, 5, 6], [(1, 6)], [(1, 6, 1)]),
        (6, [1, 2, 3, 4, 5, 6], [], [(1, 6, 3)]),
        (6, [9, 8, 7, 6, 5, 4], [], [(1, 6, 3)]),
        (3, [2, 2, 2], [], [(1, 3, 2)]),
        (3, [2, 2, 2], [], [(1, 3, 3)]),
        (2, [7, 7], [], [(1, 2, 1)]),
        (4, [1, 1, 1, 1], [], [(1, 4, 4)]),
        (4, [1, 1, 1, 1], [(2, 3)], [(1, 4, 2)]),
        (5, [10, 1, 10, 1, 10], [], [(1, 5, 2)]),
        (5, [10, 1, 10, 1, 10], [(2, 4)], [(1, 5, 2)]),
        (6, [1, 2, 3, 4, 5, 6], [(2, 5)], [(1, 6, 2)]),
        (6, [1, 2, 3, 4, 5, 6], [(2, 5)], [(1, 6, 3)]),
        (3, [1, 2, 3], [], [(1, 2, 1), (2, 3, 1)]),
        (3, [1, 2, 3], [], [(1, 2, 2), (2, 3, 2)]),
        (4, [1, 2, 3, 4], [], [(1, 3, 1), (2, 4, 1)]),
    ]

def gen_large(rng):
    n = 200000

    weights1 = [rng.randint(1, 10 ** 9) for _ in range(n)]
    required1 = [(2 * i + 1, 2 * i + 2, 1) for i in range(100000)]
    t1 = (n, weights1, [], required1)

    weights2 = [rng.randint(1, 10 ** 9) for _ in range(n)]
    forbidden2 = [(2 * i + 1, 2 * i + 2) for i in range(50000)]
    required2 = [(100001 + 2 * i, 100002 + 2 * i, 1) for i in range(50000)]
    t2 = (n, weights2, forbidden2, required2)

    weights3 = [rng.randint(1, 10 ** 9) for _ in range(n)]
    forbidden3 = [(2 * i + 1, 2 * i + 1) for i in range(100000)]
    required3 = [(2 * i + 2, 2 * i + 2, 1) for i in range(100000)]
    t3 = (n, weights3, forbidden3, required3)

    return [t1, t2, t3]

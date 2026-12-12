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
sparse_prefix_xor_dominance_query(n, a, updates, queries)

Given an initial array a of length n, apply sparse updates to it, compute the prefix xor array, and answer many dominance threshold queries.

Arguments:
- n: nonnegative integer, length of a.
- a: list of n integers, each in [0, 2^20).
- updates: list of (i, v) pairs, 0-based, meaning set a[i] = v. Updates are applied in the given order; for the same index, the last value wins.
- queries: list of integers, each in [0, 2^21).

Rules:
- Let a0 be the original list and cur be the list after applying updates.
- Let P0[i] be the prefix xor of a0 up to and including i, and P[i] the prefix xor of cur up to and including i.
- An index i is "updated" iff P[i] != P0[i].
- For each query cutoff q, count updated indices i such that P[i] < q.
- Return a list of integers, one per query, in the same order as queries.

Limits:
- 0 <= n <= 200000
- 0 <= len(updates) <= 20000
- 0 <= len(queries) <= 20000
- 0 <= a[i], v < 2^20
- 0 <= q < 2^21
- The solution must handle the largest sizes in about a second.

Worked example:
sparse_prefix_xor_dominance_query(3, [1, 2, 3], [(1, 5)], [0, 1, 2, 3, 4, 5, 6, 7])
returns [0, 0, 0, 0, 0, 1, 1, 2].
'''

ENTRY = "sparse_prefix_xor_dominance_query"

def brute(n, a, updates, queries):
    orig = list(a)
    cur = list(a)
    for i, v in updates:
        cur[i] = v

    def prefix_xor(arr):
        p = []
        acc = 0
        for x in arr:
            acc ^= x
            p.append(acc)
        return p

    p0 = prefix_xor(orig)
    p = prefix_xor(cur)
    updated = [i for i in range(n) if p[i] != p0[i]]
    return [sum(1 for i in updated if p[i] < q) for q in queries]

def gen_small(rng):
    tuples = [
        (0, [], [], []),
        (1, [5], [], [0, 5, 6]),
        (1, [5], [(0, 5)], [0, 5, 6]),
        (1, [5], [(0, 7)], [0, 5, 6, 7, 8]),
        (2, [1, 1], [], [0, 1, 2]),
        (2, [1, 1], [(0, 0)], [0, 1, 2]),
        (2, [1, 2], [(0, 9), (0, 1)], [0, 1, 2, 3]),
        (2, [1, 2], [(0, 3)], [0, 1, 3, 4]),
        (2, [1, 2], [(1, 2)], [0, 1, 2, 3]),
        (3, [1, 2, 3], [(1, 5)], [0, 1, 2, 3, 4, 5, 6, 7]),
        (3, [1, 2, 3], [(2, 9)], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]),
        (3, [1, 2, 3], [(0, 0), (2, 3)], [0, 1, 2, 3, 4]),
        (4, [7, 8, 9, 10], [(0, 7), (1, 8), (2, 9), (3, 10)], [0, 1, 100]),
        (4, [7, 8, 9, 10], [(0, 0), (1, 0), (2, 0), (3, 0)], [0, 1, 100]),
        (5, [1, 2, 4, 8, 16], [(2, 3)], [0, 1, 2, 3, 4, 5, 6, 7]),
        (5, [1, 2, 4, 8, 16], [(0, 16), (4, 1)], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]),
        (6, [3, 1, 4, 1, 5, 9], [(3, 2), (0, 3)], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        (2, [0, 0], [(0, 0), (1, 0)], [0, 1]),
        (2, [0, 0], [(0, 1), (1, 1)], [0, 1, 2]),
        (3, [2, 2, 2], [(0, 2), (1, 2), (2, 2)], [0, 1, 2, 3]),
        (3, [2, 2, 2], [(0, 3), (1, 3), (2, 3)], [0, 1, 2, 3, 4]),
        (4, [5, 5, 5, 5], [(1, 6)], [0, 5, 6, 7]),
        (4, [5, 5, 5, 5], [(1, 5)], [0, 5, 6, 7]),
        (7, [9, 8, 7, 6, 5, 4, 3], [(3, 0)], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        (8, [1, 1, 1, 1, 1, 1, 1, 1], [(0, 0), (7, 0)], [0, 1, 2]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        updates = []
        for _ in range(rng.randint(0, 3)):
            if n:
                updates.append((rng.randrange(n), rng.randint(0, 15)))
        queries = [rng.randint(0, 20) for _ in range(rng.randint(0, 4))]
        tuples.append((n, a, updates, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        updates = [(rng.randrange(n), rng.randint(0, (1 << 20) - 1)) for _ in range(20000)]
        queries = [rng.randint(0, (1 << 21) - 1) for _ in range(20000)]
        tuples.append((n, a, updates, queries))
    return tuples

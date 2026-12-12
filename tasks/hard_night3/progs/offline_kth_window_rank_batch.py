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
offline_kth_window_rank_batch(a, queries)

Given an integer array a of length n (0 <= n <= 20000) and a list of queries, where each query is a tuple (l, r, k) with 0 <= l <= r < n and 1 <= k <= r - l + 1, return a list of length len(queries). The i-th returned value is the k-th smallest element (1-based rank) of the inclusive subarray a[l:r+1].

Rules:
- Return exactly one value per query, in the same order as queries.
- Ties are counted with multiplicity.
- Values in a are integers in the range [-10^9, 10^9].
- The solution must handle n = 20000 and len(queries) = 20000 in about one second.
- Do not modify the input array.

Worked example:
a = [3, 1, 2, 2]
queries = [(0, 3, 2), (1, 2, 1)]
return [2, 1]
because the full window sorted is [1, 2, 2, 3], whose 2nd smallest element is 2; the window a[1:3] is [1, 2], whose 1st smallest element is 1.
'''

ENTRY = "offline_kth_window_rank_batch"

def brute(a, queries):
    ans = []
    for l, r, k in queries:
        window = list(a[l:r + 1])
        window.sort()
        ans.append(window[k - 1])
    return ans

def gen_small(rng):
    return [
        ([], []),
        ([5], [(0, 0, 1)]),
        ([3, 1, 2], [(0, 2, 2)]),
        ([2, 2, 2], [(0, 2, 2)]),
        ([1, 2, 3, 4, 5], [(0, 4, 3)]),
        ([5, 4, 3, 2, 1], [(0, 4, 1)]),
        ([9, 1, 8, 2, 7, 3], [(0, 5, 3)]),
        ([4, 4, 1, 1], [(0, 3, 2)]),
        ([10, 20, 30], [(1, 2, 2)]),
        ([7], [(0, 0, 1)]),
        ([1, 1, 1, 2], [(0, 3, 4)]),
        ([8, 8, 8, 8], [(0, 3, 4)]),
        ([3, 1, 4, 1, 5, 9, 2, 6], [(0, 7, 5)]),
        ([100, 1, 100, 1], [(0, 3, 2)]),
        ([5, 5, 5, 5, 5], [(0, 4, 5)]),
        ([2, 7, 2, 7], [(0, 3, 3)]),
        ([6, 3, 9], [(0, 1, 1)]),
        ([6, 3, 9], [(1, 2, 2)]),
        ([1, 2, 3], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]),
        ([4, 1, 4, 1], [(0, 3, 1), (0, 3, 2), (0, 3, 3), (0, 3, 4)]),
        ([10, 20, 30, 40], [(0, 3, 2), (1, 2, 1), (0, 1, 2)]),
        ([3, 3, 1], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]),
        ([2, 2, 2, 2, 2, 2], [(0, 5, 3)]),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1], [(0, 8, 5)]),
        ([1, 2, 2, 3, 3, 3], [(0, 5, 4)]),
        ([7, 7, 7, 1, 1], [(0, 4, 1), (0, 4, 5)]),
        ([5, 1, 5, 1, 5], [(0, 4, 3)]),
        ([2, 4, 6, 8], [(1, 2, 2)]),
        ([1, 2, 3, 4, 5, 6, 7, 8], [(2, 5, 2)]),
        ([4, 4, 4, 4, 4], [(0, 4, 2)]),
    ]

def gen_large(rng):
    n = 20000
    q = 20000
    out = []
    for _ in range(3):
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        out.append((a, queries))
    return out

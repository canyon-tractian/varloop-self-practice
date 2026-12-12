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
offline_xor_kth_prefix_batch(a, queries)

Given a list `a` of nonnegative integers and a list `queries`, answer all queries offline.

Define the prefix XOR array `p` by `p[i] = a[0] ^ a[1] ^ ... ^ a[i]` for `0 <= i < len(a)`.

Each query is a tuple `(l, r, k)` with `0 <= l <= r < len(a)` and `1 <= k <= r - l + 1`. For that query, consider the multiset `{ p[i] : l <= i <= r }` and return the `k`th smallest element of that multiset, using 1-based indexing.

Return a list of integers, one answer per query, in the same order as `queries`.

Rules:
- `a` may be empty; then `queries` must be empty and the return value is `[]`.
- All values in `a` are nonnegative integers less than `2**30`.
- `0 <= len(a) <= 200000`, `0 <= len(queries) <= 200000`.
- Every query is valid: `0 <= l <= r < len(a)` and `1 <= k <= r - l + 1`.
- The solution must handle the largest sizes in about a second.
- Arguments and return values are plain Python literals.

Worked example:
`a = [1, 2, 3]`, so `p = [1, 3, 0]`.
`queries = [(0, 2, 1), (0, 2, 2), (1, 2, 1), (0, 0, 1)]`
returns `[0, 1, 0, 1]`.
'''

ENTRY = "offline_xor_kth_prefix_batch"

def brute(a, queries):
    p = []
    acc = 0
    for x in a:
        acc ^= x
        p.append(acc)
    out = []
    for l, r, k in queries:
        vals = sorted(p[l:r + 1])
        out.append(vals[k - 1])
    return out

def gen_small(rng):
    cases = []
    cases.append(([], []))
    cases.append(([0], [(0, 0, 1)]))
    cases.append(([5], [(0, 0, 1)]))
    cases.append(([1, 2, 3], [(0, 2, 1), (0, 2, 2), (1, 2, 1), (0, 0, 1)]))
    cases.append(([7, 7, 7], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]))
    cases.append(([0, 0, 0, 0], [(0, 3, 2), (1, 2, 1)]))
    cases.append(([(1 << 30) - 1, (1 << 30) - 1], [(0, 1, 1), (0, 1, 2)]))
    cases.append(([1, 1, 2, 3, 5, 8], [(0, 5, 6), (2, 4, 2), (3, 3, 1)]))
    cases.append(([9, 3, 6, 12, 5], [(0, 4, 3), (1, 3, 2), (2, 2, 1)]))
    cases.append(([4, 8, 15, 1], [(0, 3, 4), (0, 3, 1), (1, 2, 2)]))
    cases.append(([2, 4, 6, 8, 10], [(0, 4, 5), (0, 4, 1), (2, 3, 1)]))
    cases.append(([10, 20, 30, 40, 50, 60], [(0, 5, 3), (1, 4, 2), (0, 0, 1)]))
    cases.append(([1, 2, 4, 8, 16], [(0, 4, 5), (0, 4, 1), (2, 3, 2)]))
    cases.append(([13, 7, 11, 5, 17], [(0, 4, 2), (0, 4, 4), (1, 3, 2)]))
    cases.append(([6, 6, 1, 6], [(0, 3, 2), (0, 3, 3), (1, 2, 1)]))
    cases.append(([2, 3, 5, 7, 11, 13], [(0, 5, 6), (0, 5, 3), (2, 4, 2)]))
    cases.append(([8, 4, 2, 1], [(0, 3, 1), (0, 3, 4), (0, 1, 1)]))
    cases.append(([15, 1, 15, 1], [(0, 3, 2), (0, 3, 3), (1, 2, 1)]))
    cases.append(([3, 1, 4, 1, 5, 9, 2, 6], [(0, 7, 4), (2, 5, 2), (0, 0, 1)]))
    cases.append(([1, 3, 9, 27, 81], [(0, 4, 5), (0, 4, 1), (1, 3, 2)]))
    cases.append(([0, 1, 0, 1, 0], [(0, 4, 3), (0, 4, 1), (1, 3, 2)]))
    cases.append(([255, 170, 85, 255], [(0, 3, 2), (0, 3, 3), (0, 2, 1)]))
    cases.append(([2, 2, 2, 2, 3], [(0, 4, 5), (0, 4, 1), (0, 3, 3)]))
    cases.append(([16, 32, 64, 128], [(0, 3, 4), (0, 3, 1), (1, 2, 2)]))
    cases.append(([7, 8, 9, 10, 11], [(0, 4, 3), (1, 3, 2), (2, 2, 1)]))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, (1 << 30) - 1) for _ in range(n)]
        q = 200000
        queries = []
        for _ in range(q):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases

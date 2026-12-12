import random

SPEC = '''
kth_segment_xor_prefix_range_query

Signature:
kth_segment_xor_prefix_range_query(n, a, updates, queries)

Given an array a of length n, apply point updates in order, then answer queries.
A point update (i, delta) changes a[i] to a[i] ^ delta.
Let p[0] = 0 and p[i] = a[0] ^ a[1] ^ ... ^ a[i-1] for 1 <= i <= n.
A segment start is an index i in [0, n]. For a query (l, r, k), consider starts i with l <= i <= r.
Order those starts by p[i] ascending; ties are ordered by smaller i first.
Return the p[i] value of the kth start in that order, where k is 1-based.
If k is invalid for the query, return -1 for that query.

Input limits:
0 <= n <= 120000
0 <= len(updates) <= 120000
0 <= len(queries) <= 120000
0 <= l <= r <= n
1 <= k <= r - l + 1
a[i] and delta are nonnegative integers below 2^31.
The solution must handle the largest sizes in about a second.

Worked example:
n = 4
a = [1, 2, 3, 4]
updates = [(1, 1)]
queries = [(0, 4, 2), (1, 3, 2)]

After the update, a = [1, 3, 3, 4], so p = [0, 1, 2, 1, 5].
For (0, 4, 2), starts are ordered as start 0 (p=0), start 1 (p=1), start 3 (p=1), start 2 (p=2), start 4 (p=5); the 2nd start has p=1.
For (1, 3, 2), starts 1, 2, 3 have p=1, 2, 1; ordered by p then index: start 1 (p=1), start 3 (p=1), start 2 (p=2); the 2nd start has p=1.
Return [1, 1].
'''

ENTRY = "kth_segment_xor_prefix_range_query"

def brute(n, a, updates, queries):
    arr = list(a)
    for i, delta in updates:
        arr[i] ^= delta
    p = [0] * (n + 1)
    acc = 0
    for i in range(n):
        acc ^= arr[i]
        p[i + 1] = acc
    out = []
    for l, r, k in queries:
        starts = list(range(l, r + 1))
        order = sorted(starts, key=lambda i: (p[i], i))
        if k < 1 or k > len(order):
            out.append(-1)
        else:
            out.append(p[order[k - 1]])
    return out

def gen_small(rng):
    tuples = [
        (0, [], [], [(0, 0, 1)]),
        (1, [5], [], [(0, 1, 1), (0, 1, 2)]),
        (2, [1, 1], [], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]),
        (3, [7, 7, 7], [], [(0, 3, 2)]),
        (4, [1, 2, 3, 4], [(1, 1)], [(0, 4, 2), (1, 3, 2)]),
        (5, [0, 0, 0, 0, 0], [], [(0, 5, 3)]),
        (6, [2**31 - 1] * 6, [], [(0, 6, 6)]),
        (2, [9, 9], [(0, 9)], [(0, 2, 1)]),
        (3, [3, 6, 9], [(2, 3), (0, 1)], [(0, 3, 2), (1, 2, 1)]),
        (4, [1, 1, 2, 2], [(1, 3)], [(0, 4, 4)]),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        updates = []
        for _ in range(rng.randint(0, 3)):
            if n:
                updates.append((rng.randint(0, n - 1), rng.randint(1, 15)))
        queries = []
        for _ in range(rng.randint(1, 4)):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        tuples.append((n, a, updates, queries))
    return tuples

def gen_large(rng):
    res = []
    for _ in range(3):
        n = 120000
        a = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        updates = [(rng.randint(0, n - 1), rng.randint(1, 2**31 - 1)) for _ in range(120000)]
        queries = []
        for _ in range(120000):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        res.append((n, a, updates, queries))
    return res

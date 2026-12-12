import random

SPEC = '''
range_chmin_beats_max_quantile(n, a, queries)

Maintain an array a of length n under range chmin updates and answer range kth-smallest queries.

Arguments:
- n: integer length of a.
- a: list of n integers.
- queries: list of tuples processed in order. Each tuple is either:
  - ('chmin', l, r, x): for every index i in the inclusive 0-based range [l, r], set a[i] = min(a[i], x).
  - ('kth', l, r, k): ask for the kth smallest value in the current subarray a[l:r+1].

Return value:
- A list of integers, one answer for each ('kth', l, r, k) query, in query order.

Rules:
- Bounds l and r are inclusive and 0-based.
- k is 1-based: k=1 means the smallest value in the queried subarray.
- Queries are applied to the same evolving array.
- The function returns only the answers; it does not mutate or return the array.
- Values may be negative.

Limits:
- 0 <= n <= 100000.
- 0 <= len(queries) <= 100000.
- a contains n integers.
- x and values are integers.
- For a kth query, 1 <= k <= r - l + 1.
- The solution must handle the largest sizes in about a second.

Worked example:
range_chmin_beats_max_quantile(5, [4, 1, 3, 1, 2], [('chmin', 0, 4, 2), ('kth', 0, 4, 2), ('kth', 1, 3, 1)])
returns [1, 1].
After the chmin update the array is [2, 1, 2, 1, 2]. The 2nd smallest value overall is 1, and the 1st smallest value in indices 1..3 is 1.
'''

ENTRY = "range_chmin_beats_max_quantile"

def brute(n, a, queries):
    arr = list(a)
    out = []
    for q in queries:
        if q[0] == 'chmin':
            _, l, r, x = q
            for i in range(l, r + 1):
                if arr[i] > x:
                    arr[i] = x
        elif q[0] == 'kth':
            _, l, r, k = q
            vals = sorted(arr[l:r + 1])
            out.append(vals[k - 1])
        else:
            raise ValueError('unknown query')
    return out

def gen_small(rng):
    return [
        (0, [], []),
        (1, [7], [('kth', 0, 0, 1)]),
        (1, [5], [('chmin', 0, 0, 10), ('kth', 0, 0, 1)]),
        (1, [5], [('chmin', 0, 0, 3), ('kth', 0, 0, 1)]),
        (3, [2, 2, 2], [('kth', 0, 2, 2)]),
        (4, [4, 1, 3, 1], [('kth', 0, 3, 2)]),
        (5, [4, 1, 3, 1, 2], [('chmin', 0, 4, 2), ('kth', 0, 4, 2), ('kth', 1, 3, 1)]),
        (5, [9, 8, 7, 6, 5], [('chmin', 1, 3, 10), ('kth', 0, 4, 3)]),
        (5, [9, 8, 7, 6, 5], [('chmin', 1, 3, 6), ('kth', 0, 4, 3)]),
        (6, [1, 2, 3, 4, 5, 6], [('kth', 2, 4, 2)]),
        (6, [1, 2, 3, 4, 5, 6], [('chmin', 0, 5, 3), ('kth', 0, 5, 4)]),
        (4, [10, 20, 30, 40], [('chmin', 0, 3, 15), ('kth', 0, 3, 1), ('kth', 0, 3, 4)]),
        (3, [-5, -1, -10], [('kth', 0, 2, 2)]),
        (3, [-5, -1, -10], [('chmin', 0, 2, -2), ('kth', 0, 2, 1)]),
        (4, [100, 1, 100, 1], [('chmin', 0, 3, 50), ('kth', 0, 3, 2)]),
        (5, [3, 3, 3, 3, 3], [('chmin', 0, 4, 1), ('kth', 0, 4, 5)]),
        (2, [7, 7], [('kth', 0, 1, 1), ('kth', 0, 1, 2)]),
        (7, [5, 4, 3, 2, 1, 0, -1], [('kth', 0, 6, 4)]),
        (4, [2, 4, 6, 8], [('chmin', 0, 1, 100), ('kth', 0, 3, 3)]),
        (4, [2, 4, 6, 8], [('chmin', 0, 1, 3), ('kth', 0, 3, 2)]),
        (5, [8, 7, 6, 5, 4], [('chmin', 2, 4, 10), ('kth', 0, 4, 5)]),
        (5, [8, 7, 6, 5, 4], [('chmin', 2, 4, 5), ('kth', 0, 4, 5)]),
        (3, [1, 2, 3], [('kth', 0, 2, 3), ('chmin', 0, 2, 2), ('kth', 0, 2, 3)]),
        (3, [1, 2, 3], [('chmin', 0, 2, 2), ('kth', 0, 2, 1), ('kth', 0, 2, 3)]),
        (6, [1, 1, 2, 2, 3, 3], [('kth', 0, 5, 3)]),
        (6, [1, 1, 2, 2, 3, 3], [('chmin', 0, 5, 2), ('kth', 0, 5, 4)]),
        (2, [-100, 100], [('chmin', 0, 1, 0), ('kth', 0, 1, 1), ('kth', 0, 1, 2)]),
        (4, [5, 5, 5, 5], [('chmin', 0, 3, 4), ('kth', 0, 3, 1), ('kth', 0, 3, 4)]),
        (5, [9, 8, 7, 6, 5], [('kth', 0, 4, 1), ('kth', 0, 4, 5)]),
        (5, [9, 8, 7, 6, 5], [('chmin', 0, 4, 6), ('kth', 0, 4, 1), ('kth', 0, 4, 5)]),
    ]

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(1, 1000000) for _ in range(n)]
        queries = []
        for i in range(100000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if i % 2 == 0:
                x = rng.randint(1, 1000000)
                queries.append(('chmin', l, r, x))
            else:
                k = rng.randint(1, r - l + 1)
                queries.append(('kth', l, r, k))
        result.append((n, a, queries))
    return result

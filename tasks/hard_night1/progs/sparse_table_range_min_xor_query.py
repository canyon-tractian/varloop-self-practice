import random

SPEC = '''
Task: Given an integer array `a` and a list of inclusive range queries, answer each query by returning the minimum value and the bitwise XOR of the elements in the queried range.

Function signature:
`sparse_table_range_min_xor_query(a, queries)`

Input:
- `a`: list of `n` integers, `0 <= n <= 200000`, `0 <= a[i] < 2**31`.
- `queries`: list of `q` tuples `(l, r)`, `0 <= q <= 200000`, where `0 <= l <= r < n`. If `n == 0`, then `q == 0`.

Return:
- A list of length `q`, in query order. For query `(l, r)`, the element is a list `[minimum, xor]`, where `minimum` is the smallest value in `a[l:r+1]` and `xor` is the bitwise XOR of those values.

Rules:
- Indices are 0-based and inclusive.
- Ties in minimum are not reported; only the minimum value is returned.
- XOR is over the queried subarray only.
- The solution must handle the largest sizes in about one second.

Worked example:
`a = [5, 1, 4, 1, 5]`
`queries = [(0, 4), (1, 3), (2, 2)]`
returns `[[1, 4], [1, 4], [4, 4]]`.
'''

ENTRY = "sparse_table_range_min_xor_query"

def brute(a, queries):
    res = []
    for l, r in queries:
        sub = a[l:r + 1]
        mn = sub[0]
        x = 0
        for v in sub:
            if v < mn:
                mn = v
            x ^= v
        res.append([mn, x])
    return res

def gen_small(rng):
    cases = [
        ([], []),
        ([7], [(0, 0)]),
        ([3, 3, 3], [(0, 2), (0, 0), (1, 1), (2, 2)]),
        ([9, 2, 8, 2, 7], [(0, 4), (0, 2), (1, 3), (2, 4), (1, 1)]),
        ([0], [(0, 0)]),
        ([10**9, 0, 10**9], [(0, 2), (1, 1), (0, 0), (2, 2)]),
        ([1, 2, 3, 4, 5], [(0, 4), (0, 1), (2, 4), (3, 3)]),
        ([5, 5, 5, 5], [(0, 3), (0, 1), (1, 2), (2, 3)]),
        ([2, 7, 1, 7, 2], [(0, 4), (0, 2), (1, 3), (2, 4)]),
        ([100, 50, 75, 25, 75, 50, 100], [(0, 6), (1, 5), (2, 4), (0, 6)]),
        ([1, 2, 4, 8, 16], [(0, 4), (0, 2), (2, 4), (1, 3)]),
        ([15, 10, 5, 0], [(0, 3), (0, 1), (1, 2), (2, 3)]),
        ([6, 3, 9, 12, 15], [(0, 4), (1, 3), (0, 2), (2, 4)]),
        ([8, 4, 2, 1, 16], [(0, 4), (0, 3), (1, 4), (0, 0)]),
        ([0, 1, 2, 3, 4, 5, 6, 7], [(0, 7), (2, 5), (0, 0), (7, 7)]),
        ([255, 128, 64, 32, 16], [(0, 4), (0, 2), (2, 4), (1, 3)]),
        ([42, 42, 42, 42, 42], [(0, 4), (0, 2), (2, 4), (1, 3)]),
        ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [(0, 9), (0, 4), (5, 9), (3, 6)]),
        ([2**31 - 1, 0, 2**31 - 1], [(0, 2), (1, 1), (0, 0), (2, 2)]),
        ([2**31 - 1, 2**31 - 1, 2**31 - 1], [(0, 2), (0, 1), (1, 2), (0, 0)]),
        ([7, 8, 9, 10, 11, 12], [(0, 5), (1, 4), (0, 3), (2, 5)]),
        ([13, 11, 17, 19, 23], [(0, 4), (0, 2), (2, 4), (1, 3)]),
        ([1000, 999, 998, 997, 996], [(0, 4), (0, 2), (2, 4), (1, 3)]),
        ([5, 1, 4, 1, 5], [(0, 4), (1, 3), (2, 2)]),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1, 0], [(0, 9), (0, 4), (5, 9), (3, 6)]),
    ]
    for _ in range(10):
        n = rng.randint(1, 8)
        a = [rng.randint(0, 20) for _ in range(n)]
        q = rng.randint(1, 6)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    n = 200000
    q = 200000
    out = []
    for _ in range(3):
        a = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            queries.append((l, r))
        out.append((a, queries))
    return out

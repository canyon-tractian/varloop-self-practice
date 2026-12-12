import math
from math import isqrt

SPEC = '''range_mode_offline_sqrt_decomposition: Given an array A of n integers and m offline queries, answer exact mode/count queries over value frequency buckets.

Signature: range_mode_offline_sqrt_decomposition(A, queries)

A is a list of n integers. Every value is in [0, 999]. n <= 40000.
queries is a list of m tuples (l, r, b), where 0 <= l <= r < n and b is a nonnegative integer bucket index. m <= 40000.
Let B = max(1, floor_sqrt(n)). For a value v, freq(v) is the number of occurrences of v in A. bucket(v) = freq(v) // B.
For bucket b, mode_value(b) is the smallest value v whose bucket is b and whose freq(v) is positive, among values attaining the maximum positive frequency in bucket b; if no such value exists, mode_value(b) = -1.
For query (l, r, b), count is the number of indices i in [l, r] such that bucket(A[i]) == b. Return a list of m tuples (count, mode_value(b)), in query order.

Limits: n <= 40000, m <= 40000, values in [0, 999]. The solution must handle the largest sizes in about a second.

Worked example:
A = [5, 5, 7, 5, 9]
n = 5, B = 2. freq: 5 -> 3, 7 -> 1, 9 -> 1. bucket(5)=1, bucket(7)=0, bucket(9)=0.
mode_value(0)=7, mode_value(1)=5, mode_value(2)=-1.
queries = [(0, 4, 0), (0, 4, 1), (0, 4, 2), (1, 3, 1)]
return [(2, 7), (3, 5), (0, -1), (2, 5)]
'''

ENTRY = "range_mode_offline_sqrt_decomposition"

def brute(A, queries):
    n = len(A)
    freq = {}
    for v in A:
        freq[v] = freq.get(v, 0) + 1
    B = max(1, isqrt(n))

    def bucket(v):
        return freq[v] // B

    def mode_value(b):
        best = -1
        best_freq = 0
        for v, f in freq.items():
            if f > 0 and bucket(v) == b:
                if f > best_freq or (f == best_freq and (best == -1 or v < best)):
                    best = v
                    best_freq = f
        return best

    modes = {}
    for v in freq:
        b = bucket(v)
        if b not in modes:
            modes[b] = mode_value(b)

    ans = []
    for q in queries:
        l, r, b = q
        cnt = 0
        for i in range(l, r + 1):
            if bucket(A[i]) == b:
                cnt += 1
        if b not in modes:
            modes[b] = mode_value(b)
        ans.append((cnt, modes[b]))
    return ans

def gen_small(rng):
    cases = [
        ([], []),
        ([7], [(0, 0, 0)]),
        ([3, 3, 3], [(0, 2, 0), (0, 2, 3)]),
        ([1, 2, 3], [(0, 2, 1)]),
        ([4, 1, 4, 1], [(0, 3, 1)]),
        ([0] * 6 + [999] * 6, [(0, 11, 0), (0, 11, 2)]),
        ([5, 5, 7, 5, 9], [(0, 4, 0), (0, 4, 1), (0, 4, 2), (1, 3, 1)]),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1, 0], [(0, 9, 0), (0, 9, 1)]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 8)
        A = [rng.randint(0, 5) for _ in range(n)]
        if n == 0:
            queries = []
        else:
            B = max(1, isqrt(n))
            max_b = n // B
            queries = []
            for _ in range(rng.randint(0, 4)):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                b = rng.randint(0, max_b)
                queries.append((l, r, b))
        cases.append((A, queries))
    return cases

def gen_large(rng):
    n = 40000
    m = 40000
    B = isqrt(n)
    max_b = n // B
    cases = []
    for _ in range(3):
        A = [rng.randint(0, 999) for _ in range(n)]
        queries = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            b = rng.randint(0, max_b)
            queries.append((l, r, b))
        cases.append((A, queries))
    return cases

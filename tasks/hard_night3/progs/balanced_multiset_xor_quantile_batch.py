import random

SPEC = '''
balanced_multiset_xor_quantile_batch(a, queries)

You are given a list a of n integers and a list queries of tuples (l, r, k, b, m).
Indices are 1-based and inclusive: query (l, r, k, b, m) considers the multiset S = a[l-1:r].
For each distinct value v in S, define xor_freq(v) as the number of elements x in S such that popcount(x XOR v) == b, where popcount(y) is the number of 1-bits in the binary representation of y.
Value v is valid for the query iff xor_freq(v) >= m.
Return a list with one integer per query, in query order: the kth smallest valid value, 1-based, or -1 if fewer than k valid values exist.

Input limits: 0 <= n <= 2000, 0 <= len(queries) <= 2000, 0 <= a[i] <= 63, 1 <= l <= r <= n, 1 <= k <= 64, 0 <= b <= 6, 1 <= m <= len(S).
The solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3, 4]
queries = [(1, 4, 1, 0, 1), (1, 4, 2, 1, 1), (1, 4, 3, 2, 2)]
returns [1, 2, 4]
'''

ENTRY = "balanced_multiset_xor_quantile_batch"

def brute(a, queries):
    result = []
    for query in queries:
        l, r, k, b, m = query
        S = a[l - 1:r]
        valid = []
        for v in sorted(set(S)):
            cnt = 0
            for x in S:
                if bin(x ^ v).count('1') == b:
                    cnt += 1
            if cnt >= m:
                valid.append(v)
        if len(valid) >= k:
            result.append(valid[k - 1])
        else:
            result.append(-1)
    return result

def gen_small(rng):
    tuples = []
    tuples.append(([], []))
    tuples.append(([0], [(1, 1, 1, 0, 1)]))
    tuples.append(([7], [(1, 1, 1, 3, 1), (1, 1, 1, 0, 2)]))
    tuples.append(([5, 5, 5], [(1, 3, 2, 0, 1)]))
    tuples.append(([1, 2, 3, 4], [(1, 4, 1, 0, 1), (1, 4, 2, 1, 1), (1, 4, 3, 2, 2)]))
    tuples.append(([0, 7, 0, 7], [(1, 4, 1, 3, 1), (1, 4, 2, 0, 2)]))
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 7) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            if n == 0:
                break
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            k = rng.randint(1, 4)
            b = rng.randint(0, 3)
            m = rng.randint(1, 3)
            queries.append((l, r, k, b, m))
        tuples.append((a, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 2000
        a = [rng.randint(0, 63) for _ in range(n)]
        queries = []
        for _ in range(2000):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            k = rng.randint(1, 8)
            b = rng.randint(0, 6)
            m = rng.randint(1, 5)
            queries.append((l, r, k, b, m))
        tuples.append((a, queries))
    return tuples

import random

SPEC = '''
kth_smallest_xor_prefix_batch(arr, queries)

Given an integer array arr of length n, define prefix XORs p[0] = 0 and
p[i] = p[i-1] ^ arr[i-1] for 1 <= i <= n.

For each query (l, r, k), where 0 <= l <= r <= n and k is a positive integer,
consider the multiset of XORs between consecutive prefix-xor values inside
[l, r]:
    p[i] ^ p[i+1] for i = l, l+1, ..., r-1.
Return the kth smallest element of that multiset, using 1-based k. If k is
larger than r-l, return -1. If l == r, return -1.

The function returns a list of integers, one per query, in the same order.

Input limits: n <= 100000, len(queries) <= 1000, 0 <= arr[i] < 2^20,
0 <= l <= r <= n, 1 <= k <= n+1. The solution must handle the largest sizes
in about a second.

Worked example:
    arr = [1, 2, 3]
    queries = [(0, 3, 2), (0, 3, 4)]
    p = [0, 1, 3, 0]
    consecutive XORs are [1, 2, 3]
    kth smallest for k=2 is 2; k=4 is out of range, so -1
    return [2, -1]
'''

ENTRY = "kth_smallest_xor_prefix_batch"

def brute(arr, queries):
    p = [0] * (len(arr) + 1)
    for i, x in enumerate(arr, start=1):
        p[i] = p[i - 1] ^ x
    answers = []
    for query in queries:
        l, r, k = query
        values = [p[i] ^ p[i + 1] for i in range(l, r)]
        if k < 1 or k > len(values):
            answers.append(-1)
            continue
        values.sort()
        answers.append(values[k - 1])
    return answers

def gen_small(rng):
    cases = [
        ([], [(0, 0, 1)]),
        ([5], [(0, 1, 1), (0, 1, 2), (0, 0, 1)]),
        ([0], [(0, 1, 1)]),
        ([7, 7, 7], [(0, 3, 1), (0, 3, 2), (0, 3, 3), (0, 3, 4)]),
        ([0, 2 ** 30 - 1, 5], [(0, 3, 1), (0, 3, 2), (0, 3, 3)]),
        ([1, 2, 3, 4, 5], [(1, 4, 2), (0, 5, 3), (2, 2, 1)]),
        ([9, 1, 9, 1], [(0, 4, 1), (0, 4, 2), (0, 4, 3), (0, 4, 4)]),
    ]
    for _ in range(23):
        n = rng.randint(0, 6)
        arr = [rng.randint(0, 20) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(1, 4)):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            k = rng.randint(1, max(1, r - l + 1))
            queries.append((l, r, k))
        cases.append((arr, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        arr = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        queries = []
        for _ in range(1000):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            length = r - l
            k = rng.randint(1, length + 1) if length > 0 else 1
            queries.append((l, r, k))
        cases.append((arr, queries))
    return cases

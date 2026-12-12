import random

SPEC = '''
offline_compression_order_statistics_batch(a, queries)

You are given a stream represented by a list a of n integers and m range order-statistic queries. Each query is a tuple (l, r, k), where 0 <= l <= r < n and 1 <= k <= r - l + 1. For each query, consider the subarray a[l:r+1] (inclusive), sort its elements in nondecreasing order, and return the kth smallest element (1-based).

Return a list of m integers, one answer per query, in the same order as queries.

Rules:
- Indices are 0-based and inclusive.
- k is 1-based.
- Duplicate values are allowed; ties do not change the definition.
- Inputs are valid: l <= r, and 1 <= k <= length of the selected subarray.
- n and m are at most 50000. Values are integers in [-1000000000, 1000000000]. The solution must answer all queries for the largest inputs in about one second.
- Only plain Python literals are passed and returned.

Worked example:
a = [5, 1, 4, 4, 2]
queries = [(0, 4, 2), (1, 3, 2), (2, 2, 1)]
returns [2, 4, 4]
Explanation: the sorted whole array is [1, 2, 4, 4, 5], whose 2nd element is 2; the subarray a[1:4] is [1, 4, 4], whose 2nd element is 4; the subarray a[2:3] is [4], whose 1st element is 4.
'''

ENTRY = "offline_compression_order_statistics_batch"

def brute(a, queries):
    answers = []
    for l, r, k in queries:
        answers.append(sorted(a[l:r + 1])[k - 1])
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([7], [(0, 0, 1)]),
        ([3, 3, 3], [(0, 2, 2)]),
        ([1, 2, 3, 4, 5], [(0, 4, 5)]),
        ([9, 8, 7, 6], [(0, 3, 1)]),
        ([5, 5, 1, 1, 9], [(0, 4, 3)]),
        ([10, 20, 30], [(1, 1, 1)]),
        ([2, 2, 2, 2], [(0, 3, 4)]),
        ([1, 100, 2, 99, 3], [(0, 4, 2), (1, 3, 2)]),
        ([4, 1, 4, 1], [(0, 3, 1), (0, 3, 4)]),
        ([8, 8, 8, 1], [(0, 3, 4)]),
        ([0], [(0, 0, 1)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 5) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 5)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    n = 50000
    for _ in range(3):
        a = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        queries = []
        for _ in range(n):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases

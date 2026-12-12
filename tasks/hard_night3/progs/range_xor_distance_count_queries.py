import random

SPEC = '''
range_xor_distance_count_queries(arr, queries)

Given an integer array arr of length n and a list queries of triples (l, r, v), where 0 <= l <= r < n and 0 <= v <= 4095, count for each query the number of unordered pairs i < j with l <= i < j <= r such that (arr[i] ^ arr[j]) <= v. Here ^ is bitwise XOR. Return a list of integers, one per query, in the same order as queries.

Input size limits: 0 <= n <= 2000, 0 <= len(queries) <= 2000, 0 <= arr[i] <= 4095, 0 <= v <= 4095. The solution must handle the largest sizes in about a second.

Worked example:
arr = [1, 2, 3]
queries = [(0, 2, 1), (0, 2, 3)]
returns [1, 3]
'''

ENTRY = "range_xor_distance_count_queries"

def brute(arr, queries):
    answers = []
    n = len(arr)
    for l, r, v in queries:
        count = 0
        for i in range(l, r):
            for j in range(i + 1, r + 1):
                if (arr[i] ^ arr[j]) <= v:
                    count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([7], [(0, 0, 0)]),
        ([7], [(0, 0, 100)]),
        ([5, 5], [(0, 1, 0)]),
        ([5, 5], [(0, 1, 1)]),
        ([0, 4095], [(0, 1, 4095)]),
        ([0, 4095], [(0, 1, 4094)]),
        ([1, 2, 3], [(0, 2, 1), (0, 2, 3)]),
        ([4, 4, 4], [(0, 2, 0)]),
        ([1, 2, 4, 8], [(0, 3, 7)]),
        ([9, 9, 1, 1], [(0, 3, 0), (0, 3, 10)]),
        ([2, 3, 1], [(1, 2, 2)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        arr = [rng.randint(0, 15) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 4)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            v = rng.randint(0, 15)
            queries.append((l, r, v))
        cases.append((arr, queries))
    return cases[:30]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        arr = [rng.randint(0, 4095) for _ in range(n)]
        queries = []
        for _ in range(2000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            v = rng.randint(0, 4095)
            queries.append((l, r, v))
        cases.append((arr, queries))
    return cases

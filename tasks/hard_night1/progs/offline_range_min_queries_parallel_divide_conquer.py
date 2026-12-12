import random

SPEC = '''
offline_range_min_queries_parallel_divide_conquer

Signature:
    offline_range_min_queries_parallel_divide_conquer(a, queries)

Input:
    a: a list of n integers, where 0 <= n <= 200000.
    queries: a list of q pairs [l, r], where 0 <= q <= 200000 and each pair is an inclusive 0-based interval with 0 <= l <= r < n.
    Integer values in a are between -10**9 and 10**9 inclusive.
    Queries may repeat.

Output:
    Return a list of length q. For query i = [l, r], the i-th returned value is the minimum integer in a[l:r+1].

Rules:
    - Do not modify a or queries.
    - Return exactly one value per query, in the same order as queries.
    - The solution must handle the largest allowed sizes (n = 200000, q = 200000) in about one second.

Worked example:
    a = [5, 2, 8, 2, 7]
    queries = [[0, 4], [1, 3], [2, 2]]
    return [2, 2, 8]
'''

ENTRY = "offline_range_min_queries_parallel_divide_conquer"

def brute(a, queries):
    return [min(a[l:r + 1]) for l, r in queries]

def gen_small(rng):
    cases = [
        ([], []),
        ([7], [[0, 0]]),
        ([3, 3, 3], [[0, 2], [0, 0], [1, 1], [2, 2]]),
        ([-5, -1, -9, -2], [[0, 3], [0, 1], [2, 2], [1, 3]]),
        ([10**9, -10**9, 0], [[0, 2], [1, 1], [0, 0], [2, 2]]),
        ([1, 2, 3, 4, 5], [[0, 4], [1, 3], [4, 4]]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 8)
        a = [rng.randint(-20, 20) for _ in range(n)]
        queries = []
        if n > 0:
            for _ in range(rng.randint(0, 6)):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                queries.append([l, r])
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        queries = []
        for _ in range(200000):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            queries.append([l, r])
        cases.append((a, queries))
    return cases

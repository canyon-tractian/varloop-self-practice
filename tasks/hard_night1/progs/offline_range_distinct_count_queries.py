SPEC = '''
offline_range_distinct_count_queries(a, queries) -> list[int]

Given an integer array `a` of length `n` (0 <= n <= 200000) and `q` range queries (0 <= q <= 200000), answer each query with the number of distinct values in `a[l:r+1]`, where `l` and `r` are 0-based inclusive indices and `0 <= l <= r < n`.

Return a list of `q` integers, in the same order as `queries`.

Rules:
- `a` contains integers from -10^9 to 10^9 inclusive.
- `queries` contains `q` pairs `[l, r]`, each with `0 <= l <= r < n`.
- The answer list has length exactly `q`.
- The solution must handle the largest sizes (`n = q = 200000`) in about a second.

Worked example:
`a = [4, 2, 4, 1, 2]`
`queries = [[0, 4], [0, 2], [2, 4], [1, 1]]`
returns `[3, 2, 3, 1]`
'''

ENTRY = "offline_range_distinct_count_queries"

def brute(a, queries):
    ans = []
    for query in queries:
        l, r = query
        ans.append(len(set(a[l:r + 1])))
    return ans

def gen_small(rng):
    return [
        ([], []),
        ([5], [[0, 0]]),
        ([5], [[0, 0], [0, 0]]),
        ([1, 2, 3], [[0, 2]]),
        ([1, 1, 1, 1], [[0, 3]]),
        ([1, 2, 1, 2, 3], [[0, 4]]),
        ([-5, -5, 7], [[0, 2]]),
        ([10 ** 9, -10 ** 9, 0], [[0, 2]]),
        ([3, 3, 4, 4, 5], [[0, 4], [0, 1], [2, 3], [4, 4]]),
        ([7, 8, 9, 10], [[0, 3], [1, 2], [0, 0], [3, 3]]),
        ([2, 2, 2, 1, 1], [[0, 4], [0, 2], [3, 4]]),
        ([9], [[0, 0]]),
        ([1, 2, 3, 4, 5], [[0, 4], [0, 1], [1, 3], [2, 2], [3, 4]]),
        ([4, 4, 4, 4, 4], [[0, 4], [0, 2], [1, 3]]),
        ([6, 1, 6, 2, 6, 3], [[0, 5], [0, 1], [2, 3], [4, 5]]),
        ([100, 200, 100, 300], [[0, 3], [0, 2], [1, 3]]),
        ([-1, -2, -3, -1], [[0, 3], [0, 1], [2, 3]]),
        ([5, 5, 6, 6, 7, 7], [[0, 5], [0, 1], [2, 3], [4, 5]]),
        ([1, 2, 3, 4, 5, 6], [[0, 5], [0, 0], [5, 5], [2, 4]]),
        ([8, 8, 8, 8, 8, 8], [[0, 5], [0, 0], [5, 5]]),
        ([1, 2, 3, 4, 5, 6, 7, 8], [[0, 7], [1, 6], [2, 5], [3, 4]]),
        ([10, 20, 30, 40, 50], [[0, 4], [0, 2], [2, 4], [1, 3]]),
        ([3, 1, 2, 3, 1, 2], [[0, 5], [0, 2], [3, 5], [0, 5]]),
        ([7, 7, 7, 7, 7, 7, 7, 7, 7, 7], [[0, 9], [0, 4], [5, 9]]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [[0, 9], [0, 4], [5, 9], [2, 7]]),
        ([42], [[0, 0]]),
        ([0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [[0, 9], [0, 0], [9, 9]]),
        ([-100, -100, -200, -100], [[0, 3], [0, 2], [1, 3]]),
        ([123, 456, 123, 789, 456], [[0, 4], [0, 2], [1, 4], [2, 4]]),
        ([1, 1, 2, 2, 3, 3, 4, 4, 5, 5], [[0, 9], [0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]),
    ]

def gen_large(rng):
    n = 200000
    q = 200000

    def make_queries():
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append([l, r])
        return queries

    a1 = [987654321] * n
    a2 = [rng.randint(-10 ** 9, 10 ** 9) for _ in range(n)]
    a3 = sorted(rng.randint(0, 50000) for _ in range(n))
    return [
        (a1, make_queries()),
        (a2, make_queries()),
        (a3, make_queries()),
    ]

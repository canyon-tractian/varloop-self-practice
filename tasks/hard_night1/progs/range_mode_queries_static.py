SPEC = '''range_mode_queries_static(a, queries)

You are given an integer array a of length n and q static interval queries. Each query is a list [l, r] with 0 <= l <= r < n, inclusive. For every query, find the value that occurs most often in a[l:r+1]. If several values have the same maximum frequency, choose the smallest value numerically. Return a list of [value, frequency] lists, one per query, in the same order as queries.

Input limits: 0 <= n <= 100000, 0 <= len(queries) <= 100000, and every value of a is an integer from -1000000000 to 1000000000. Queries are valid. If n == 0, queries is empty and the return value is []. The solution must process the largest inputs in about a second.

Worked example:
a = [5, 5, 1, 1, 9]
queries = [[0, 4], [0, 2], [2, 4]]
returns [[1, 2], [5, 2], [1, 2]]
Explanation: for [0, 4], values 5 and 1 both occur twice, so the smallest value 1 is returned with frequency 2; for [0, 2], value 5 occurs twice and value 1 once; for [2, 4], value 1 occurs twice and value 9 once.'''
ENTRY = "range_mode_queries_static"

def brute(a, queries):
    out = []
    for query in queries:
        l, r = query
        counts = {}
        for x in a[l:r + 1]:
            counts[x] = counts.get(x, 0) + 1
        max_freq = 0
        for c in counts.values():
            if c > max_freq:
                max_freq = c
        best = None
        for v, c in counts.items():
            if c == max_freq and (best is None or v < best):
                best = v
        out.append([best, max_freq])
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [[0, 0]]),
        ([7, 7, 7], [[0, 2]]),
        ([1, 2, 3], [[0, 2]]),
        ([2, 2, 1, 1], [[0, 3]]),
        ([9, 9, 8, 8, 7], [[0, 4]]),
        ([3, 1, 2, 1, 3], [[0, 4]]),
        ([1000000000, 1000000000, 1], [[0, 2]]),
        ([1, 1000000000, 1], [[0, 2]]),
        ([5, 5, 4, 4, 4], [[0, 4]]),
        ([5, 5, 4, 4], [[0, 3]]),
        ([2, 1, 2, 1], [[0, 3]]),
        ([1, 2, 3, 4, 5], [[0, 4]]),
        ([4, 4, 3, 3, 2, 2, 1, 1], [[0, 7]]),
        ([6, 6, 6, 5, 5, 4], [[0, 5]]),
        ([8, 7, 6, 5, 4, 3, 2, 1], [[0, 7]]),
        ([2, 2, 2, 1, 1], [[1, 3]]),
        ([2, 2, 2, 1, 1], [[2, 4]]),
        ([1, 2, 3, 4, 5, 6], [[1, 4]]),
        ([9, 9, 9, 8, 8, 7, 7, 6], [[0, 7]]),
        ([5, 1, 5, 1, 5, 1], [[0, 5]]),
        ([5, 1, 5, 1, 5, 1, 5], [[0, 6]]),
        ([3, 3, 2, 2, 1], [[0, 4]]),
        ([10, 20, 30, 10, 20], [[0, 4]]),
        ([7, 7, 7, 7, 7, 7, 7, 7, 7, 7], [[0, 9]]),
        ([-5, -5, 3], [[0, 2]]),
        ([-3, -1, -3, -1], [[0, 3]]),
    ]
    for _ in range(3):
        n = rng.randint(1, 8)
        a = [rng.randint(1, 4) for _ in range(n)]
        q = rng.randint(1, 4)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append([l, r])
        cases.append((a, queries))
    return cases

def gen_large(rng):
    n = 100000
    q = 100000

    a1 = [7] * n
    queries1 = []
    for _ in range(q):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        queries1.append([l, r])

    a2 = [rng.randint(1, 100000) for _ in range(n)]
    queries2 = []
    for _ in range(q):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        queries2.append([l, r])

    a3 = [(i % 1000) + 1 for i in range(n)]
    queries3 = []
    for _ in range(q):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        queries3.append([l, r])

    return [(a1, queries1), (a2, queries2), (a3, queries3)]

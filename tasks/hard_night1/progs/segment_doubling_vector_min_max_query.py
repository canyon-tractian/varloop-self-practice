import random

SPEC = '''
segment_doubling_vector_min_max_query

Signature:
    segment_doubling_vector_min_max_query(a, queries)

Input:
    a: a list of n integers, where 0 <= n <= 200000 and -10**9 <= a[i] <= 10**9.
    queries: a list of q query tuples, where 0 <= q <= 20000.
        Each query is one of:
            ("minmax", l, r)
            ("rank", l, r, k)
        Indices l and r are 0-based inclusive, and l <= r.
        For "rank", k is a 1-based rank and 1 <= k <= r - l + 1.

Output:
    Return a list of answers in the same order as queries.
    For a "minmax" query, append [minimum, maximum] of a[l:r+1].
    For a "rank" query, append the kth smallest integer in a[l:r+1].

Rules:
    - Do not modify a.
    - Return only plain Python literals.
    - All queries are valid.
    - The solution must handle n = 200000 and q = 20000 in about a second.

Worked example:
    a = [5, 1, 4, 1, 5, 9]
    queries = [("minmax", 0, 5), ("rank", 0, 5, 3), ("rank", 1, 3, 2)]
    return [ [1, 9], 4, 1 ]
'''

ENTRY = "segment_doubling_vector_min_max_query"


def brute(a, queries):
    answers = []
    for query in queries:
        if query[0] == "minmax":
            _, l, r = query
            sub = a[l:r + 1]
            answers.append([min(sub), max(sub)])
        elif query[0] == "rank":
            _, l, r, k = query
            sub = sorted(a[l:r + 1])
            answers.append(sub[k - 1])
        else:
            raise ValueError("unknown query type")
    return answers


def gen_small(rng):
    cases = [
        ([], []),
        ([7], [("minmax", 0, 0), ("rank", 0, 0, 1)]),
        ([5, 1, 4, 1, 5, 9], [("minmax", 0, 5), ("rank", 0, 5, 3), ("rank", 1, 3, 2)]),
        ([3, 3, 3, 3], [("rank", 0, 3, 2), ("minmax", 0, 3)]),
        ([-5, -1, -9, 0], [("rank", 0, 3, 2), ("minmax", 0, 3)]),
        ([10 ** 9, -10 ** 9], [("rank", 0, 1, 1), ("rank", 0, 1, 2), ("minmax", 0, 1)]),
        ([1, 2, 3, 4, 5], [("rank", 0, 4, 5), ("minmax", 1, 3)]),
        ([2, 2, 1, 1], [("rank", 0, 3, 3), ("minmax", 0, 3)]),
        ([9], [("rank", 0, 0, 1)]),
        ([4, 8, 15, 16, 23, 42], [("rank", 0, 5, 4), ("minmax", 2, 4)]),
        ([0] * 10, [("rank", 0, 9, 7), ("minmax", 0, 9)]),
        ([5, -5, 5, -5], [("rank", 0, 3, 2), ("minmax", 0, 3)]),
        ([1, 1, 2, 2, 3, 3], [("rank", 0, 5, 5), ("minmax", 0, 5)]),
        ([100, 1, 99, 2, 98], [("rank", 0, 4, 3), ("minmax", 0, 4)]),
        ([-100, -1, -99, -2], [("rank", 0, 3, 2), ("minmax", 0, 3)]),
        ([7, 7, 7, 8, 8], [("rank", 0, 4, 4), ("minmax", 0, 4)]),
        ([1, 2, 3, 4, 5, 6, 7], [("rank", 2, 5, 2), ("minmax", 1, 5)]),
        ([42], [("rank", 0, 0, 1), ("minmax", 0, 0)]),
        ([5, 1, 4, 1, 5, 9], []),
        ([2, 4, 6, 8, 10], [("rank", 0, 4, 1), ("rank", 0, 4, 5), ("minmax", 0, 4)]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [("rank", 0, 9, 10), ("minmax", 3, 6)]),
        ([-1, -2, -3, -4], [("rank", 0, 3, 1), ("rank", 0, 3, 4), ("minmax", 0, 3)]),
        ([10, 20, 30, 40, 50], [("rank", 0, 4, 2), ("minmax", 0, 4)]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], [("rank", 0, 11, 6), ("minmax", 2, 9)]),
        ([3, 1, 2], [("rank", 0, 2, 2), ("minmax", 0, 2)]),
    ]

    for _ in range(5):
        n = rng.randint(1, 12)
        a = [rng.randint(-20, 20) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 6)):
            l = rng.randrange(n)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                queries.append(("minmax", l, r))
            else:
                k = rng.randint(1, r - l + 1)
                queries.append(("rank", l, r, k))
        cases.append((a, queries))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        q = 20000
        a = [rng.randint(-10 ** 9, 10 ** 9) for _ in range(n)]
        queries = []
        for i in range(q):
            l = rng.randrange(n)
            r = rng.randint(l, n - 1)
            if i % 2 == 0:
                queries.append(("minmax", l, r))
            else:
                k = rng.randint(1, r - l + 1)
                queries.append(("rank", l, r, k))
        cases.append((a, queries))
    return cases
